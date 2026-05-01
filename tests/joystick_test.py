from machine import Pin, ADC, DAC
import time

VRX = ADC(Pin(12))
VRY = ADC(Pin(27))

VRX.atten(ADC.ATTN_11DB)
VRY.atten(ADC.ATTN_11DB)

while True:

    print(VRX.read(), VRY.read())
    time.sleep(0.1)
    

