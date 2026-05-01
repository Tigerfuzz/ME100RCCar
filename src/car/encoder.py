from machine import Pin
from time import sleep

def readEncoder(ENCODER):
    return ENCODER.value()