# Pinout of little_daisies_hat (v4)

This file lists every connector, every GPIO, the buses, the switches, the LEDs and the test points.
The pin numbers and the net names come from the schematic netlist, not from the old v3.1 documents. The v3.1 pin map is **not** valid here.

- Reference numbers (J1, U3, SW4, ...) are the ones on the schematic and on the board.
- "Out" means the board drives the pin or supplies it. "In" means the board receives. In the GPIO tables the direction is seen from that MCU.
- All logic is 3.3 V unless the table says something else. The MCU pins do not accept 5 V.
- Firmware rules are in `firmware_notes.md`. What the parts do is explained in `how_it_works.md`.

![Top side with names](images/map_top.png)

**Names of the serial lines.** A net has one name, but it has two ends. Read the names like this:

| Net names | Seen from | So the RP2040 ... |
| --- | --- | --- |
| PI_TX, PI_RX | the Raspberry Pi | sends on PI_RX and receives on PI_TX |
| ESP_LINK_TX, ESP_LINK_RX | the ESP32-S3 | sends on ESP_LINK_RX and receives on ESP_LINK_TX |
| TTL_TX, TTL_RX | the ESP32-S3 | is not connected to them |
| RS485_TX, RS485_RX | the RP2040 | sends on RS485_TX and receives on RS485_RX |

## 1. Connectors

| Ref | Function | Type | Plug that fits |
| --- | --- | --- | --- |
| J16 | 12 V input | screw terminal, 2 poles, 2.54 mm | wire, 0.5 mm2 |
| J15, J10 | DC motor A, DC motor B | screw terminal, 2 poles, 2.54 mm | wire, 0.5 mm2 |
| J27 | stepper motor | JST-XH, 4 poles, 2.5 mm | XHP-4 |
| J28, J32 | 12 V output, 5 V output | JST-XH, 2 poles, 2.5 mm | XHP-2 |
| J23, J24, J25 | CAN, RS-485, 5 V TTL UART | JST-GH, 4 poles, 1.25 mm, from the side | GHR-04V-S |
| J2, J4, J5, J3 | servo 1, servo 2, servo 3, servo 4 | pin header 1x3, 2.54 mm | servo plug |
| J6, J7 | analog input 1, 2 | socket 1x3, 2.54 mm | pins or jumper wires |
| J8, J9 | analog output 1, 2 (filtered PWM) | socket 1x3, 2.54 mm | pins or jumper wires |
| J14 | external I2C | socket 1x4, 2.54 mm | pins or jumper wires |
| J11 | external SPI | pin header 1x6, 2.54 mm | socket or jumper wires |
| J17 | RP2040 debug (SWD) | pin header 1x3, 2.54 mm | debug probe |
| J1 | USB-C of the ESP32-S3 | USB-C socket | USB-C cable |
| J13 | Raspberry Pi | socket 2x20 on the bottom side | the Pi, with a stacking header |

Be careful with four things:

- The servo order is **J2, J4, J5, J3** for servo 1, 2, 3, 4. The numbers do not run in order.
- J14 (I2C) starts with GND. J11 (SPI) starts with the supply. The servo headers start with GND. The analog sockets start with 3.3 V. Check before you plug.
- The +5V pins of J23, J24 and J25 have no current limiter.
- Never connect or disconnect the stepper motor while the power is on. This can destroy U13.

### J16: 12 V input

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | VIN | 9.0 to 12.6 V | in | - | battery or supply plus, 5 A at most |
| 2 | GND | 0 V | ground | - | - |

The path is J16, fuse F1 (7 A), reverse-polarity transistor Q1, shunt R24, then +12V.

### J28: 12 V output

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | +12V_OUT | 9.0 to 12.6 V | out | - | same voltage as the input; 0.5 A, fuse F2 2 A |
| 2 | GND | 0 V | ground | - | - |

### J32: 5 V output

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | +5V | 5 V | out | - | 0.1 A planned, no fuse of its own; it shares the 3 A of +5V |
| 2 | GND | 0 V | ground | - | - |

### J15: DC motor A

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | DC_A_P | 0 to 12.6 V | out | motor driver U6 | motor A, plus when AIN1 = high, AIN2 = low |
| 2 | DC_A_N | 0 to 12.6 V | out | motor driver U6 | motor A, the other side |

### J10: DC motor B

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | DC_B_P | 0 to 12.6 V | out | motor driver U6 | motor B, plus when BIN1 = high, BIN2 = low |
| 2 | DC_B_N | 0 to 12.6 V | out | motor driver U6 | motor B, the other side |

0.7 A continuous per motor when both motors run. See `firmware_notes.md`.

