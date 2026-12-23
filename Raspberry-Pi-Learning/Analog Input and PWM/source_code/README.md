# Source Code

## `dc_motor_pwm.py`

An adapted version of the supplied Day 9 course example for PWM-based DC motor speed control.

- Reads the potentiometer through MCP3008 channel 0.
- Uses the normalised ADC reading as the PWM duty-cycle command.
- Sends PWM from BCM GPIO 26 to an external motor-driver stage.
- Prints the potentiometer reading for observation.

**Important:** The supplied Python file instantiated `PWMLED` and named the output `led`. This adapted version uses `PWMOutputDevice` and `motor_pwm` to represent the motor-driver control output. A GPIO pin cannot drive a DC motor directly.

## Dependencies
The program uses `gpiozero` and `time`. The MCP3008 requires SPI to be enabled and wired correctly.

## Testing
Not physically tested on a Raspberry Pi. Treat this as an adapted learning example, not verified hardware-tested code.
