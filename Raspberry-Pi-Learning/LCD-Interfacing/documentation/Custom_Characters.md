# Creating Custom Characters on a 16×2 LCD

## 1. What is a custom character?

A character LCD usually includes a built-in character set. Many HD44780-compatible displays also allow a small number of user-defined characters.

A common 5×8 character cell is made from eight rows, with five visible dot positions in each row.

## 2. Representing a character using binary

Each row can be represented by five bits:

- `1` means the corresponding dot is on.
- `0` means the corresponding dot is off.

Eight rows form the complete 5×8 pattern.

For example, the supplied `lcdSmily.py` program defines a smiley pattern:

```python
smiley = (
    0b00000,
    0b01010,
    0b01010,
    0b00000,
    0b10001,
    0b10001,
    0b01110,
    0b00000,
)
```

Each binary value describes one row of the character.

## 3. CGRAM

CGRAM stands for Character Generator RAM. It stores user-defined character patterns.

On common HD44780-compatible controllers, up to eight custom 5×8 characters can be stored in CGRAM at a time.

## 4. How the supplied program uses it

The course example uses:

```python
lcd.create_char(0, smiley)
lcd.write_string(chr(0))
```

- `create_char(0, smiley)` stores the pattern in custom-character slot 0.
- `chr(0)` produces the character code for slot 0.
- `write_string()` sends that character to the LCD for display.

## 5. Important points

- A 5×8 custom character requires eight rows of five-bit patterns.
- The pattern is stored in CGRAM.
- The character must be written to the display using its custom-character slot.
- Custom characters are held in the LCD controller's RAM and are not a permanent font installation.

## Connection to the course example

The supplied file is named `lcdSmily.py`. It demonstrates defining a binary pixel pattern and displaying it as a custom character.

The example is course-provided and has not been physically tested on Raspberry Pi hardware.
