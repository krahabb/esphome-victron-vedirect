"""
AUTO GENERATED - See generator.py
"""

import enum
from functools import cached_property
import typing

import esphome.codegen as cg

ns = cg.esphome_ns.namespace("m3_vedirect").namespace("m3_ve_reg")


class MockEnum(enum.IntEnum):
    @cached_property
    def ns(self):
        pass

    @cached_property
    def enum(self):
        return self.ns.enum(self.name)


HEXFRAME_struct = ns.struct("HEXFRAME")


class COMMAND(MockEnum):
    Ping = enum.auto()
    Done = enum.auto()
    AppVersion = enum.auto()
    Unknown = enum.auto()
    ProductId = enum.auto()
    Error = enum.auto()
    PingResp = enum.auto()
    Restart = enum.auto()
    Get = enum.auto()
    Set = enum.auto()
    Async = enum.auto()

    @cached_property
    def ns(self):
        return HEXFRAME_struct.enum("COMMAND", is_class=True)


class DATA_TYPE(MockEnum):
    VARIADIC = enum.auto()
    UN8 = enum.auto()
    UN16 = enum.auto()
    UN32 = enum.auto()
    SN8 = enum.auto()
    SN16 = enum.auto()
    SN32 = enum.auto()
    _COUNT = enum.auto()

    @cached_property
    def ns(self):
        return HEXFRAME_struct.enum("DATA_TYPE", is_class=True)


REG_DEF_struct = ns.struct("REG_DEF")


class CLASS(MockEnum):
    VOID = enum.auto()
    BITMASK = enum.auto()
    BOOLEAN = enum.auto()
    ENUM = enum.auto()
    NUMERIC = enum.auto()
    STRING = enum.auto()
    CLASS_COUNT = enum.auto()

    @cached_property
    def ns(self):
        return REG_DEF_struct.enum("CLASS", is_class=True)


class ACCESS(MockEnum):
    CONSTANT = enum.auto()
    READ_ONLY = enum.auto()
    READ_WRITE = enum.auto()
    ACCESS_COUNT = enum.auto()

    @cached_property
    def ns(self):
        return REG_DEF_struct.enum("ACCESS", is_class=True)


class UNIT(MockEnum):
    NONE = enum.auto()
    UNKNOWN = enum.auto()
    A = enum.auto()
    V = enum.auto()
    VA = enum.auto()
    W = enum.auto()
    Ah = enum.auto()
    kWh = enum.auto()
    SOC_PERCENTAGE = enum.auto()
    PERCENTAGE = enum.auto()
    minute = enum.auto()
    HOUR = enum.auto()
    CELSIUS = enum.auto()
    KELVIN = enum.auto()
    UNIT_COUNT = enum.auto()

    @cached_property
    def ns(self):
        return REG_DEF_struct.enum("UNIT", is_class=True)


class SCALE(MockEnum):
    S_1 = enum.auto()
    S_0_1 = enum.auto()
    S_0_01 = enum.auto()
    S_0_001 = enum.auto()
    S_0_25 = enum.auto()
    SCALE_COUNT = enum.auto()

    @cached_property
    def ns(self):
        return REG_DEF_struct.enum("SCALE", is_class=True)


class Flavor(enum.StrEnum):
    ALL = enum.auto()
    MULTI_RS = enum.auto()
    INV_PHNX = enum.auto()
    CHG_PHNX = enum.auto()
    MPPT_BS = enum.auto()
    MPPT_RS = enum.auto()
    BMV60 = enum.auto()
    BMV70 = enum.auto()
    BMV71 = enum.auto()
    MPPT = enum.auto()
    BMV = enum.auto()
    CHG = enum.auto()
    INV = enum.auto()
    ANY = enum.auto()