### J27: stepper motor

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | STEP_OA1 | 0 to 12.6 V | out | stepper driver U13 | coil A, first end |
| 2 | STEP_OA2 | 0 to 12.6 V | out | stepper driver U13 | coil A, second end |
| 3 | STEP_OB1 | 0 to 12.6 V | out | stepper driver U13 | coil B, first end |
| 4 | STEP_OB2 | 0 to 12.6 V | out | stepper driver U13 | coil B, second end |

### J23: CAN

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | +5V | 5 V | out | - | 0.05 A planned, 1 A per contact at most, no limiter |
| 2 | CANH | CAN level | in/out | CAN transceiver U15 | - |
| 3 | CANL | CAN level | in/out | CAN transceiver U15 | - |
| 4 | GND | 0 V | ground | - | - |
| MP | GND | 0 V | ground | - | metal lugs |

### J24: RS-485

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | +5V | 5 V | out | - | 0.05 A planned, 1 A per contact at most, no limiter |
| 2 | RS485_A | RS-485 level | in/out | RS-485 transceiver U16 | A is positive when the line is idle |
| 3 | RS485_B | RS-485 level | in/out | RS-485 transceiver U16 | - |
| 4 | GND | 0 V | ground | - | - |
| MP | GND | 0 V | ground | - | metal lugs |

R47 (120 ohm) between A and B is always fitted. This board must sit at one end of the RS-485 line.

### J25: 5 V TTL UART

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | +5V | 5 V | out | - | 0.05 A planned, 1 A per contact at most, no limiter |
| 2 | TTL_TX_5V | 5 V logic | out | ESP32-S3 IO17 through U17 | this board sends; connect to RX of the other device |
| 3 | TTL_RX_5V | 5 V logic | in | ESP32-S3 IO18 through U17 | this board receives; connect to TX of the other device |
| 4 | GND | 0 V | ground | - | - |
| MP | GND | 0 V | ground | - | metal lugs |

### J2, J4, J5, J3: servos 1 to 4

J2, servo 1:

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | GND | 0 V | ground | - | - |
| 2 | +5V | 5 V | out | - | 2 A peak for all four servos together |
| 3 | SERVO_1_OUT | 3.3 V logic | out | ESP32-S3 IO38 through R63 (330) | servo pulse |

J4, servo 2:

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | GND | 0 V | ground | - | - |
| 2 | +5V | 5 V | out | - | 2 A peak for all four servos together |
| 3 | SERVO_2_OUT | 3.3 V logic | out | ESP32-S3 IO37 through R64 (330) | servo pulse |

J5, servo 3:

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | GND | 0 V | ground | - | - |
| 2 | +5V | 5 V | out | - | 2 A peak for all four servos together |
| 3 | SERVO_3_OUT | 3.3 V logic | out | ESP32-S3 IO36 through R65 (330) | servo pulse |

J3, servo 4:

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | GND | 0 V | ground | - | - |
| 2 | +5V | 5 V | out | - | 2 A peak for all four servos together |
| 3 | SERVO_4_OUT | 3.3 V logic | out | ESP32-S3 IO35 through R66 (330) | servo pulse |

### J6, J7: analog inputs

J6, input 1:

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | +3V3 | 3.3 V | out | - | small sensor supply, 0.02 A planned for the four sockets |
| 2 | GND | 0 V | ground | - | - |
| 3 | ADC_1_IN | 0 to 3.3 V | in | RP2040 GPIO26 through R81 (1k) | no protection against 5 V |

J7, input 2:

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | +3V3 | 3.3 V | out | - | small sensor supply, 0.02 A planned for the four sockets |
| 2 | GND | 0 V | ground | - | - |
| 3 | ADC_2_IN | 0 to 3.3 V | in | RP2040 GPIO27 through R82 (1k) | no protection against 5 V |

### J8, J9: analog outputs

J8, output 1:

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | +3V3 | 3.3 V | out | - | 0.02 A planned for the four sockets |
| 2 | GND | 0 V | ground | - | - |
| 3 | DAC_1_OUT | 0 to 3.3 V | out | RP2040 GPIO12 through R83 (1k) | filtered PWM, 1k output resistance |

J9, output 2:

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | +3V3 | 3.3 V | out | - | 0.02 A planned for the four sockets |
| 2 | GND | 0 V | ground | - | - |
| 3 | DAC_2_OUT | 0 to 3.3 V | out | RP2040 GPIO9 through R84 (1k) | filtered PWM, 1k output resistance |

### J14: external I2C

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | GND | 0 V | ground | - | - |
| 2 | V_I2C | 3.3 or 5 V (SW4) | out | - | 0.03 A planned, 0.3 A at most (SW4) |
| 3 | EXT_SCL | 3.3 or 5 V (SW4) | in/out | J13 pin 5 through U18 and Q7 and Q5, current monitor U10 through U18, RP2040 GPIO25 through U18, IMU U9 through U18 | open drain, 10k pull-up on the board |
| 4 | EXT_SDA | 3.3 or 5 V (SW4) | in/out | J13 pin 3 through U18 and Q6 and Q4, current monitor U10 through U18, RP2040 GPIO4 through U18, IMU U9 through U18 | open drain, 10k pull-up on the board |

