import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
MOTOR_PINS = [12, 16, 20, 21]  # L293D input pins; match these to the wiring.

for pin in MOTOR_PINS:
    GPIO.setup(pin, GPIO.OUT)
GPIO.setwarnings(False)


def Front():
    GPIO.output(12, True)
    GPIO.output(16, False)
    GPIO.output(20, True)
    GPIO.output(21, False)


def Back():
    GPIO.output(12, False)
    GPIO.output(16, True)
    GPIO.output(20, False)
    GPIO.output(21, True)


def Left():
    GPIO.output(12, True)
    GPIO.output(16, False)
    GPIO.output(20, False)
    GPIO.output(21, True)
    time.sleep(0.5)
    Stop()


def Right():
    GPIO.output(12, False)
    GPIO.output(16, True)
    GPIO.output(20, True)
    GPIO.output(21, False)
    time.sleep(0.5)
    Stop()


def Stop():
    for pin in MOTOR_PINS:
        GPIO.output(pin, False)


def cleanup():
    Stop()
    GPIO.cleanup()  # Release GPIO pins when finished.
