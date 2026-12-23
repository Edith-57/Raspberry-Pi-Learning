# Smart Energy Meter System

Day 10 course material on sensing voltage and current, estimating power, and calculating electrical energy.

## System overview
1. A potential transformer (PT) provides a reduced, isolated voltage-related signal.
2. A current transformer (CT) provides a current-related signal.
3. Signal conditioning scales and protects these signals for the ADC.
4. An MCP3008 converts the conditioned analogue signals into digital readings.
5. The Raspberry Pi reads the ADC over SPI and performs calculations.

## Topics
PT and CT; signal conditioning; rectification and filtering; MCP3008 10-bit ADC; SPI; voltage, current, power and energy calculations.

## Source code
`source_code/EnergyMeter.py` is the course-provided program. It manually communicates with the MCP3008 using GPIO-controlled (bit-banged) SPI. Its scaling constants and energy calculation have not been independently validated.

The supplied code accumulates power samples, divides the sum by 60, and then divides by 1000 while labelling the result kWh. This does not correctly convert the samples into energy in kWh.

## Testing status
Not physically tested or calibrated on a Raspberry Pi energy-meter circuit.

## Electrical safety
This project concerns mains AC. Do not build or connect a mains circuit based only on this repository or course slides. Mains measurement requires appropriately rated isolation, fusing, enclosures, protection and qualified supervision. Never connect mains voltage directly to a Raspberry Pi or MCP3008. A CT secondary must not be left open-circuit while primary current flows unless its manufacturer explicitly permits it.
