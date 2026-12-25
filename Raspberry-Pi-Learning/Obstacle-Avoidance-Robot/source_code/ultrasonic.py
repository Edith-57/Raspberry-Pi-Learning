import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
TRIG = 2
ECHO = 3

GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)
GPIO.output(TRIG, False)
time.sleep(2)  # Allow the sensor to settle.


def val():
    GPIO.output(TRIG, True)
    time.sleep(0.00001)  # Send a 10-microsecond trigger pulse.
    GPIO.output(TRIG, False)

    timeout = time.time() + 0.03
    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()
        if pulse_start > timeout:
            return None

    timeout = time.time() + 0.03
    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()
        if pulse_end > timeout:
            return None

    pulse_duration = pulse_end - pulse_start
    distance = pulse_duration * 17150  # Converts round-trip time to cm.
    return round(distance, 2)


try:
    while True:
        distance = val()
        print("No echo received" if distance is None else f"Distance: {distance} cm")
        time.sleep(0.1)
except KeyboardInterrupt:
    pass
finally:
    GPIO.cleanup()  # Release GPIO pins.
