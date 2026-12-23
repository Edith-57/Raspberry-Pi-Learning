# Smart Energy Meter – System Architecture

## Purpose
Estimate voltage, current, power and electrical energy associated with a load.

| Block | Role |
|---|---|
| Potential transformer (PT) | Provides a reduced, isolated voltage-related signal when correctly selected and installed. |
| Current transformer (CT) | Provides a current-related signal from the load conductor. |
| Signal conditioning | Scales, biases, filters and protects signals for the ADC. |
| MCP3008 | Converts analogue input voltages into 10-bit digital readings. |
| Raspberry Pi | Reads ADC data and performs calculations. |

```text
AC supply / load
   |             |
  PT            CT
   |             |
Voltage signal  Current signal
   |             |
Signal conditioning circuits
   |             |
MCP3008 ADC (two analogue channels)
   |
Raspberry Pi over SPI
   |
Voltage/current estimates -> power estimate -> energy estimate
```

This is a conceptual block diagram, not a mains wiring diagram.

## Measurement limitation
A rectified and smoothed signal does not preserve the complete AC waveform. Accurate RMS measurements and real power generally require appropriate waveform sampling, calibration and signal processing. AC real power depends on the instantaneous product of voltage and current, including their phase relationship.
