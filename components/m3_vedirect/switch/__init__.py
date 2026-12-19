from esphome.components import switch
import esphome.config_validation as cv

from .. import VEDIRECT_BINARY_ENTITY_BASE_SCHEMA, VEDirectPlatform, ve_reg

PLATFORM = VEDirectPlatform(
    "switch",
    switch,
    {},
    (ve_reg.CLASS.BOOLEAN, ve_reg.CLASS.BITMASK, ve_reg.CLASS.ENUM),
    False,
    VEDIRECT_BINARY_ENTITY_BASE_SCHEMA,
    {
        cv.Optional(switch.CONF_RESTORE_MODE, default="DISABLED"): cv.enum(
            {
                "DISABLED": switch.SwitchRestoreMode.SWITCH_RESTORE_DISABLED,
            },
            upper=True,
            space="_",
        ),
        # ESPHome 2026.11 added these to the switch schema: they'd be accepted and ignored
        # (restore_mode above wins) or fail with a misleading message. The switch state always
        # comes from the device: it is never restored nor written at boot.
        cv.Optional("restore_state"): cv.invalid(
            "m3_vedirect switches take their state from the device: 'restore_state' is not supported"
        ),
        cv.Optional("initial_state"): cv.invalid(
            "m3_vedirect switches take their state from the device: 'initial_state' is not supported"
        ),
    },
    writable=True,
)

CONFIG_SCHEMA = PLATFORM.CONFIG_SCHEMA


async def to_code(config: dict):
    await PLATFORM.to_code(config)