The 3.3 V of this connector comes from the sensor supply (+3V3_SENS). Without 12 V, J14 is off in both switch positions.

### J11: external SPI

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | V_SPI | 3.3 or 5 V (SW5) | out | - | 0.03 A planned, 0.3 A at most (SW5) |
| 2 | GND | 0 V | ground | - | - |
| 3 | EXT_SCK_HV | 3.3 or 5 V (SW5) | out | ESP32-S3 IO47 through U19 | clock |
| 4 | EXT_MOSI_HV | 3.3 or 5 V (SW5) | out | ESP32-S3 IO21 through U19 | data to the device |
| 5 | EXT_MISO_HV | 3.3 or 5 V (SW5) | in | ESP32-S3 IO14 through U19 | data from the device |
| 6 | EXT_CS_HV | 3.3 or 5 V (SW5) | out | ESP32-S3 IO48 through U19 | chip select, active low |

### J17: RP2040 debug

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| 1 | SWCLK | 3.3 V | in | J13 pin 22 through R79 (330R), RP2040 SWCLK | clock from the debug probe |
| 2 | GND | 0 V | ground | - | - |
| 3 | SWDIO | 3.3 V | in/out | J13 pin 18 through R78 (330R), RP2040 SWDIO | data |

### J1: USB-C

| Pin | Net | Voltage | Direction | Goes to | Remark |
| --- | --- | --- | --- | --- | --- |
| A1, A12, B1, B12, SH | GND | 0 V | ground | - | - |
| A4, A9, B4, B9 | VBUS | 5 V | in | - | 0.5 A at most |
| A5 | USB_CC1 |  | in | - | 5.1k to GND: the board is a USB device |
| A6, B6 | USB_DP_CON | USB 2.0 | in/out | ESP32-S3 IO20 through U1 and R92 (22) | D+ |
| A7, B7 | USB_DN_CON | USB 2.0 | in/out | ESP32-S3 IO19 through U1 and R91 (22) | D- |
| A8, B8 | not connected |  | - | - | SBU, not used |
| B5 | USB_CC2 |  | in | - | 5.1k to GND: the board is a USB device |

## 2. ESP32-S3 (U3, ESP32-S3-WROOM-1-N16)

