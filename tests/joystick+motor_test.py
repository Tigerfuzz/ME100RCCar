from machine import Pin, ADC, DAC
import time

# define joystick GPIO
VRX = ADC(Pin(12))

VRX.atten(ADC.ATTN_11DB)
zeroPoint = 1885
zeroTolerance = 6
minPoint = 0
maxPoint = 4095

# Define pins to use with DRV8833
leftWheelV = Pin(32, mode=Pin.OUT)
leftWheelG = Pin(15, mode=Pin.OUT)

# PWM function for ease of use
def pwm_percent(percent):
    out = int(percent * 1023 / 100)
    return out

while True:

    if (VRX.read() <= zeroPoint + zeroTolerance and VRX.read() >= zeroPoint - zeroTolerance):
        # 0 motor speed, tolerance accounts for potentiometer noise
        leftPWMV = PWM(leftWheelV, freq=10, duty=pwm_percent(0))
        leftPWMG = PWM(leftWheelG, freq=10, duty=pwm_percent(0))

    elif (VRX.read() > zeroPoint + zeroTolerance):
        # for forward motion, scale based off of distance from zeroPoint to enable forward/backward ranges
        dutyPercent = VRX - zeroPoint / maxPoint - zeroPoint

        leftPWMV = PWM(leftWheelV, freq=10, duty=pwm_percent(dutyPercent))
        leftPWMG = PWM(leftWheelG, freq=10, duty=pwm_percent(0))

    elif (VRX.read() < zeroPoint - zeroTolerance):

        # flip direction to backward while keeping linear scaling
        dutyPercent = zeroPoint - VRX / zeroPoint

        leftPWMV = PWM(leftWheelV, freq=10, duty=pwm_percent(0))
        leftPWMG = PWM(leftWheelG, freq=10, duty=pwm_percent(dutyPercent))

    else:
        print("weird stuff is happening")

    print(VRX.read())
    time.sleep(0.1)