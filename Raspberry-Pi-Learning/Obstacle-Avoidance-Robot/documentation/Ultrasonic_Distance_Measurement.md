# Ultrasonic Distance Measurement

HC-SR04 measures the time taken by an ultrasonic pulse to travel to an object and return as an echo.

## Pins
- VCC: sensor supply
- TRIG: trigger input
- ECHO: echo pulse output
- GND: ground

## Sequence
1. Keep TRIG low while the sensor settles.
2. Apply a trigger pulse of about 10 microseconds.
3. The sensor transmits an ultrasonic burst.
4. ECHO goes high for the measured echo interval.
5. Measure the ECHO high-pulse duration.

## Formula
`distance = (speed of sound × round_trip_time) / 2`

At about 20 °C, speed of sound is approximately 343 m/s. The code uses the equivalent conversion to centimetres:

`distance_cm = pulse_duration_seconds × 17150`

Divide by two because the time includes the outgoing and returning journeys.

## Limitations and electrical caution
Readings depend on target angle, material, temperature and sensor range. The code uses timeouts for missing echoes. HC-SR04 ECHO is commonly 5 V, while Raspberry Pi GPIO is 3.3 V tolerant. Use a voltage divider or level shifter.
