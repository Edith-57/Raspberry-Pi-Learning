# Pulse Width Modulation (PWM)

## 1. What is PWM?
Pulse Width Modulation controls the average power delivered to a load by switching a digital signal between LOW and HIGH. Its duty cycle determines the proportion of each period for which the signal is HIGH.

## 2. Duty cycle
`Duty cycle (%) = (HIGH time / Total period) × 100`

- 25%: HIGH for one-quarter of each period.
- 50%: HIGH for half of each period.
- 75%: HIGH for three-quarters of each period.

The Day 9 presentation illustrates these duty cycles on page 5.

## 3. PWM and DC motor speed
When PWM is applied to a suitable motor-driver circuit, changing the duty cycle changes the average voltage/power delivered to the motor. Increasing duty cycle will generally increase motor speed under comparable load and supply conditions. Actual speed also depends on motor characteristics, supply voltage, load and driver losses.

## 4. Frequency
PWM frequency is the number of PWM cycles per second, measured in hertz (Hz). Frequency and duty cycle are separate parameters.

## 5. Safety
Never connect a DC motor directly to a Raspberry Pi GPIO pin. Use a suitable motor driver or switching transistor/MOSFET, an appropriate motor power supply, and flyback protection for inductive loads. Verify the circuit against component datasheets.