| GPIO | Module pin | Net | Direction | Goes to | Use | Level before firmware runs |
| --- | --- | --- | --- | --- | --- | --- |
| IO0 | 27 | ESP_BOOT | in | SW2 | boot strap and button SW2 | high (R6, 10k) |
| IO1 | 39 | not connected | - | - | free | - |
| IO2 | 38 | MON_ALERT_N | in | current monitor U10, RP2040 GPIO23 | low = over-current alarm, or no 12 V | high with 12 V (R29, 10k to +3V3_SENS), low without |
| IO3 | 15 | not connected | - | - | strap pin, leave it alone | - |
| IO4 | 4 | PWMA | out | motor driver U6 | PWM speed of motor A (LEDC or MCPWM), 100 kHz at most | low (200k pull-down in U6) |
| IO5 | 5 | AIN1 | out | motor driver U6 | direction of motor A | low (200k pull-down in U6) |
| IO6 | 6 | MOTOR_STBY | out | motor driver U6 | high = both DC motors may run, low = both off | low (R11, 10k): motors off |
| IO7 | 7 | BIN1 | out | motor driver U6 | direction of motor B | low (200k pull-down in U6) |
| IO8 | 12 | AIN2 | out | motor driver U6 | direction of motor A | low (200k pull-down in U6) |
| IO9 | 17 | STEP | out | stepper driver U13 | one step per rising edge | floating; harmless while the driver is off |
| IO10 | 18 | STEP_EN_N | out | stepper driver U13 | low = stepper driver on | high (R33, 10k): driver off |
| IO11 | 19 | DIR | out | stepper driver U13 | direction of the stepper | low (pull-down in U13) |
| IO12 | 20 | STEP_DIAG | in | stepper driver U13 | high = driver error or stall | driven by U13 |
| IO13 | 21 | STEP_UART | in/out, open drain | stepper driver U13 through R62 (1k) | one-wire UART to the TMC2209, address 0 | high (R90, 22k) |
| IO14 | 22 | EXT_MISO | in | J11 pin 5 through U19 | SPI master data in | high (10k in U19) |
| IO15 | 8 | BIN2 | out | motor driver U6 | direction of motor B | low (200k pull-down in U6) |
| IO16 | 9 | PWMB | out | motor driver U6 | PWM speed of motor B (LEDC or MCPWM), 100 kHz at most | low (200k pull-down in U6) |
| IO17 | 10 | TTL_TX | out | J25 pin 2 through U17 | UART TX, 5 V port | high (10k in U17) |
| IO18 | 11 | TTL_RX | in | J25 pin 3 through U17 | UART RX, 5 V port | high (10k in U17) |
| IO19 | 13 | USB_DN_MCU | in/out | J1 pin A7 through R91 (22) and U1, J1 pin B7 through R91 (22) and U1 | native USB D- | USB |
| IO20 | 14 | USB_DP_MCU | in/out | J1 pin A6 through R92 (22) and U1, J1 pin B6 through R92 (22) and U1 | native USB D+ | USB |
| IO21 | 23 | EXT_MOSI | out | J11 pin 4 through U19 | SPI master data out | high (10k in U19) |
| IO35 | 28 | SERVO_4 | out | J3 pin 3 through R66 (330) | servo pulse (LEDC or MCPWM) | floating, no resistor on the board |
| IO36 | 29 | SERVO_3 | out | J5 pin 3 through R65 (330) | servo pulse (LEDC or MCPWM) | floating, no resistor on the board |
| IO37 | 30 | SERVO_2 | out | J4 pin 3 through R64 (330) | servo pulse (LEDC or MCPWM) | floating, no resistor on the board |
| IO38 | 31 | SERVO_1 | out | J2 pin 3 through R63 (330) | servo pulse (LEDC or MCPWM) | floating, no resistor on the board |
| IO39 | 32 | PWR_FAIL_N | in | sensor regulator U8 | low = battery low (below about 9.2 V), or no 12 V | high with 12 V (R32, 10k to +3V3_SENS), low without |
| IO40 | 33 | ESP_LINK_RX | in | RP2040 GPIO20 | UART RX from the RP2040 | driven by the RP2040; the chip drives it itself in download mode, see firmware_notes.md |
| IO41 | 34 | ESP_LINK_TX | out | RP2040 GPIO21 | UART TX to the RP2040 | not driven |
| IO42 | 35 | not connected | - | - | free | - |
| IO43 (TXD0) | 37 | ESP_TXD0 | out | TP7 | boot messages of the ROM | high (inside the chip) |
| IO44 (RXD0) | 36 | ESP_RXD0 | in | TP8 | UART download, recovery | high (inside the chip) |
| IO45 | 26 | not connected | - | - | strap pin, must never be pulled high | - |
| IO46 | 16 | not connected | - | - | strap pin, leave it alone | - |
| IO47 | 24 | EXT_SCK | out | J11 pin 3 through U19 | SPI master clock | high (10k in U19) |
| IO48 | 25 | EXT_CS | out | J11 pin 6 through U19 | chip select, active low | high (10k in U19): not selected |

EN (module pin 3) is the reset input. It has R4 (10k) to 3.3 V and C5 (1 uF) to GND. SW1 or the Pi (through Q2) pulls it low.
IO35, IO36 and IO37 are only free on modules without octal PSRAM. Do not replace the N16 module with an R8 or R16V type.

## 3. RP2040 (U11)

All 30 GPIO are used. At reset the RP2040 switches on a weak pull-down (50 to 80k) on every GPIO.

