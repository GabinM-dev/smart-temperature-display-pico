from machine import ADC, I2C, Pin, RTC
from pico_i2c_lcd import I2cLcd
import time
import math


adc = ADC(26)

R_fixed = 10000     
B = 3950             
T0 = 298.15          
R0 = 10000           


i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=100000)
lcd = I2cLcd(i2c, 0x27, 2, 16)


rtc = RTC()
rtc.datetime((2026, 3, 18, 3, 0, 0, 0, 0))  


lcd.putstr("Starting...")
time.sleep(2)
lcd.clear()


while True:
 
    V = adc.read_u16() / 65535 * 3.3

   
    if V == 0:
        continue
    print(V)
   
    R_therm = R_fixed * ((3.3 - V) / V)


    V = adc.read_u16() / 65535 * 3.3
    temp_C = (V - 0.62) * (78 / (3.0 - 0.62)) + 22

    print("Temp: {:.2f} C".format(temp_C))

  
    lcd.move_to(0, 0)
    lcd.putstr("Temp: {:.2f} C  ".format(temp_C))


    year, month, day, _, _, _, _, _ = rtc.datetime()
    lcd.move_to(0, 1)
    lcd.putstr("{:02d}/{:02d}/{:04d} ".format(day, month, year))

    time.sleep(1)