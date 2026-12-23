# Raspberry Pi Learning

A structured record of my learning in Raspberry Pi, Python, Linux, GPIO interfacing, sensors, communication protocols and embedded-system projects.

## Current status

### LCD Interfacing
Studying the interfacing of a 16×2 character LCD with Raspberry Pi, including GPIO pin mapping, control signals, 4-bit communication and custom characters.

The LCD programs in this repository are examples supplied as part of the Pantech Raspberry Pi course. They are included for learning and reference.

## Repository structure

```text
Raspberry-Pi-Learning/
├── README.md
└── LCD-Interfacing/
    ├── README.md
    ├── source_code/
    │   ├── README.md
    │   ├── lcdText.py
    │   ├── lcdBlinkText.py
    │   ├── lcdPi.py
    │   └── lcdSmily.py
    └── documentation/
        ├── LCD_Working_Principle.md
        ├── GPIO_Connections.md
        ├── Four_Bit_Communication.md
        └── Custom_Characters.md
```

## Progress and testing status

- **Studied:** Concepts reviewed and understood.
- **PC-tested:** Code executed on a computer in a suitable environment.
- **Simulated:** Behaviour tested using a simulator.
- **Hardware-tested:** Tested on physical Raspberry Pi hardware.

The LCD examples are currently **studied, not hardware-tested**. They use Raspberry Pi-specific GPIO libraries and require compatible hardware or an appropriate Raspberry Pi environment.

## Important note

This repository distinguishes course-provided examples from independently developed work. Physical hardware testing will only be claimed after the programs have actually been tested on a Raspberry Pi and LCD.
