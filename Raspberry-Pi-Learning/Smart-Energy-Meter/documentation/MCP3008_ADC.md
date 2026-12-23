# MCP3008 Analogue-to-Digital Converter

The MCP3008 is a 10-bit ADC with eight analogue input channels. It converts an analogue input voltage into a digital code.

## Resolution
`2^10 = 1024` possible codes, ranging from 0 to 1023.

For an ideal unipolar input:
`ADC code ≈ (Vin / Vref) × 1023`
`Vin ≈ (ADC code / 1023) × Vref`

The reference voltage and input range must follow the MCP3008 datasheet and actual circuit design.

## Channels in this project

| Channel | Intended signal |
|---|---|
| CH0 | Voltage-related conditioned signal |
| CH1 | Current-related conditioned signal |

The ADC measures voltage at its input pin. It does not directly measure mains voltage or load current; those quantities are inferred using sensors and calibration circuitry.

The course program reads the channels using `readadc(0, ...)` and `readadc(1, ...)`. Scaling factors depend on the PT, CT, conditioning circuit and calibration; they are not universal constants.
