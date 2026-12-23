# GPIO Connections for the LCD

The course examples configure the LCD using **BCM GPIO numbering**.

## 1. Pin mapping from the supplied code

| LCD signal | Raspberry Pi BCM GPIO | Raspberry Pi physical header pin |
|---|---:|---:|
| RS | GPIO 7 | 26 |
| E | GPIO 8 | 24 |
| D4 | GPIO 25 | 22 |
| D5 | GPIO 24 | 18 |
| D6 | GPIO 23 | 16 |
| D7 | GPIO 18 | 12 |

The mapping is taken from the pin assignments in the supplied Python examples.

## 2. Control and data signals

- **RS:** selects command mode or character-data mode.
- **E:** provides the enable pulse used to latch information.
- **D4–D7:** carry the four data bits used in 4-bit communication.

## 3. BCM numbering versus physical numbering

These are two different ways of identifying Raspberry Pi header pins:

- **BCM numbering** refers to the GPIO number assigned by the Broadcom chip.
- **Physical numbering** refers to the pin's position on the 40-pin header.

For example, BCM GPIO 25 is physical header pin 22. They identify the same connection.

## 4. Other LCD connections

A complete LCD circuit also needs power, ground, contrast adjustment and (if used) backlight connections. Their wiring depends on the exact LCD module and its datasheet; they are not specified by the six GPIO assignments above.

## 5. Electrical precautions

Raspberry Pi GPIO pins use 3.3 V logic and are not 5 V tolerant. Check the LCD module's logic-level requirements before wiring. Use appropriate level shifting if the LCD's inputs require it. Never apply 5 V directly to a Raspberry Pi GPIO pin.

## Testing status

This mapping documents the supplied code. It has not been verified through physical wiring or hardware testing.