| GPIO | Chip pin | Net | Direction | Goes to | Function | Level before firmware runs |
| --- | --- | --- | --- | --- | --- | --- |
| GPIO0 | 2 | PI_RX | out | J13 pin 10 through R72 (1k) | UART0 TX | low |
| GPIO1 | 3 | PI_TX | in | J13 pin 8 through R71 (1k) | UART0 RX | low, or high when the Pi drives it |
| GPIO2 | 4 | RS485_TX | out | RS-485 transceiver U16 | PIO (UART TX) | low |
| GPIO3 | 5 | RS485_DE | out | RS-485 transceiver U16 | PIO side-set or plain output: high = send, low = receive | low (R96, 10k): driver off |
| GPIO4 | 6 | SDA | in/out, open drain | J13 pin 3 through Q6 and Q4, current monitor U10, J14 pin 4 through U18, IMU U9 | I2C0 SDA | high with 12 V (R20, 4.7k to +3V3_SENS) |
| GPIO5 | 7 | RS485_RX | in | RS-485 transceiver U16 | PIO (UART RX) | high (R95, 10k) or driven by U16 |
| GPIO6 | 8 | IMU_INT | in | IMU U9 | plain input, rising edge | driven by U9 |
| GPIO7 | 9 | BNO_NRST | open drain | sensor regulator U8, IMU U9 | low = IMU reset. Never drive it high | high with 12 V (R28, 10k to +3V3_SENS) |
| GPIO8 | 11 | LED_DATA | out | first RGB LED D3 through R48 (330) | PIO (WS2812 data) | low |
| GPIO9 | 12 | DAC_2 | out | J9 pin 3 through R84 (1k) | PWM4 B | low |
| GPIO10 | 13 | SPI1_SCK | out | OLED DISP1, CAN controller U14 | SPI1 SCK, master | low |
| GPIO11 | 14 | OLED_RST | out | OLED DISP1, OLED regulator U20 | low = display reset and its supply off, high = on | low (R57, 10k) |
| GPIO12 | 15 | DAC_1 | out | J8 pin 3 through R83 (1k) | PWM6 A | low |
| GPIO13 | 16 | OLED_DC | out | OLED DISP1 | high = data, low = command | low |
| GPIO14 | 17 | OLED_CS | out | OLED DISP1 | chip select, active low | low (selected!): set it high first |
| GPIO15 | 18 | SPI1_MOSI | out | OLED DISP1, CAN controller U14 | SPI1 TX, master | low |
| GPIO16 | 27 | PI_MOSI | in | J13 pin 19 through R74 (330R) | SPI0 RX, slave | low, or driven by the Pi |
| GPIO17 | 28 | PI_CE0 | in | J13 pin 24 through R76 (1k) | SPI0 CSn, slave | driven by the Pi |
| GPIO18 | 29 | PI_IRQ | out | J13 pin 11 through R77 (1k) | plain output, interrupt to the Pi | low |
| GPIO19 | 30 | PI_MISO | out | J13 pin 21 through R75 (330R) | SPI0 TX, slave | low |
| GPIO20 | 31 | ESP_LINK_RX | out | ESP32-S3 IO40 | UART1 TX: the RP2040 sends here | low |
| GPIO21 | 32 | ESP_LINK_TX | in | ESP32-S3 IO41 | UART1 RX: the RP2040 receives here | low, or driven by the ESP32-S3 |
| GPIO22 | 34 | PI_SCLK | in | J13 pin 23 through R73 (330R) | SPI0 SCK, slave | low, or driven by the Pi |
| GPIO23 | 35 | MON_ALERT_N | in | current monitor U10, ESP32-S3 IO2 | low = over-current alarm, or no 12 V | high with 12 V (R29, 10k to +3V3_SENS), low without |
| GPIO24 | 36 | SPI1_MISO | in | CAN controller U14 | SPI1 RX, master | low, or driven by U14 |
| GPIO25 | 37 | SCL | in/out, open drain | J13 pin 5 through Q7 and Q5, current monitor U10, J14 pin 3 through U18, IMU U9 | I2C0 SCL | high with 12 V (R21, 4.7k to +3V3_SENS) |
| GPIO26 | 38 | ADC_1 | analog in | J6 pin 3 through R81 (1k) | ADC0 | follows the input |
| GPIO27 | 39 | ADC_2 | analog in | J7 pin 3 through R82 (1k) | ADC1 | follows the input |
| GPIO28 | 40 | CAN_CS | out | CAN controller U14 | chip select, active low | low (selected!): set it high first |
| GPIO29 | 41 | CAN_INT | in | CAN controller U14 | low = the CAN controller asks for service | high (U14 drives it) |

GPIO26 to GPIO29 are not fault tolerant. Never put a voltage on them while the board is off.

Other pins of the RP2040:

| Pin name | Chip pin | Net | Goes to |
| --- | --- | --- | --- |
| TESTEN | 19 | GND | factory test, at GND |
| XIN | 20 | RP_XIN | 12 MHz crystal Y2 |
| XOUT | 21 | RP_XOUT | 12 MHz crystal Y2 through R42 (1k) |
| SWCLK | 24 | SWCLK | J17 and the Pi |
| SWDIO | 25 | SWDIO | J17 and the Pi |
| RUN | 26 | RP_RUN | reset: pull-up R43 (10k), pulled low by Q3 |
| USB_DM | 46 | RP_USB_DM | test pad TP10 through R70 (27) |
| USB_DP | 47 | RP_USB_DP | test pad TP9 through R69 (27) |
| QSPI_SD3 | 51 | QSPI_SD3 | flash U12 pin 7 |
| QSPI_SCLK | 52 | QSPI_SCLK | flash U12 pin 6 |
| QSPI_SD0 | 53 | QSPI_SD0 | flash U12 pin 5 |
| QSPI_SD2 | 54 | QSPI_SD2 | flash U12 pin 3 |
| QSPI_SD1 | 55 | QSPI_SD1 | flash U12 pin 2 |
| QSPI_SS | 56 | QSPI_SS | flash U12 pin 1, and BOOTSEL button SW3 through R41 (1k) |

## 4. Raspberry Pi header (J13)

