# Project Overview

The obstacle-avoidance robot senses an object in front of it and changes its movement according to a distance threshold.

## Functional blocks
1. **Sensing:** HC-SR04 measures distance.
2. **Processing:** Raspberry Pi calculates distance from ECHO pulse duration.
3. **Decision:** Python compares distance with a threshold.
4. **Actuation:** L293D drives two DC motors.

The course example uses a 5 cm threshold: turn right below it, otherwise move forward. This is a basic demonstration rule, not a complete navigation algorithm.
