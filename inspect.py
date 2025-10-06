# SPDX-License-Identifier: GPL-2.0-or-later

I2C_ADDRESS = 0x20

def set_page(page):
    bus.write_byte_data(I2C_ADDRESS, 0x00, page)

def READ_VIN():
    return (bus.read_word_data(I2C_ADDRESS, 0x88) & 0xff) * 0.125

def READ_VOUT():
    return (bus.read_word_data(I2C_ADDRESS, 0x8b) & 0xff)

def READ_IOUT():
    return (bus.read_word_data(I2C_ADDRESS, 0x8c) & 0x7ff) * 0.25

def READ_TEMPERATURE():
    return (bus.read_word_data(I2C_ADDRESS, 0x8D) & 0xff)

def READ_POUT():
    return (bus.read_word_data(I2C_ADDRESS, 0x96) & 0x1ff) * 0.5

def READ_PIN():
    return (bus.read_word_data(I2C_ADDRESS, 0x97) & 0x1ff) * 0.5

def OPERATION_MODE():
    return bus.read_byte_data(I2C_ADDRESS, 0x01)

def LAST_FAULT_BLOCK():
    return bus.read_word_data(I2C_ADDRESS, 0x07)

#def READ_VOUT_COMMAND():
#    return (bus.read_word_data(I2C_ADDRESS, 0x21) & 0xff)

def MFR_VOUT_MAX():
    return (bus.read_word_data(I2C_ADDRESS, 0x24) & 0xff)

def READ_VIN_ON():
    return (bus.read_word_data(I2C_ADDRESS, 0x35) & 0xff) * 0.125

def READ_VIN_OFF():
    return (bus.read_word_data(I2C_ADDRESS, 0x36) & 0xff) * 0.125

def READ_VIN_OV_FAULT_LIMIT():
    return (bus.read_word_data(I2C_ADDRESS, 0x55) & 0xff) * 0.125

def READ_VIN_UV_WARNING_LIMIT():
    return (bus.read_word_data(I2C_ADDRESS, 0x58) & 0xff) * 0.125

def READ_STATUS_VOUT():
    return bus.read_byte_data(I2C_ADDRESS, 0x7A)

def READ_STATUS_IOUT():
    return bus.read_byte_data(I2C_ADDRESS, 0x7B)

def READ_STATUS_INPUT():
    return bus.read_byte_data(I2C_ADDRESS, 0x7C)


def decode_operation(code):
    if (code & 0b1100_0000) == 0:
        return "immediate off"
    elif (code & 0b1111_0000) == 0b1000_0000:
        return "normal on"
    elif (code & 0b1111_0100) == 0b1001_0000:
        return "margin low"
    elif (code & 0b1111_0100) == 0b1010_0000:
        return "margin high"
    elif (code & 0b1111_1100) == 0b1001_0100:
        return "margin low, ignore fault (ignore UV)"
    elif (code & 0b1111_1100) == 0b1010_0100:
        return "margin high, ignore fault (ignore OV2)"
    return "unexpected"

picks = [
["Current of phase 1"],
["Current of phase 2"],
["Current of phase 3"],
["Current of phase 4"],
["Current of phase 5"],
["Current of phase 6"],
["Input voltage"],
["VFB of Rail A"],
["VDIFF of Rail A"],
["IMONA voltage"],
["PMBus address (ADDR voltage)"],
["VFB of Rail B"],
["VDIFF of Rail B"],
["IMONB voltage"],
["PSYS voltage"],
["VFB of Rail C"],
["VDIFF of Rail C"],
["IMONC voltage"],
["Temp voltage"],
["Bias on time of Rail A"],
["Present VID of Rail A"],
["VID + offset in SVID of Rail A"],
["Vo_comp of Rail A"],
["Bias on time of Rail B"],
["Present VID of Rail B"],
["VID + offset in SVID of Rail B"],
["Vo_comp of Rail B"],
["Bias on time of Rail C"],
["Present VID of Rail C"],
["VID + offset in SVID of Rail C"],
["Vo_comp of Rail C"]
]

assert len(picks) == 0x1e + 1

def info_perpage():
    print(f"  Vout: {READ_VOUT()} SVID units")
    print(f"  Iout: {READ_IOUT()} A")
    print(f"  Pout: {READ_POUT()} W")
    opmode = OPERATION_MODE()
    print(f"  Operation mode: 'b{opmode:b} {decode_operation(opmode)}")
    print(f"  Last Fault Block: 0x{LAST_FAULT_BLOCK():x}")
#    print(f"  VOUT_COMMAND: {READ_VOUT_COMMAND()}")
    print(f"  MFR_VOUT_MAX: {MFR_VOUT_MAX()}")
    print(f"  STATUS_VOUT: 0x{READ_STATUS_VOUT():x}")
    print(f"  STATUS_IOUT: 0x{READ_STATUS_IOUT():x}")

def info():
    set_page(0)
    print(f"Vin voltage: {READ_VIN()} V")
    print(f"Temperature: {READ_TEMPERATURE()} degC")
    print(f"Pin: {READ_PIN()} W")
    set_page(0)
    print("Rail A:")
    info_perpage()
    set_page(1)
    print("Rail B:")
    info_perpage()
    set_page(2)
    print("Rail C:")
    info_perpage()
    set_page(0)
    print("Picks:")
    for i in range(len(picks)):
        bus.write_word_data(I2C_ADDRESS, 0x2c, i << 11)
        value = bus.read_word_data(I2C_ADDRESS, 0x2c)
        print(f"  {picks[i][0]:>30} : {value & 0x3f}")
    print(f"Sync result of the analog temp fault signal: {(value >> 10) & 1}")
    print(f"VIN_ON: {READ_VIN_ON()} V")
    print(f"VIN_OFF: {READ_VIN_OFF()} V")
    print(f"VIN_OV_FAULT_LIMIT: {READ_VIN_OV_FAULT_LIMIT()} V")
    print(f"VIN_UV_WARNING_LIMIT: {READ_VIN_UV_WARNING_LIMIT()} V")
    print(f"STATUS_INPUT: 0x{READ_STATUS_INPUT():x}")
    print(f"MFR_PHASE_CFG: 0x{bus.read_byte_data(I2C_ADDRESS, 0xca):x}")
    print(f"T_DX_DROPPH_V_LOWFS: 0x{bus.read_word_data(I2C_ADDRESS, 0xcb):x}")




#sudo apt-get install python3-smbus
# TODO change busnumber
busnumber = 12
import smbus
bus = smbus.SMBus(busnumber)

info()
