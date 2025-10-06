# SPDX-License-Identifier: GPL-2.0-or-later

import smbus, sys, ast
from registers import pmbus_registers

if len(sys.argv) != 3:
    print(f"Usage: {sys.argv[0]} i2c_bus_number i2c_slave_address")
    sys.exit(-1)

busnr = ast.literal_eval(sys.argv[1])
daddr = ast.literal_eval(sys.argv[2])

bus = smbus.SMBus(busnr)

def set_page(page):
    bus.write_byte_data(daddr, 0x00, page)

for page in range(3):
    set_page(page)
    for (raddr, name, access, bytes, pages) in pmbus_registers:
        if raddr == 0 or access=="send" or bytes=="0":
            continue
        if page >= pages:
            continue
        if bytes == 1:
            value = bus.read_byte_data(daddr, raddr)
            print(f"{page}, 0x{raddr:02x}, 0x{value:02x}")
        elif bytes == 2:
            value = bus.read_word_data(daddr, raddr)
            print(f"{page}, 0x{raddr:02x}, 0x{value:04x}")
        else:
            print("error")
            sys.exit(-1)
set_page(0)
