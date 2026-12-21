#include "select.h"
#include "esphome/core/application.h"
#if ESPHOME_VERSION_CODE < VERSION_CODE(2025, 11, 0)
#ifdef USE_API
#include "esphome/components/api/api_server.h"
#endif
#else  // ESPHOME_VERSION_CODE >= VERSION_CODE(2025, 11, 0)
#if defined(USE_CONTROLLER_REGISTRY)
#include "esphome/core/controller_registry.h"
#endif
#endif

#include "../manager.h"

#include <cinttypes>

// EntityBase::get_name() is deprecated since 2026.11 (removal in 2027.5)
#if ESPHOME_VERSION_CODE >= VERSION_CODE(2026, 11, 0)
#define VEDIRECT_LOG_NAME(entity) LOG_STR_ARG((entity)->get_log_name())
#else
#define VEDIRECT_LOG_NAME(entity) (entity)->get_name().c_str()
#endif

namespace esphome {
namespace m3_vedirect {

#ifdef ESPHOME_LOG_HAS_DEBUG
static const char *const TAG = "m3_vedirect.select";
#endif

#if defined(VEDIRECT_USE_AUTO_CREATE)
Register *Select::build_entity(Manager *manager, const REG_DEF *reg_def, const char *name) {
#if ESPHOME_VERSION_CODE >= VERSION_CODE(2025, 8, 0) && !defined(VEDIRECT_RUNTIME_ENTITIES_UNSUPPORTED)
  if (App.get_selects().size() >= ESPHOME_ENTITY_SELECT_COUNT) {
    return Register::drop_platform(manager, Platform::Select);
  }
#endif
  auto entity = new Select(manager);
  VEDIRECT_REGISTER_ENTITY(manager, entity, reg_def, name, select);
#if ESPHOME_VERSION_CODE < VERSION_CODE(2025, 11, 0)
// See https://github.com/esphome/esphome/pull/11772
#if defined(USE_API)
  entity->add_on_state_callback([entity](const std::string &state, size_t index) {
    api::global_api_server->on_select_update(entity, state, index);
  });
#endif
#endif
  return entity;
}
#endif  // defined(VEDIRECT_USE_AUTO_CREATE)

void Select::link_disconnected_() {
  if (this->has_state()) {
    this->enum_value_ = ENUM_DEF::VALUE_UNKNOWN;
    this->publish_unknown_();
  }
}

void Select::init_reg_def_() {
  if (this->reg_def_->cls == REG_DEF::CLASS::ENUM) {
#if ESPHOME_VERSION_CODE >= VERSION_CODE(2025, 11, 0)
    this->rebuild_options_();
#else
    std::vector<ENUM_DEF::LOOKUP_DEF> &lookups = this->reg_def_->enum_def->LOOKUPS;
    auto &options = this->traits_().options();
    options.clear();
    for (auto &lookup_def : lookups) {
      options.push_back(lookup_def.label);
    }
#endif
#if defined(VEDIRECT_USE_HEXFRAME)
    this->parse_hex_ = parse_hex_enum_;
#endif
#if defined(VEDIRECT_USE_TEXTFRAME)
    this->parse_text_ = parse_text_enum_;
#endif
  }
}

void Select::parse_enum_(ENUM_DEF::enum_t enum_value) {
  if (this->enum_value_ != enum_value) {
    this->enum_value_ = enum_value;
    this->publish_enum_(enum_value);
  }
}

void Select::parse_string_(const char *string_value) {
  // This code is a bit useless since there's no point in managing Select entities
  // that are not ENUM in VEDirect context...but let's keep it for the sake of
  // completeness.
#if ESPHOME_VERSION_CODE >= VERSION_CODE(2025, 11, 0)
  auto index = this->index_of(string_value);
  if (index.has_value()) {
    if (!this->has_state() || (this->active_index_ != index.value()))
      this->publish_index_(index.value());
    return;
  }
  const auto &options_old = this->esphome::select::Select::traits.get_options();
  FixedVector<const char *> options;
  options.init(options_old.size() + 1);
  for (const char *option : options_old) {
    options.push_back(option);
  }
  // SelectTraits only stores the pointers: the label must outlive the entity
  options.push_back(strdup(string_value));
  this->esphome::select::Select::traits.set_options(options);
  this->publish_index_(options.size() - 1);
#else
  if (strcmp(this->state.c_str(), string_value)) {
    auto &options = this->traits_().options();
    auto value = std::string(string_value);
    auto it = std::find(options.begin(), options.end(), value);
    auto index = std::distance(options.begin(), it);
    if (it == options.end()) {
      options.push_back(value);
    }
    this->publish_index_(index);
  }
#endif
}

#if defined(VEDIRECT_USE_HEXFRAME)
void Select::control(size_t index) {
#if ESPHOME_VERSION_CODE >= VERSION_CODE(2025, 11, 0)
  // 'index' refers to this entity's own options list, which may lag behind the (shared) ENUM_DEF
  // table: get_lookup() inserts newly seen values in sorted order, shifting the positions after them.
  // Resolve by label so the value written is always the one the user picked.
  auto option = this->option_at(index);
  auto lookup_def = option ? this->reg_def_->enum_def->lookup_value(option) : nullptr;
  if (lookup_def) {
    this->control_enum_(lookup_def);
  }
#else
  auto &lookups = this->reg_def_->enum_def->LOOKUPS;
  if (index < lookups.size()) {
    this->control_enum_(&lookups[index]);
  }
#endif
}

void Select::control(const std::string &value) {
  // TODO: are we 100% sure enum_def is defined ? check yaml init code
  auto lookup_def = this->reg_def_->enum_def->lookup_value(value.c_str());
  if (lookup_def) {
    this->control_enum_(lookup_def);
  }
}

void Select::control_enum_(const ENUM_DEF::LOOKUP_DEF *lookup_def) {
  this->request_set_(lookup_def->value, [this](const HexFrame *frame, uint8_t error) {
    if (error) {
      // Error or timeout..refresh actual state since it looks like HA esphome does optimistic
      // updates in it's HA entity instance...
      if (this->enum_value_ == ENUM_DEF::VALUE_UNKNOWN) {
        this->publish_unknown_();
      } else {
        this->publish_enum_(this->enum_value_);
      }
    } else {
      // Invalidate our state so that the subsequent dispatching/parsing goes through
      // an effective publish_state. This is needed (again) since the frontend already
      // optimistically updated the entity to the new value but even in case of success,
      // the device might 'force' a different setting if the request was for an unsupported
      // ENUM
      this->enum_value_ = ENUM_DEF::VALUE_UNKNOWN;
    }
  });
}

void Select::parse_hex_default_(Register *hex_register, const RxHexFrame *hex_frame) {
  char hex_value[RxHexFrame::ALLOCATED_ENCODED_SIZE];
  if (hex_frame->data_to_hex(hex_value, RxHexFrame::ALLOCATED_ENCODED_SIZE)) {
    static_cast<Select *>(hex_register)->parse_string_(hex_value);
  }
}

void Select::parse_hex_enum_(Register *hex_register, const RxHexFrame *hex_frame) {
  static_assert(RxHexFrame::ALLOCATED_DATA_SIZE >= 1, "HexFrame storage might lead to access overflow");
  static_cast<Select *>(hex_register)->parse_enum_(hex_frame->data_t<ENUM_DEF::enum_t>());
}
#endif  // defined(VEDIRECT_USE_HEXFRAME)

#if defined(VEDIRECT_USE_TEXTFRAME)
void Select::parse_text_default_(Register *hex_register, const char *text_value) {
  static_cast<Select *>(hex_register)->parse_string_(text_value);
}

void Select::parse_text_enum_(Register *hex_register, const char *text_value) {
  char *endptr;
  ENUM_DEF::enum_t enum_value = strtoumax(text_value, &endptr, 0);
  if (*endptr == 0)
    static_cast<Select *>(hex_register)->parse_enum_(enum_value);
}
#endif  // defined(VEDIRECT_USE_TEXTFRAME)

void Select::publish_enum_(ENUM_DEF::enum_t enum_value) {
  auto enum_def = this->reg_def_->enum_def;
  auto lookup_result = enum_def->get_lookup(enum_value);
#if ESPHOME_VERSION_CODE >= VERSION_CODE(2025, 11, 0)
  if (this->size() != enum_def->LOOKUPS.size()) {
    // need to rebuild the whole options list since enums might be added in between
    ESP_LOGD(TAG, "'%s': Rebuilding options (prev size %zu, new size %zu)", VEDIRECT_LOG_NAME(this), this->size(),
             enum_def->LOOKUPS.size());
    this->rebuild_options_();
  }
#else
  auto &options = this->traits_().options();
  if (options.size() != enum_def->LOOKUPS.size()) {
    // need to rebuild the whole options list since enums might be added in between
    ESP_LOGD(TAG, "'%s': Rebuilding options (prev size %zu, new size %zu)", VEDIRECT_LOG_NAME(this), options.size(),
             enum_def->LOOKUPS.size());
    options.clear();
    for (auto &lookup_def : enum_def->LOOKUPS) {
      options.push_back(lookup_def.label);
    }
  }
#endif
  this->publish_index_(lookup_result.index);
}

#if ESPHOME_VERSION_CODE >= VERSION_CODE(2025, 11, 0)
void Select::rebuild_options_() {
  auto &lookups = this->reg_def_->enum_def->LOOKUPS;
  FixedVector<const char *> options;
  options.init(lookups.size());
  for (auto &lookup_def : lookups) {
    options.push_back(lookup_def.label);
  }
  this->esphome::select::Select::traits.set_options(options);
}

void Select::publish_index_(size_t index) {
  ESP_LOGD(TAG, "'%s': Sending state %s (index %zi)", VEDIRECT_LOG_NAME(this), this->option_at(index), index);
  // the base implementation updates the state, runs the callbacks and notifies the controllers (api)
  this->publish_state(index);
}
#else
void Select::publish_index_(size_t index) {
  this->set_has_state(true);
  this->state = this->traits_().options()[index];
  ESP_LOGD(TAG, "'%s': Sending state %s (index %zi)", VEDIRECT_LOG_NAME(this), this->state.c_str(), index);
  this->state_callback_.call(this->traits_().options()[index], index);
}
#endif

void Select::publish_unknown_() {
  this->set_has_state(false);
  ESP_LOGD(TAG, "'%s': Sending state 'unknown' (index %zi)", VEDIRECT_LOG_NAME(this), static_cast<size_t>(-1));
#if ESPHOME_VERSION_CODE >= VERSION_CODE(2025, 11, 0)
  this->active_index_ = static_cast<size_t>(-1);
#if defined(USE_SELECT) && defined(USE_CONTROLLER_REGISTRY)
  ControllerRegistry::notify_select_update(this);
#endif
#else
  this->state = "unknown";
#endif
#if ESPHOME_VERSION_CODE < VERSION_CODE(2026, 1, 0)
  // since 2026.1 the state callback only carries the index and listeners would
  // look up option_at(index): don't notify an invalid index
  this->state_callback_.call("", static_cast<size_t>(-1));
#endif
}
}  // namespace m3_vedirect
}  // namespace esphome
