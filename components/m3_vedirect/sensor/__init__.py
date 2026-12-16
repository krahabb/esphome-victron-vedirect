from esphome.components import sensor
import esphome.config_validation as cv

from .. import ESPHOME_VERSION, VEDirectPlatform, fill_unit_from_register, ve_reg

PLATFORM = VEDirectPlatform(
    "sensor",
    sensor,
    {},
    (ve_reg.CLASS.NUMERIC,),
    True,
)

if cv.Version(2026, 3, 0) <= ESPHOME_VERSION:
    PLATFORM.vedirect_schema = cv.All(PLATFORM.vedirect_schema, fill_unit_from_register)

CONFIG_SCHEMA = PLATFORM.CONFIG_SCHEMA


async def to_code(config: dict):
    await PLATFORM.to_code(config)