FLAVOR_DEPENDENCIES = {
    Flavor.ALL.name: [
        Flavor.MULTI_RS.name,
        Flavor.MPPT_BS.name,
        Flavor.MPPT_RS.name,
        Flavor.INV_PHNX.name,
        Flavor.CHG_PHNX.name,
        Flavor.BMV60.name,
        Flavor.BMV70.name,
        Flavor.BMV71.name,
    ],
    Flavor.MULTI_RS.name: [
        Flavor.INV.name,
        Flavor.MPPT_RS.name,
    ],
    Flavor.INV_PHNX.name: [
        Flavor.INV.name,
    ],
    Flavor.CHG_PHNX.name: [
        Flavor.CHG.name,
    ],
    Flavor.MPPT_BS.name: [
        Flavor.MPPT.name,
    ],
    Flavor.MPPT_RS.name: [
        Flavor.MPPT.name,
    ],
    Flavor.BMV60.name: [
        Flavor.BMV.name,
    ],
    Flavor.BMV70.name: [
        Flavor.BMV.name,
    ],
    Flavor.BMV71.name: [
        Flavor.BMV.name,
    ],
    Flavor.MPPT.name: [
        Flavor.CHG.name,
    ],
    Flavor.BMV.name: [
        Flavor.ANY.name,
    ],
    Flavor.CHG.name: [
        Flavor.ANY.name,
    ],
    Flavor.INV.name: [
        Flavor.ANY.name,
    ],
    Flavor.ANY.name: [],
}