J13 is on the bottom side of the board. The pin numbers are the normal Raspberry Pi numbers.

| Pin | Pi signal | Net | Driven by | Level | Goes to | Use |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3.3 V | PI_3V3 | Pi | 3.3 V | - | sense only: switches the I2C transistors Q4 and Q5 |
| 2 | 5 V | not connected | - | - | - | the board neither takes nor gives 5 V here |
| 3 | GPIO2 (SDA1) | PI_SDA | both, open drain | 3.3 V | I2C bus SDA through Q4 and Q6 | I2C1 data |
| 4 | 5 V | not connected | - | - | - | the board neither takes nor gives 5 V here |
| 5 | GPIO3 (SCL1) | PI_SCL | both, open drain | 3.3 V | I2C bus SCL through Q5 and Q7 | I2C1 clock |
| 6 | GND | GND | - | 0 V | - | ground |
| 7 | GPIO4 | not connected | - | - | - | free |
| 8 | GPIO14 (TXD0) | PI_TXD_H | Pi | 3.3 V | RP2040 GPIO1 through R71 (1k) | UART0, Pi to RP2040 |
| 9 | GND | GND | - | 0 V | - | ground |
| 10 | GPIO15 (RXD0) | PI_RXD_H | board | 3.3 V | RP2040 GPIO0 through R72 (1k) | UART0, RP2040 to Pi |
| 11 | GPIO17 | PI_IRQ_H | board | 3.3 V | RP2040 GPIO18 through R77 (1k) | interrupt from the RP2040 |
| 12 | GPIO18 | not connected | - | - | - | free |
| 13 | GPIO27 | RP_RST_REQ | Pi | 3.3 V | RP2040 RUN (Q3) through R67 (1k) | high = RP2040 held in reset |
| 14 | GND | GND | - | 0 V | - | ground |
| 15 | GPIO22 | ESP_RST_REQ | Pi | 3.3 V | ESP32-S3 EN (Q2) through R7 (1k) | high = ESP32-S3 held in reset |
| 16 | GPIO23 | not connected | - | - | - | free |
| 17 | 3.3 V | PI_3V3 | Pi | 3.3 V | - | sense only: switches the I2C transistors Q4 and Q5 |
| 18 | GPIO24 | PI_SWDIO_H | both | 3.3 V | J17 pin 3 through R78 (330R), RP2040 SWDIO through R78 (330R) | SWD data, programs the RP2040 |
| 19 | GPIO10 (MOSI) | PI_MOSI_H | Pi | 3.3 V | RP2040 GPIO16 through R74 (330R) | SPI0, the Pi is master |
| 20 | GND | GND | - | 0 V | - | ground |
| 21 | GPIO9 (MISO) | PI_MISO_H | board | 3.3 V | RP2040 GPIO19 through R75 (330R) | SPI0, the Pi is master |
| 22 | GPIO25 | PI_SWCLK_H | Pi | 3.3 V | J17 pin 1 through R79 (330R), RP2040 SWCLK through R79 (330R) | SWD clock, programs the RP2040 |
| 23 | GPIO11 (SCLK) | PI_SCLK_H | Pi | 3.3 V | RP2040 GPIO22 through R73 (330R) | SPI0, the Pi is master |
| 24 | GPIO8 (CE0) | PI_CE0_H | Pi | 3.3 V | RP2040 GPIO17 through R76 (1k) | SPI0 chip select 0 |
| 25 | GND | GND | - | 0 V | - | ground |
| 26 | GPIO7 (CE1) | not connected | - | - | - | free |
| 27 | GPIO0 (ID_SD) | not connected | - | - | - | free |
| 28 | GPIO1 (ID_SC) | not connected | - | - | - | free |
| 29 | GPIO5 | not connected | - | - | - | free |
| 30 | GND | GND | - | 0 V | - | ground |
| 31 | GPIO6 | not connected | - | - | - | free |
| 32 | GPIO12 | not connected | - | - | - | free |
| 33 | GPIO13 | not connected | - | - | - | free |
| 34 | GND | GND | - | 0 V | - | ground |
| 35 | GPIO19 | not connected | - | - | - | free |
| 36 | GPIO16 | not connected | - | - | - | free |
| 37 | GPIO26 | not connected | - | - | - | free |
| 38 | GPIO20 | not connected | - | - | - | free |
| 39 | GND | GND | - | 0 V | - | ground |
| 40 | GPIO21 | not connected | - | - | - | free |

- The board does **not** feed the Pi and the Pi does not feed the board. The Pi needs its own supply.
- Pins 27 and 28 are open. There is no HAT EEPROM, so the Pi does not detect the board by itself.

## 5. I2C bus and addresses

There is one I2C bus on the board: nets SDA and SCL, 3.3 V, pull-ups R20 and R21 (4.7k) to +3V3_SENS.

