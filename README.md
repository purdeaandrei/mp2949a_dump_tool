# What is this?

This is a tool to dump all register values from an mp2949a chip.
At present this can be used for debugging.
In the future a script can be written to write back non-volatile values
into the device MTP storage. The simplest application would be to write
compatible configurations into blank freshly-bought mp2949a chips when
replacing them on laptop motherboards being repaired.

Feel free to contribute example dumps from other devices, or a programming script.

# How to collect data

On linux you may need to:
`modprobe i2c-dev`

Then you can run the following to find you i2c adapter:
`sudo i2cdetect -l`

In my case I'm using a Rapsberry Pi Pico with the following firmware:

https://github.com/Nicolai-Electronics/rp2040-i2c-interface

and i2cdetect -l shows:
`i2c-12  i2c             i2c-tiny-usb at bus 003 device 006      I2C adapter`
So my i2c adapter has bus number `12`

Then we can scan the bus:
```
$ sudo i2cdetect -y 12
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:                         -- -- -- -- -- -- -- -- 
10: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
20: 20 -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
30: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
40: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
50: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
60: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
70: -- -- -- -- -- -- -- --
```

So my device sits at address 0x20.

So to dump all registers run:

`sudo python3 dump.py  12 0x20`

You can also run the following to get some more nicely formatted output for debugging purposes:

`sudo python3 inspect.py  12 0x20`

# Example dumps / inspect outputs

* t490_dead:
  This one came from a dead NM-B901 Rev. 1.0 motherboard.
  The board also has the date 2020-04-14 on it.
  It is playing back an error code that platform reset is not deasserting.
  Indeed, platform reset is not deassering. VRRDY of the MP2949a is high.
  The PCH is probably dead.

* t490_working_inhibited:
  This one came from a working NM-B901 Rev. 1.0 motherboard.
  The board also has the date 2020-03-14 on it.
  On this motherboard I have temporarly shorted VRRDY output to make the board
  behave the same way as t490_dead.
  There are some differences to t490_dead, most are readback values fluctuating by a small
  amount, however the VFB buffer trim settings were also different.
  It's not clear if the programming has just been optimized, or if each board is trimmed individually.

* t490_workin_and_on:
  This one is the same board as t490_working_inhibited, except VRRDY is not shorted and the dumps/inspects
  are taken with the machine on.




