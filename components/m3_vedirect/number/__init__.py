import esphome.codegen as cg
from esphome.components import number
import esphome.config_validation as cv
import esphome.const as ec

from .. import ESPHOME_VERSION, VEDirectPlatform, fill_unit_from_register, ve_reg


async def _register_number(var, config):
    await number.register_number(
        var,
        config,
        min_value=config.get(ec.CONF_MIN_VALUE, cg.NAN),
        max_value=config.get(ec.CONF_MAX_VALUE, cg.NAN),
        step=config.get(ec.CONF_STEP, cg.NAN),
    )
    if ec.CONF_STEP not in config:
        cg.add(var.set_default_step())


PLATFORM = VEDirectPlatform(
    "number",
    number,
    {},
    (ve_reg.CLASS.NUMERIC,),
    False,
    {
        cv.Optional(ec.CONF_MIN_VALUE): cv.float_,
        cv.Optional(ec.CONF_MAX_VALUE): cv.float_,
        cv.Optional(ec.CONF_STEP): cv.float_range(min=0, min_included=False),
    },
    register_entity=_register_number,
    writable=True,
)

if cv.Version(2026, 3, 0) <= ESPHOME_VERSION:
    PLATFORM.vedirect_schema = cv.All(PLATFORM.vedirect_schema, fill_unit_from_register)

CONFIG_SCHEMA = PLATFORM.CONFIG_SCHEMA


async def to_code(config: dict):
    await PLATFORM.to_code(config)
