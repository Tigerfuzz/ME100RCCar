# controller main control loop

# use Atri's ESP for this

# process:
# establish espNOW connection with car ESP32
# start main loop:
# 1. take in joystick inputs and map into commands to be sent to car ESP32
# 2. measure IMU data. have helper files to capture all the relevant files

# WLAN setup
sta = network.WLAN(network.STA_IF)  # Or network.AP_IF
sta.active(True)
sta.disconnect()

# espNOW setup
e = espnow.ESPNow()
e.active(True)
peer = b'\xf4\x65\x0b\x30\x99\x28' # car ESP32 MAC address

e.add_peer(peer)

# joysticks setup
# joystick 1
# VRX, VRY
# joystick 2
# VRX, VRY

# main program monitoring joystick values
try:
  while True:

    # take in joystick data
    # joystick reading


    # send joystick data
    e.send(peer, str(________).encode(), True)

    # rate limiter
    time.sleep(0.01) # update every 10 milliseconds
except KeyboardInterrupt:
        pass

