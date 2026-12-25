# Obstacle Avoidance Robot

Day 13 Raspberry Pi project using an HC-SR04 ultrasonic sensor and an L293D dual H-bridge motor driver.

## Operation
1. Raspberry Pi sends a 10-microsecond pulse to TRIG.
2. HC-SR04 sends ultrasound and detects its echo.
3. Raspberry Pi measures the ECHO pulse duration and calculates distance.
4. The controller compares distance with a 5 cm threshold.
5. Below 5 cm it turns right; otherwise it moves forward.

## Hardware
- Raspberry Pi 3 Model B/B+
- HC-SR04 ultrasonic sensor
- L293D motor driver
- Two DC motors, robot chassis and suitable motor battery
- Breadboard and jumper wires

## Course GPIO assignments (BCM numbering)
- TRIG: GPIO 2
- ECHO: GPIO 3
- Motor inputs: GPIO 12, 16, 20, 21

Verify every connection against your actual circuit. These assignments are not universal.

## Software
Raspberry Pi OS, Python 3 and `RPi.GPIO`.

Run distance test:
```bash
python3 source_code/ultrasonic.py
```

Run robot controller:
```bash
python3 source_code/ObstacleAvoidance.py
```
Stop with Ctrl+C.

## Safety
- Raspberry Pi GPIO is 3.3 V tolerant. HC-SR04 ECHO is commonly 5 V; use a voltage divider or level shifter before connecting it to the Pi.
- Never power motors directly from GPIO. Use a suitable motor driver and motor supply.
- Connect Pi ground and motor-driver logic ground.
- Check L293D enable pins and wiring against its datasheet.
- Test with wheels raised and a way to disconnect power.
- The simple rule turns right when close; it does not check whether the right side is clear.

## Testing status
The scripts document the course implementation and its logic. They have not been physically tested on a Raspberry Pi robot in this learning setup.