class TYPE(MockEnum):
    BLE_MODE = enum.auto()
    PRODUCT_ID = enum.auto()
    APP_VER = enum.auto()
    SERIAL_NUMBER = enum.auto()
    MODEL_NAME = enum.auto()
    CAPABILITIES = enum.auto()
    CAPABILITIES_BLE = enum.auto()
    DEVICE_MODE = enum.auto()
    DEVICE_STATE = enum.auto()
    DEVICE_OFF_REASON = enum.auto()
    DEVICE_OFF_REASON_2 = enum.auto()
    INVERTER_DEVICE_STATE = enum.auto()
    CHARGER_DEVICE_STATE = enum.auto()
    AC_OUT_VOLTAGE_SETPOINT = enum.auto()
    MPPT_TRACKERS = enum.auto()
    UNKNOWN_0305 = enum.auto()
    U_OUTPUT_YIELD = enum.auto()
    U_USER_YIELD = enum.auto()
    WARNING_REASON = enum.auto()
    ALARM_REASON = enum.auto()
    ALARM_LOW_VOLTAGE_SET = enum.auto()
    ALARM_LOW_VOLTAGE_CLEAR = enum.auto()
    RELAY_CONTROL = enum.auto()
    RELAY_MODE = enum.auto()
    UNKNOWN_0FFC = enum.auto()
    TTG = enum.auto()
    SOC = enum.auto()
    SOLAR_ACTIVITY = enum.auto()
    TIME_OF_DAY = enum.auto()
    AC_OUT_VOLTAGE = enum.auto()
    AC_OUT_CURRENT = enum.auto()
    AC_OUT_APPARENT_POWER = enum.auto()
    AC_LOAD_SENSE_POWER_THRESHOLD = enum.auto()
    AC_LOAD_SENSE_POWER_CLEAR = enum.auto()
    SHUTDOWN_LOW_VOLTAGE_SET = enum.auto()
    VOLTAGE_RANGE_MIN = enum.auto()
    VOLTAGE_RANGE_MAX = enum.auto()
    U_AC_OUT_VOLTAGE = enum.auto()
    U_AC_OUT_CURRENT = enum.auto()
    U_AC_OUT_REAL_POWER = enum.auto()
    U_AC_OUT_APPARENT_POWER = enum.auto()
    UNKNOWN_2250 = enum.auto()
    UNKNOWN_2251 = enum.auto()
    TWO_WIRE_BMS_INPUT_STATE = enum.auto()
    REMOTE_INPUT_MODE_CONFIG = enum.auto()
    U_AC_OUT_CURRENT_MA = enum.auto()
    UNKNOWN_D5C8 = enum.auto()
    UNKNOWN_D5CA = enum.auto()
    UNKNOWN_D5CB = enum.auto()
    INV_AC_OUT_FREQUENCY = enum.auto()
    INV_ECO_LOAD_DETECT_PERIODS = enum.auto()
    INV_DC_CURRENT = enum.auto()
    INV_NVM_COMMAND = enum.auto()
    INV_DYN_CUTOFF_VOLTAGE = enum.auto()
    INV_DYN_CUTOFF_FACTOR5 = enum.auto()
    INV_DYN_CUTOFF_FACTOR250 = enum.auto()
    INV_DYN_CUTOFF_FACTOR2000 = enum.auto()
    INV_DYN_CUTOFF_FACTOR = enum.auto()
    INV_DYN_CUTOFF_ENABLE = enum.auto()
    MPPT_TRACKER_MODE_1 = enum.auto()
    PANEL_VOLTAGE_1 = enum.auto()
    PANEL_POWER_1 = enum.auto()
    PANEL_CURRENT_1 = enum.auto()
    MPPT_TRACKER_MODE_2 = enum.auto()
    PANEL_VOLTAGE_2 = enum.auto()
    PANEL_POWER_2 = enum.auto()
    PANEL_CURRENT_2 = enum.auto()
    MPPT_TRACKER_MODE_3 = enum.auto()
    PANEL_VOLTAGE_3 = enum.auto()
    PANEL_POWER_3 = enum.auto()
    PANEL_CURRENT_3 = enum.auto()
    MPPT_TRACKER_MODE_4 = enum.auto()
    PANEL_VOLTAGE_4 = enum.auto()
    PANEL_POWER_4 = enum.auto()
    PANEL_CURRENT_4 = enum.auto()
    BATTERY_RIPPLE_VOLTAGE = enum.auto()
    DC_CHANNEL1_VOLTAGE = enum.auto()
    DC_CHANNEL1_POWER = enum.auto()
    DC_CHANNEL1_CURRENT = enum.auto()
    LOAD_OUTPUT_STATE = enum.auto()
    LOAD_CURRENT = enum.auto()
    MPPT_TRACKER_MODE = enum.auto()
    PANEL_MAXIMUM_VOLTAGE = enum.auto()
    PANEL_VOLTAGE = enum.auto()
    PANEL_POWER = enum.auto()
    PANEL_CURRENT = enum.auto()
    PANEL_MAXIMUM_CURRENT = enum.auto()
    VOLTAGE_COMPENSATION = enum.auto()
    MAXIMUM_POWER_YESTERDAY = enum.auto()
    YIELD_YESTERDAY = enum.auto()
    MAXIMUM_POWER_TODAY = enum.auto()
    YIELD_TODAY = enum.auto()
    CHARGER_VOLTAGE = enum.auto()
    CHARGER_CURRENT = enum.auto()
    CHR_ERROR_CODE = enum.auto()
    CHR_INTERNAL_TEMPERATURE = enum.auto()
    USER_YIELD = enum.auto()
    SYSTEM_YIELD = enum.auto()
    BAT_LOW_TEMP_LEVEL = enum.auto()
    REBULK_VOLTAGE_OFFSET = enum.auto()
    EQUALISATION_DURATION = enum.auto()
    EQUALISATION_CURRENT_LEVEL = enum.auto()
    AUTO_EQUALISE_STOP_ON_VOLTAGE = enum.auto()
    LOW_TEMP_CHARGE_CURRENT = enum.auto()
    TAIL_CURRENT = enum.auto()
    BMS_PRESENT = enum.auto()
    BAT_VOLTAGE_SETTING = enum.auto()
    BAT_TEMPERATURE = enum.auto()
    BAT_VOLTAGE = enum.auto()
    BAT_MAX_CURRENT = enum.auto()
    BAT_TYPE = enum.auto()
    BAT_TEMPERATURE_COMPENSATION = enum.auto()
    BAT_EQUALISATION_VOLTAGE = enum.auto()
    BAT_STORAGE_VOLTAGE = enum.auto()
    BAT_FLOAT_VOLTAGE = enum.auto()
    BAT_ABSORPTION_VOLTAGE = enum.auto()
    BAT_ABSORPTION_LIMIT = enum.auto()
    BAT_BULK_LIMIT = enum.auto()
    AUTOMATIC_EQUALISATION_MODE = enum.auto()
    ADAPTIVE_MODE = enum.auto()
    DC_MONITOR_MODE = enum.auto()
    ALARM_BUZZER = enum.auto()

    @cached_property
    def ns(self):
        return REG_DEF_struct.enum("TYPE", is_class=True)


class REG_DEF(typing.NamedTuple):
    flavor: str
    cls: CLASS
    register_id: int
    access: ACCESS
    unit: UNIT | None = None  # NUMERIC registers only


