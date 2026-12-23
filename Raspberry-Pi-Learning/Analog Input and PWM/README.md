# Analogue Input and PWM Motor Control

This section documents the Day 9 Raspberry Pi course material on reading an analogue input with an MCP3008 ADC and using PWM to control a DC motor through a driver stage. The course video demonstrates motor speed control.

## Topics
- Pulse Width Modulation (PWM) and duty cycle
- Analogue-to-digital conversion (ADC)
- MCP3008 10-bit ADC
- SPI communication
- Potentiometer as a variable analogue input
- PWM-based DC motor speed control

## Hardware concept
The potentiometer provides an adjustable analogue voltage. The MCP3008 converts it into a digital reading that the Raspberry Pi reads over SPI. The program uses that reading as the PWM duty-cycle command for an external motor-driver stage.

A Raspberry Pi GPIO pin must not power a DC motor directly. Use a suitable transistor/MOSFET or motor-driver circuit, an appropriate external motor supply and flyback protection where required. Verify the actual circuit and component datasheets.

## Source-code status
`source_code/dc_motor_pwm.py` is an adapted version of the supplied course example. The supplied file used `PWMLED` and an `led` variable, while the course video reportedly demonstrated a motor. The adapted file uses `PWMOutputDevice` and `motor_pwm` for the PWM control signal to an external motor driver.

## Testing status
Not physically tested on Raspberry Pi hardware. This is documented as an adapted learning example, not verified hardware-tested code.
