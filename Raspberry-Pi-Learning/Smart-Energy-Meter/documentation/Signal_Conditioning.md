# Signal Conditioning

Signal conditioning processes a sensor signal so it is suitable for measurement.

In this project, PT and CT signals must be conditioned before reaching the MCP3008.

- **Scaling:** Keeps signal amplitude within the ADC input range.
- **Rectification:** Converts AC into a unidirectional waveform where the chosen measurement method requires it.
- **Filtering:** Reduces noise or ripple.
- **Biasing/level shifting:** Places the signal within the ADC's allowed input range when needed.
- **Protection:** Helps protect the ADC from overvoltage and transients.

The Day 10 course circuit shows rectifier diodes, capacitors, potentiometers and Zener diodes. A bridge rectifier uses four diodes for full-wave rectification; a capacitor can reduce ripple; a potentiometer can provide an adjustable divider; and a correctly designed Zener circuit can clamp or regulate voltage.

Rectifying and smoothing an AC signal removes waveform information. The resulting DC level is not automatically a true-RMS measurement.

This is explanatory documentation, not a construction guide. Never connect mains voltage to a breadboard, Raspberry Pi or ADC.
