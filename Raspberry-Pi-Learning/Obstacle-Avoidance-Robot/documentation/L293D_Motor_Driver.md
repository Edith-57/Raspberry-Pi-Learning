# L293D Motor Driver

L293D is a dual H-bridge motor driver. It lets a low-power controller control the direction of two DC motors using a separate motor supply.

Raspberry Pi GPIO pins provide logic signals and must not power motors directly.

## Typical H-bridge direction logic

| Input 1 | Input 2 | Typical action |
|---|---|---|
| LOW | LOW | Coast/stop |
| HIGH | LOW | One direction |
| LOW | HIGH | Opposite direction |
| HIGH | HIGH | Brake (driver/configuration dependent) |

The enable input must also be configured correctly. Verify the actual L293D pinout, enable pins, motor supply and wiring against the datasheet. Connect the Pi ground and driver logic ground.