REG_DEFS = {
    TYPE.BLE_MODE.name: REG_DEF("ANY", CLASS.BITMASK, 0x0090, ACCESS.READ_WRITE),
    TYPE.PRODUCT_ID.name: REG_DEF("ANY", CLASS.VOID, 0x0100, ACCESS.CONSTANT),
    TYPE.APP_VER.name: REG_DEF("ANY", CLASS.VOID, 0x0102, ACCESS.CONSTANT),
    TYPE.SERIAL_NUMBER.name: REG_DEF("ANY", CLASS.STRING, 0x010A, ACCESS.CONSTANT),
    TYPE.MODEL_NAME.name: REG_DEF("ANY", CLASS.STRING, 0x010B, ACCESS.CONSTANT),
    TYPE.CAPABILITIES.name: REG_DEF("ANY", CLASS.BITMASK, 0x0140, ACCESS.CONSTANT),
    TYPE.CAPABILITIES_BLE.name: REG_DEF("ANY", CLASS.BITMASK, 0x0150, ACCESS.CONSTANT),
    TYPE.DEVICE_MODE.name: REG_DEF("ANY", CLASS.ENUM, 0x0200, ACCESS.READ_WRITE),
    TYPE.DEVICE_STATE.name: REG_DEF("ANY", CLASS.ENUM, 0x0201, ACCESS.READ_ONLY),
    TYPE.DEVICE_OFF_REASON.name: REG_DEF(
        "ANY", CLASS.BITMASK, 0x0205, ACCESS.READ_ONLY
    ),
    TYPE.DEVICE_OFF_REASON_2.name: REG_DEF(
        "ANY", CLASS.BITMASK, 0x0207, ACCESS.READ_ONLY
    ),
    TYPE.INVERTER_DEVICE_STATE.name: REG_DEF(
        "INV", CLASS.ENUM, 0x0209, ACCESS.READ_ONLY
    ),
    TYPE.CHARGER_DEVICE_STATE.name: REG_DEF(
        "CHG", CLASS.ENUM, 0x020A, ACCESS.READ_ONLY
    ),
    TYPE.AC_OUT_VOLTAGE_SETPOINT.name: REG_DEF(
        "INV", CLASS.NUMERIC, 0x0230, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.MPPT_TRACKERS.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0x0244, ACCESS.CONSTANT, UNIT.NONE
    ),
    TYPE.UNKNOWN_0305.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0x0305, ACCESS.READ_ONLY, UNIT.kWh
    ),
    TYPE.U_OUTPUT_YIELD.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0x0310, ACCESS.READ_ONLY, UNIT.kWh
    ),
    TYPE.U_USER_YIELD.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0x0311, ACCESS.READ_ONLY, UNIT.kWh
    ),
    TYPE.WARNING_REASON.name: REG_DEF("ANY", CLASS.BITMASK, 0x031C, ACCESS.READ_ONLY),
    TYPE.ALARM_REASON.name: REG_DEF("ANY", CLASS.BITMASK, 0x031E, ACCESS.READ_ONLY),
    TYPE.ALARM_LOW_VOLTAGE_SET.name: REG_DEF(
        "INV", CLASS.NUMERIC, 0x0320, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.ALARM_LOW_VOLTAGE_CLEAR.name: REG_DEF(
        "INV", CLASS.NUMERIC, 0x0321, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.RELAY_CONTROL.name: REG_DEF("ANY", CLASS.BOOLEAN, 0x034E, ACCESS.READ_WRITE),
    TYPE.RELAY_MODE.name: REG_DEF("ANY", CLASS.ENUM, 0x034F, ACCESS.READ_WRITE),
    TYPE.UNKNOWN_0FFC.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0x0FFC, ACCESS.READ_ONLY, UNIT.UNKNOWN
    ),
    TYPE.TTG.name: REG_DEF("BMV", CLASS.NUMERIC, 0x0FFE, ACCESS.READ_ONLY, UNIT.minute),
    TYPE.SOC.name: REG_DEF(
        "BMV", CLASS.NUMERIC, 0x0FFF, ACCESS.READ_ONLY, UNIT.SOC_PERCENTAGE
    ),
    TYPE.SOLAR_ACTIVITY.name: REG_DEF("MPPT", CLASS.BOOLEAN, 0x2030, ACCESS.READ_ONLY),
    TYPE.TIME_OF_DAY.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0x2031, ACCESS.READ_ONLY, UNIT.minute
    ),
    TYPE.AC_OUT_VOLTAGE.name: REG_DEF(
        "INV", CLASS.NUMERIC, 0x2200, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.AC_OUT_CURRENT.name: REG_DEF(
        "INV", CLASS.NUMERIC, 0x2201, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.AC_OUT_APPARENT_POWER.name: REG_DEF(
        "INV", CLASS.NUMERIC, 0x2205, ACCESS.READ_ONLY, UNIT.VA
    ),
    TYPE.AC_LOAD_SENSE_POWER_THRESHOLD.name: REG_DEF(
        "INV_PHNX", CLASS.NUMERIC, 0x2206, ACCESS.READ_WRITE, UNIT.VA
    ),
    TYPE.AC_LOAD_SENSE_POWER_CLEAR.name: REG_DEF(
        "INV_PHNX", CLASS.NUMERIC, 0x2207, ACCESS.READ_WRITE, UNIT.VA
    ),
    TYPE.SHUTDOWN_LOW_VOLTAGE_SET.name: REG_DEF(
        "INV", CLASS.NUMERIC, 0x2210, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.VOLTAGE_RANGE_MIN.name: REG_DEF(
        "INV", CLASS.NUMERIC, 0x2211, ACCESS.CONSTANT, UNIT.V
    ),
    TYPE.VOLTAGE_RANGE_MAX.name: REG_DEF(
        "INV", CLASS.NUMERIC, 0x2212, ACCESS.CONSTANT, UNIT.V
    ),
    TYPE.U_AC_OUT_VOLTAGE.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0x2213, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.U_AC_OUT_CURRENT.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0x2214, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.U_AC_OUT_REAL_POWER.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0x2215, ACCESS.READ_ONLY, UNIT.W
    ),
    TYPE.U_AC_OUT_APPARENT_POWER.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0x2216, ACCESS.READ_ONLY, UNIT.VA
    ),
    TYPE.UNKNOWN_2250.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0x2250, ACCESS.READ_ONLY, UNIT.UNKNOWN
    ),
    TYPE.UNKNOWN_2251.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0x2251, ACCESS.READ_ONLY, UNIT.UNKNOWN
    ),
    TYPE.TWO_WIRE_BMS_INPUT_STATE.name: REG_DEF(
        "MPPT_RS", CLASS.BITMASK, 0xD01F, ACCESS.READ_ONLY
    ),
    TYPE.REMOTE_INPUT_MODE_CONFIG.name: REG_DEF(
        "MPPT_RS", CLASS.ENUM, 0xD0C0, ACCESS.READ_WRITE
    ),
    TYPE.U_AC_OUT_CURRENT_MA.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0xD3A1, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.UNKNOWN_D5C8.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0xD5C8, ACCESS.READ_ONLY, UNIT.UNKNOWN
    ),
    TYPE.UNKNOWN_D5CA.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0xD5CA, ACCESS.READ_ONLY, UNIT.UNKNOWN
    ),
    TYPE.UNKNOWN_D5CB.name: REG_DEF(
        "MULTI_RS", CLASS.NUMERIC, 0xD5CB, ACCESS.READ_ONLY, UNIT.UNKNOWN
    ),
    TYPE.INV_AC_OUT_FREQUENCY.name: REG_DEF(
        "INV_PHNX", CLASS.ENUM, 0xEB03, ACCESS.READ_WRITE
    ),
    TYPE.INV_ECO_LOAD_DETECT_PERIODS.name: REG_DEF(
        "INV_PHNX", CLASS.NUMERIC, 0xEB10, ACCESS.READ_WRITE, UNIT.NONE
    ),
    TYPE.INV_DC_CURRENT.name: REG_DEF(
        "INV_PHNX", CLASS.NUMERIC, 0xEB4E, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.INV_NVM_COMMAND.name: REG_DEF(
        "INV_PHNX", CLASS.ENUM, 0xEB99, ACCESS.READ_WRITE
    ),
    TYPE.INV_DYN_CUTOFF_VOLTAGE.name: REG_DEF(
        "INV_PHNX", CLASS.NUMERIC, 0xEBB1, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.INV_DYN_CUTOFF_FACTOR5.name: REG_DEF(
        "INV_PHNX", CLASS.NUMERIC, 0xEBB2, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.INV_DYN_CUTOFF_FACTOR250.name: REG_DEF(
        "INV_PHNX", CLASS.NUMERIC, 0xEBB3, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.INV_DYN_CUTOFF_FACTOR2000.name: REG_DEF(
        "INV_PHNX", CLASS.NUMERIC, 0xEBB5, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.INV_DYN_CUTOFF_FACTOR.name: REG_DEF(
        "INV_PHNX", CLASS.NUMERIC, 0xEBB7, ACCESS.READ_WRITE, UNIT.NONE
    ),
    TYPE.INV_DYN_CUTOFF_ENABLE.name: REG_DEF(
        "INV_PHNX", CLASS.BOOLEAN, 0xEBBA, ACCESS.READ_WRITE
    ),
    TYPE.MPPT_TRACKER_MODE_1.name: REG_DEF(
        "MPPT_RS", CLASS.ENUM, 0xECC3, ACCESS.READ_ONLY
    ),
    TYPE.PANEL_VOLTAGE_1.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECCB, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.PANEL_POWER_1.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECCC, ACCESS.READ_ONLY, UNIT.W
    ),
    TYPE.PANEL_CURRENT_1.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECCD, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.MPPT_TRACKER_MODE_2.name: REG_DEF(
        "MPPT_RS", CLASS.ENUM, 0xECD3, ACCESS.READ_ONLY
    ),
    TYPE.PANEL_VOLTAGE_2.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECDB, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.PANEL_POWER_2.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECDC, ACCESS.READ_ONLY, UNIT.W
    ),
    TYPE.PANEL_CURRENT_2.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECDD, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.MPPT_TRACKER_MODE_3.name: REG_DEF(
        "MPPT_RS", CLASS.ENUM, 0xECE3, ACCESS.READ_ONLY
    ),
    TYPE.PANEL_VOLTAGE_3.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECEB, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.PANEL_POWER_3.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECEC, ACCESS.READ_ONLY, UNIT.W
    ),
    TYPE.PANEL_CURRENT_3.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECED, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.MPPT_TRACKER_MODE_4.name: REG_DEF(
        "MPPT_RS", CLASS.ENUM, 0xECF3, ACCESS.READ_ONLY
    ),
    TYPE.PANEL_VOLTAGE_4.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECFB, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.PANEL_POWER_4.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECFC, ACCESS.READ_ONLY, UNIT.W
    ),
    TYPE.PANEL_CURRENT_4.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xECFD, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.BATTERY_RIPPLE_VOLTAGE.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xED8B, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.DC_CHANNEL1_VOLTAGE.name: REG_DEF(
        "ANY", CLASS.NUMERIC, 0xED8D, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.DC_CHANNEL1_POWER.name: REG_DEF(
        "BMV", CLASS.NUMERIC, 0xED8E, ACCESS.READ_ONLY, UNIT.W
    ),
    TYPE.DC_CHANNEL1_CURRENT.name: REG_DEF(
        "ANY", CLASS.NUMERIC, 0xED8F, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.LOAD_OUTPUT_STATE.name: REG_DEF(
        "MPPT", CLASS.BOOLEAN, 0xEDA8, ACCESS.READ_ONLY
    ),
    TYPE.LOAD_CURRENT.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDAD, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.MPPT_TRACKER_MODE.name: REG_DEF("MPPT", CLASS.ENUM, 0xEDB3, ACCESS.READ_ONLY),
    TYPE.PANEL_MAXIMUM_VOLTAGE.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDB8, ACCESS.CONSTANT, UNIT.V
    ),
    TYPE.PANEL_VOLTAGE.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDBB, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.PANEL_POWER.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDBC, ACCESS.READ_ONLY, UNIT.W
    ),
    TYPE.PANEL_CURRENT.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDBD, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.PANEL_MAXIMUM_CURRENT.name: REG_DEF(
        "MPPT_RS", CLASS.NUMERIC, 0xEDBF, ACCESS.CONSTANT, UNIT.A
    ),
    TYPE.VOLTAGE_COMPENSATION.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDCA, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.MAXIMUM_POWER_YESTERDAY.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDD0, ACCESS.READ_ONLY, UNIT.W
    ),
    TYPE.YIELD_YESTERDAY.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDD1, ACCESS.READ_ONLY, UNIT.kWh
    ),
    TYPE.MAXIMUM_POWER_TODAY.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDD2, ACCESS.READ_ONLY, UNIT.W
    ),
    TYPE.YIELD_TODAY.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDD3, ACCESS.READ_ONLY, UNIT.kWh
    ),
    TYPE.CHARGER_VOLTAGE.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDD5, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.CHARGER_CURRENT.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDD7, ACCESS.READ_ONLY, UNIT.A
    ),
    TYPE.CHR_ERROR_CODE.name: REG_DEF("CHG", CLASS.ENUM, 0xEDDA, ACCESS.READ_ONLY),
    TYPE.CHR_INTERNAL_TEMPERATURE.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDDB, ACCESS.READ_ONLY, UNIT.CELSIUS
    ),
    TYPE.USER_YIELD.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDDC, ACCESS.READ_ONLY, UNIT.kWh
    ),
    TYPE.SYSTEM_YIELD.name: REG_DEF(
        "MPPT", CLASS.NUMERIC, 0xEDDD, ACCESS.READ_ONLY, UNIT.kWh
    ),
    TYPE.BAT_LOW_TEMP_LEVEL.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDE0, ACCESS.READ_WRITE, UNIT.CELSIUS
    ),
    TYPE.REBULK_VOLTAGE_OFFSET.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDE2, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.EQUALISATION_DURATION.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDE3, ACCESS.READ_WRITE, UNIT.HOUR
    ),
    TYPE.EQUALISATION_CURRENT_LEVEL.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDE4, ACCESS.READ_WRITE, UNIT.PERCENTAGE
    ),
    TYPE.AUTO_EQUALISE_STOP_ON_VOLTAGE.name: REG_DEF(
        "CHG", CLASS.BOOLEAN, 0xEDE5, ACCESS.READ_WRITE
    ),
    TYPE.LOW_TEMP_CHARGE_CURRENT.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDE6, ACCESS.READ_WRITE, UNIT.A
    ),
    TYPE.TAIL_CURRENT.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDE7, ACCESS.READ_WRITE, UNIT.A
    ),
    TYPE.BMS_PRESENT.name: REG_DEF("CHG", CLASS.BOOLEAN, 0xEDE8, ACCESS.READ_WRITE),
    TYPE.BAT_VOLTAGE_SETTING.name: REG_DEF(
        "CHG", CLASS.ENUM, 0xEDEA, ACCESS.READ_WRITE
    ),
    TYPE.BAT_TEMPERATURE.name: REG_DEF(
        "ANY", CLASS.NUMERIC, 0xEDEC, ACCESS.READ_ONLY, UNIT.CELSIUS
    ),
    TYPE.BAT_VOLTAGE.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDEF, ACCESS.READ_ONLY, UNIT.V
    ),
    TYPE.BAT_MAX_CURRENT.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDF0, ACCESS.READ_WRITE, UNIT.A
    ),
    TYPE.BAT_TYPE.name: REG_DEF("CHG", CLASS.ENUM, 0xEDF1, ACCESS.READ_WRITE),
    TYPE.BAT_TEMPERATURE_COMPENSATION.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDF2, ACCESS.READ_WRITE, UNIT.NONE
    ),
    TYPE.BAT_EQUALISATION_VOLTAGE.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDF4, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.BAT_STORAGE_VOLTAGE.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDF5, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.BAT_FLOAT_VOLTAGE.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDF6, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.BAT_ABSORPTION_VOLTAGE.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDF7, ACCESS.READ_WRITE, UNIT.V
    ),
    TYPE.BAT_ABSORPTION_LIMIT.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDFB, ACCESS.READ_WRITE, UNIT.HOUR
    ),
    TYPE.BAT_BULK_LIMIT.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDFC, ACCESS.READ_WRITE, UNIT.HOUR
    ),
    TYPE.AUTOMATIC_EQUALISATION_MODE.name: REG_DEF(
        "CHG", CLASS.NUMERIC, 0xEDFD, ACCESS.READ_WRITE, UNIT.NONE
    ),
    TYPE.ADAPTIVE_MODE.name: REG_DEF("CHG", CLASS.BOOLEAN, 0xEDFE, ACCESS.READ_WRITE),
    TYPE.DC_MONITOR_MODE.name: REG_DEF(
        "BMV71", CLASS.NUMERIC, 0xEEB8, ACCESS.READ_ONLY, UNIT.NONE
    ),
    TYPE.ALARM_BUZZER.name: REG_DEF("BMV", CLASS.BOOLEAN, 0xEEFC, ACCESS.READ_WRITE),
}
