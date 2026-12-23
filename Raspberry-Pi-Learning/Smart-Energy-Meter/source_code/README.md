# Source Code

## `EnergyMeter.py`

Course-provided Python program for the Day 10 Smart Energy Meter lesson.

It:
- Implements `readadc()` to communicate with an MCP3008 using GPIO-controlled SPI.
- Reads channel 0 as a voltage-related signal and channel 1 as a current-related signal.
- Applies scaling factors to estimate voltage and current.
- Calculates power as voltage multiplied by current.
- Accumulates readings over a 60-iteration interval and prints a value labelled kWh.

## Limitations
- The constants `1.8` and `200` are circuit-specific scaling factors and require calibration.
- The energy calculation is dimensionally incorrect: summing power samples and dividing by 60 produces an average-power-like quantity, not energy in kWh.
- The program does not calculate true-RMS voltage/current or real AC power from sampled waveforms.
- The code has not been physically tested or calibrated.

The file is retained as a course example, not presented as independently developed or verified code.