| Address (7 bit) | Device | Ref | Set by |
| --- | --- | --- | --- |
| 0x28 | BNO055 orientation sensor | U9 | COM3 (pin 17) at GND |
| 0x40 | INA3221 current and voltage monitor | U10 | A0 (pin 5) at GND |

| Who is on the bus | Pins | Remark |
| --- | --- | --- |
| RP2040 | GPIO4 = SDA, GPIO25 = SCL | I2C0, master |
| Raspberry Pi | pin 3 = SDA, pin 5 = SCL | I2C1, a second possible master; cut off while the Pi or the board is off |
| J14 | pin 4 = SDA, pin 3 = SCL | external devices, through U18 |

- The ESP32-S3 is **not** on the I2C bus.
- The OLED is **not** on the I2C bus. It uses SPI. (In v3.1 it was at 0x3C.)
- External devices on J14 must not use 0x28 or 0x40.
- Bus speed: 400 kHz at most (BNO055).

## 6. UART and SPI buses

| UART | Sends / receives on this board | Other side | Level |
| --- | --- | --- | --- |
| Pi link | RP2040 UART0: TX GPIO0, RX GPIO1 | Pi UART0: RXD0 pin 10, TXD0 pin 8 | 3.3 V |
| MCU link | ESP32-S3: TX IO41, RX IO40 | RP2040 UART1: RX GPIO21, TX GPIO20 | 3.3 V |
| 5 V TTL port | ESP32-S3: TX IO17, RX IO18 | J25: pin 2 out, pin 3 in | 5 V at J25 |
| RS-485 port | RP2040 PIO: TX GPIO2, RX GPIO5, direction GPIO3 | J24 | RS-485, half duplex |
| Stepper setup | ESP32-S3 IO13, one wire for both directions | TMC2209 (U13), address 0 | 3.3 V |
| Boot messages | ESP32-S3 UART0: TX IO43, RX IO44 | TP7, TP8 | 3.3 V |

| SPI bus | Master | Slave | Pins | Speed limit |
| --- | --- | --- | --- | --- |
| Pi link | Raspberry Pi SPI0, CE0 | RP2040 SPI0 | MOSI GPIO16, MISO GPIO19, SCK GPIO22, CS GPIO17 | 11 Mbit/s, SPI mode 1 or 3 |
| SPI1, CAN | RP2040 SPI1 | MCP2515 (U14) | SCK GPIO10, MOSI GPIO15, MISO GPIO24, CS GPIO28 | 10 MHz, mode 0 or 3 |
| SPI1, OLED | RP2040 SPI1 | OLED (DISP1) | SCK GPIO10, MOSI GPIO15, CS GPIO14, D/C GPIO13 | 1.6 MHz |
| External SPI | ESP32-S3 | device on J11 | SCK IO47, MOSI IO21, MISO IO14, CS IO48 | 24 Mbit/s in U19 at best; keep wires short |

## 7. Boot straps and buttons

| Button | Ref | Pulls low | What it does |
| --- | --- | --- | --- |
| RST | SW1 | ESP_EN | resets the ESP32-S3 |
| BOOT | SW2 | ESP_BOOT | hold it while you press and release RST: the ESP32-S3 starts in download mode |
| BOOTSEL | SW3 | QSPI_SS | hold it during a reset of the RP2040: USB boot loader. The RP2040 USB is only on the test pads TP9 and TP10 |

There is no reset button for the RP2040. Reset it from the Pi (pin 13 high) or by power.

| Chip | Strap pin | Level on this board | Meaning |
| --- | --- | --- | --- |
| ESP32-S3 | IO0 (ESP_BOOT) | high, R6 10k | run from flash |
| ESP32-S3 | IO3 | open | JTAG source; ignored with factory fuses |
| ESP32-S3 | IO45 | open, weak pull-down inside | 3.3 V flash. Must never be high at reset |
| ESP32-S3 | IO46 | open, weak pull-down inside | needed low for download mode |
| RP2040 | QSPI_SS | high, R40 10k | run from flash |
| BNO055 | BOOT_LOAD_PIN (pin 4) | high, R27 10k | normal start |
| BNO055 | PS1, PS0 (pins 5, 6) | GND | I2C mode |
| BNO055 | COM3 (pin 17) | GND | address 0x28 |
| INA3221 | A0 (pin 5) | GND | address 0x40 |
| TMC2209 | MS1, MS2 (pins 9, 10) | GND | UART address 0; 8 microsteps |
| TMC2209 | SPREAD (pin 7) | GND | StealthChop |
| TMC2209 | CLK (pin 13) | GND | internal clock |
| TMC2209 | STDBY (pin 20) | GND | not in standby |
| SN65HVD230 | Rs (pin 8) | GND | high-speed mode |

