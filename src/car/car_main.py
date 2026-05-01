# car main program loop

# use Jacob's ESP for this

# goals:
# establish ESPNow connection with controller ESP32
# take in inputs from controller communication --> turn into motor output
# 1. left joystick will be turning movement -- servo motor PWM
# 2. right joystick will be driving movement -- drive motors with two pin PWM
# read IMU data
# 1. crash detection
# 2. trajectory/accel/velocity plotting

#from board import get_pin
from time import sleep, ticks_ms
from micropython import schedule
import machine

import network
import espnow

# WLAN setup
sta = network.WLAN(network.STA_IF)
sta.active(True)
sta.disconnect()

# ESPNow setup
e = espnow.ESPNow()
e.active(True)

# drive motor setup
leftWheelV = Pin(32, mode=Pin.OUT)
leftWheelG = Pin(15, mode=Pin.OUT)
rightWheelV = Pin(XX, mode=Pin.OUT)
rightWheelG = Pin(XX, mode=Pin.OUT)

# steering motor setup
steer = Pin(XX, mode=Pin.OUT)

while True:
    host, msg = e.recv()
    if msg:             # msg == None if timeout in recv()
        print(host, msg)
        if msg == b'end':
            break

