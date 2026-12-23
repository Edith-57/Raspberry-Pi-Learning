# Analogue-to-Digital Conversion with MCP3008

## 1. Why an ADC is needed
A potentiometer produces a variable analogue voltage. Raspberry Pi GPIO is digital and cannot directly measure a continuously varying analogue voltage. An analogue-to-digital converter (ADC) converts the input voltage into a digital number.

## 2. MCP3008
The MCP3008 is a 10-bit ADC with eight analogue input channels. A 10-bit result has 2^10 = 1024 possible codes, numbered from 0 to 1023. The Day 9 presentation identifies the MCP3008 as the external ADC used in the exercise.

## 3. Reading the potentiometer
The potentiometer wiper provides a variable voltage to an MCP3008 analogue input. The Raspberry Pi reads the converted value from the ADC.

In the adapted program:
```python
pot = MCP3008(channel=0)
speed = pot.value
```
With gpiozero, `pot.value` is a normalised reading from 0.0 to 1.0.

## 4. Converting ADC code to voltage
For an ideal 10-bit ADC, a commonly used estimate is:
`Vin ≈ (ADC code / 1023) × Vref`
Check the ADC datasheet and circuit reference voltage for the exact transfer relationship.

## 5. Connection to motor control
The potentiometer sets the requested motor speed. The MCP3008 converts that analogue setting into a digital value. The program uses the normalised value as a PWM duty-cycle command.
