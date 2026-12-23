from gpiozero import PWMOutputDevice, MCP3008
from time import sleep

# Read the potentiometer through MCP3008 analogue input channel 0.
pot = MCP3008(channel=0)

# PWM control signal to the external DC motor driver (BCM GPIO 26).
# Do not connect a DC motor directly to this GPIO pin.
motor_pwm = PWMOutputDevice(26, frequency=1000)

try:
    while True:
        speed = pot.value  # Normalised value from 0.0 to 1.0
        print(round(speed, 3))

        # Use the potentiometer reading as the PWM duty cycle.
        if speed < 0.002:
            motor_pwm.value = 0
        else:
            motor_pwm.value = speed

        sleep(0.1)

except KeyboardInterrupt:
    pass

finally:
    motor_pwm.value = 0
    motor_pwm.close()
    pot.close()
