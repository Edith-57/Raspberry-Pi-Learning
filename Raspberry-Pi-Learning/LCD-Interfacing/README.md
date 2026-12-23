# 16×2 LCD Interfacing with Raspberry Pi

## Objective

Study how a Raspberry Pi communicates with a 16×2 character LCD using GPIO signals.

## Concepts covered

- Structure and operation of a 16×2 character LCD
- LCD control signals: RS, RW and E
- Data pins D4–D7
- 4-bit communication
- GPIO pin mapping using BCM numbering
- LCD initialisation and character display
- Creating custom characters using CGRAM

## Source programs

The `source_code/` directory contains four examples supplied with the Pantech Raspberry Pi course:

| Program | Purpose |
|---|---|
| `lcdText.py` | Displays a basic text message. |
| `lcdBlinkText.py` | Repeatedly displays and clears a message. |
| `lcdPi.py` | Implements LCD initialisation and data transfer using GPIO. |
| `lcdSmily.py` | Creates and displays a custom character. |

These are course-provided examples, not original implementations.

## Documentation

The `documentation/` directory contains explanations of the LCD working principle, GPIO connections, 4-bit communication and custom characters.

## Hardware and testing status

The programs have been reviewed for learning. They have **not been physically tested** on a Raspberry Pi and LCD. The Raspberry Pi-specific libraries and GPIO interface require a compatible Raspberry Pi environment and connected hardware.

## Electrical safety

Raspberry Pi GPIO uses 3.3 V logic and its GPIO pins are not 5 V tolerant. Before making physical connections, verify the LCD module's supply and logic-level requirements. Use suitable level shifting where required, and do not connect a 5 V signal directly to a Raspberry Pi GPIO input.
