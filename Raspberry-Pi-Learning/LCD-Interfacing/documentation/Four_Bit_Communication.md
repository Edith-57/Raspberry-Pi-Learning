# 4-Bit Communication with a Character LCD

## 1. Why use 4-bit mode?

A character LCD can commonly communicate using either an 8-bit data bus (D0–D7) or a 4-bit data bus (D4–D7).

In 4-bit mode, only four data lines are needed. This reduces the number of GPIO connections required.

## 2. What is a nibble?

A nibble is a group of four bits. One byte contains eight bits, so it can be divided into two nibbles:

- High nibble: the upper four bits.
- Low nibble: the lower four bits.

For example, the binary byte `0100 0001` is divided into `0100` and `0001`.

## 3. How a byte is transferred

In 4-bit mode, the host sends each 8-bit instruction or data byte in two transfers:

1. Set RS to select command or character-data mode.
2. Place the high nibble on D4–D7.
3. Pulse E so the LCD latches that nibble.
4. Place the low nibble on D4–D7.
5. Pulse E again.

The LCD combines the two nibbles to reconstruct the original byte.

## 4. Example

Consider the byte:

```text
0100 0001
```

It is sent as:

| Transfer | D7 D6 D5 D4 |
|---|---|
| First (high nibble) | 0 1 0 0 |
| Second (low nibble) | 0 0 0 1 |

The actual meaning of the byte depends on RS: it may represent an instruction or character data.

## 5. Connection to `lcdPi.py`

The supplied `lcdPi.py` program contains a low-level byte-transfer routine. It sends the high nibble first, then the low nibble, and toggles the Enable signal after each transfer.

This is the key mechanism behind 4-bit LCD communication.

## 6. Why are two Enable pulses used?

Each Enable pulse tells the LCD to latch one four-bit portion. Since one byte contains two nibbles, two transfers and two Enable pulses are required for each byte.

**Note:** The timing and initialisation sequence must follow the LCD controller's datasheet. This document explains the general data-transfer principle.
