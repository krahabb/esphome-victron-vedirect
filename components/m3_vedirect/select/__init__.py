from esphome.components import select
import esphome.config_validation as cv

from .. import VEDirectPlatform, validate_enum_register, ve_reg


async def _register_select(var, config):
    await select.register_select(
        var,
        config,
        options=[],
    )


PLATFORM = VEDirectPlatform(
    "select",
    select,
    {},
    (ve_reg.CLASS.ENUM,),
    False,
    register_entity=_register_select,
    writable=True,
)

PLATFORM.vedirect_schema = cv.All(PLATFORM.vedirect_schema, validate_enum_register)

CONFIG_SCHEMA = PLATFORM.CONFIG_SCHEMA


async def to_code(config: dict):
    await PLATFORM.to_code(config)
