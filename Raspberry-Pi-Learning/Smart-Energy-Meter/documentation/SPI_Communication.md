# SPI Communication

Serial Peripheral Interface (SPI) is a synchronous serial protocol. In this project the Raspberry Pi is the controller/master and the MCP3008 is the peripheral.

| Signal | Meaning | Function |
|---|---|---|
| MOSI | Master Out, Slave In | Controller sends data to ADC |
| MISO | Master In, Slave Out | ADC returns data |
| SCLK | Serial Clock | Controller supplies clock |
| CS | Chip Select | Selects the ADC |

## Read sequence
1. Raspberry Pi selects MCP3008 using CS.
2. It sends a start bit and channel-selection command over MOSI.
3. Clock pulses synchronise the transfer.
4. MCP3008 returns conversion data over MISO.
5. Raspberry Pi assembles received bits into an ADC code.
6. CS is deasserted to end the transaction.

The `readadc()` function manually toggles GPIO pins for CS, SCLK and MOSI, then samples MISO. This is called bit-banged SPI.

The code uses BCM GPIO numbers: SCLK 11, MISO 9, MOSI 10 and CS 8. Confirm wiring against the Raspberry Pi and MCP3008 documentation before hardware use.
