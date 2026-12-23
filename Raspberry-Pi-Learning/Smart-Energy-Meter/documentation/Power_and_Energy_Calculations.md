# Voltage, Current, Power and Energy

Voltage is measured in volts (V), current in amperes (A).

For DC, or a suitable resistive load under the relevant assumptions:
`P = V × I`

For general AC loads, real power is the average instantaneous product:
`P = average(v(t) × i(t))`

For sinusoidal AC:
`P = Vrms × Irms × power factor`

## Energy
For constant power:
`Energy (Wh) = Power (W) × Time (hours)`
`Energy (kWh) = Power (W) × Time (hours) / 1000`

One electricity billing unit is 1 kWh.

For varying power, energy is calculated by integrating power over time, or approximated by summing each power sample multiplied by its sample interval.

## Issue in the supplied code
The program accumulates 60 power readings, calculates `energyperhour = energy/60`, then divides by 1000. This is an average-power-like value divided by 1000, not energy in kWh.

If power samples are in watts and taken one second apart:
`Energy (kWh) ≈ sum(P_i × 1 second) / 3,600,000`

This assumes valid power readings and a one-second sample interval. The course program's scaling and AC power method also require validation.