## 8. Switches

Set SW4 and SW5 only with the power off, on the board **and** on the external module.

| Switch | Function | Position 1 | Position 2 |
| --- | --- | --- | --- |
| SW4 | voltage of J14 (I2C), net V_I2C | pads 1-2 joined: 3.3 V (+3V3_SENS) | pads 2-3 joined: 5 V (+5V) |
| SW5 | voltage of J11 (SPI), net V_SPI | pads 1-2 joined: 3.3 V (+3V3) | pads 2-3 joined: 5 V (+5V) |

The lever stands on the side of pad 1 in position 1 and on the side of pad 3 in position 2 (switch datasheet drawing, page 1).
The datasheet does not say in which position the part is delivered. Check with a meter on pin 2 of J14 and pin 1 of J11 before you connect a module. Use 3.3 V if you are not sure.

SW6 sets the CAN termination. Each half adds one 120 ohm resistor between CANH and CANL.

| SW6 switch 1 (pads 1-4, R45) | SW6 switch 2 (pads 2-3, R51) | Termination | When |
| --- | --- | --- | --- |
| off | off | none | the board is in the middle of the bus |
| on | off | 120 ohm | the board is at an end of the bus |
| off | on | 120 ohm | the same |
| on | on | 60 ohm | only this board has termination, for a test on the bench |

**SW6 is delivered with both switches on (60 ohm).** Set it before you connect a CAN bus that already has termination.

## 9. LEDs

| LED | Colour | Supply | Resistor | Remark |
| --- | --- | --- | --- | --- |
| D7 | green | +3V3 | R49, 1k | on while the rail is there; no firmware control |
| D8 | red | +5V | R50, 1k | on while the rail is there; no firmware control |
| D9 | blue | +12V | R52, 10k | on while the rail is there; no firmware control |
| D3 | RGB, WS2812B-2020 | LED_VDD | - | LED 1 of the chain; data in: LED_D0 |
| D4 | RGB, WS2812B-2020 | LED_VDD | - | LED 2 of the chain; data in: LED_D1 |
| D5 | RGB, WS2812B-2020 | LED_VDD | - | LED 3 of the chain; data in: LED_D2 |
| D6 | RGB, WS2812B-2020 | LED_VDD | - | LED 4 of the chain; data in: LED_D3 |

LED_VDD is +5V behind the diode D13 (about 4.7 V). The RGB chain starts at RP2040 GPIO8 through R48 (330 ohm).

## 10. Test points

| Test point | Net | Side | What it is | Pad |
| --- | --- | --- | --- | --- |
| TP1 | +12V | top | 12 V after the shunt | 1.5 mm |
| TP2 | +5V | top | 5 V after the shunt | 1.5 mm |
| TP3 | +3V3 | top | 3.3 V logic supply | 1.5 mm |
| TP4 | +3V3_SENS | top | 3.3 V sensor supply | 1.5 mm |
| TP5 | +5V_AUX | top | 5 V auxiliary output of U8, no load on the board | 1.5 mm |
| TP6 | GND | top | ground | 1.5 mm |
| TP7 | ESP_TXD0 | bottom | ESP32-S3 boot messages (IO43) | 1.0 mm |
| TP8 | ESP_RXD0 | bottom | ESP32-S3 UART0 receive (IO44) | 1.0 mm |
| TP9 | RP_USB_DP_TP | bottom | RP2040 USB D+, behind R69 | 1.5 mm |
| TP10 | RP_USB_DM_TP | bottom | RP2040 USB D-, behind R70 | 1.5 mm |
| TP11 | +5V_SYS | top | 5 V logic supply, from +5V through Q8 or from USB through D10 | 1.0 mm |
| TP12 | VBUS | top | 5 V from the USB-C connector J1 | 1.0 mm |
| TP13 | LED_VDD | top | supply of the RGB LEDs, behind the diode D13 (about 4.7 V) | 1.0 mm |
| TP14 | OLED_VBAT | bottom | 3.78 V panel supply from U20, only while OLED_RST is high | 1.0 mm |
| TP15 | RP_1V1 | bottom | 1.1 V core supply of the RP2040, from its own regulator | 1.0 mm |

## 11. Not decided or not labelled yet

- TP3 and TP4 have their names only in the list above the test points, not beside the pads (no room). TP3 is the right pad of the second row, TP4 the left one.
- No document says which side is the master of the I2C bus when the Pi is on. See `firmware_notes.md`.
- No document sets the baud rates, the message format of the links, or the active level of PI_IRQ.

## 12. How this file was checked

The tables were made from the netlist of the schematic (`kicad-cli sch export netlist`) on 2026-12-25 and compared with it again by a second script.
After a schematic change, check them again. The schematic is always right.
