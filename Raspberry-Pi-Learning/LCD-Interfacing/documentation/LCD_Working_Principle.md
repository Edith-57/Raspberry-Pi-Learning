# Working Principle of a 16×2 Character LCD

## 1. What is a 16×2 LCD?

A 16×2 character LCD is a display module that can show 16 characters on each of its two rows, for a total of 32 character positions. A common module uses an HD44780-compatible controller.

Each character is formed within a character cell, commonly using a 5-column by 8-row dot pattern.

## 2. How does it display information?

The LCD controller receives commands and character data from a host device, such as a Raspberry Pi. It interprets the received information and updates the display.

The host communicates with the LCD through control and data signals.

## 3. Important LCD pins

| Signal | Function |
|---|---|
| VSS | Ground (GND). |
| VDD | LCD power supply. Check the module specification. |
| VO | Contrast adjustment input. |
| RS | Register Select: chooses command or data register. |
| RW | Read/Write: selects read or write operation. |
| E | Enable: latches information into the LCD. |
| D0–D7 | Parallel data bus. In 4-bit mode, D4–D7 are used. |
| A / K | Backlight anode and cathode on many modules. |

## 4. RS – Register Select

RS selects how the LCD interprets the information on its data bus:

- **RS = 0:** instruction/command register. Examples include clearing the display or setting the cursor position.
- **RS = 1:** data register. The byte is interpreted as character data to display.

## 5. RW – Read/Write

RW selects the direction of communication:

- **RW = 0:** the host writes to the LCD.
- **RW = 1:** the host reads from the LCD.

Many simple projects connect RW to ground because they only write to the display.

## 6. E – Enable

The Enable signal controls when the LCD accepts the information present on its control and data lines. The host sets RS and the data lines, then generates the required Enable pulse so the LCD can latch the information.

## 7. Contrast and backlight

VO controls character contrast and is commonly connected to the wiper of a potentiometer. The backlight illuminates the display; its electrical requirements depend on the LCD module.

## 8. Connection to the course programs

The supplied examples use RS, E and four data lines (D4–D7). This is a 4-bit interface. The exact GPIO mapping is documented in `GPIO_Connections.md`.

## Safety note

Raspberry Pi GPIO operates at 3.3 V logic and is not 5 V tolerant. Do not connect a 5 V signal directly to a GPIO pin. Verify the LCD module's supply and input logic-level requirements and use suitable level shifting where necessary.
