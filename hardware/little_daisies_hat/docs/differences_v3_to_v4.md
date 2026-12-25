# What changed from v3.1 to v4

The v3.1 column comes from the old schematic (`../../little_daisies_dev_board.kicad_sch` and its two sheets) and from the old documents in `../../../docs/`. Where the two disagree, this page uses the old schematic.
The v4 column comes from the new schematic and `requirements.md`. **Firmware for v3.1 does not run on v4 without a new pin map.**

## Connectors and mechanics

| Item | v3.1 | v4 |
| --- | --- | --- |
| USB-C (J1) | right edge | bottom edge, 25.2 mm from the left; RST and BOOT are between it and the ESP32-S3 |
| Bottom edge, from the left | CAN, RS-485, TTL, stepper | CAN, USB-C, TTL, RS-485, stepper |
| Left edge, from the Pi header down | 12 V input, motor A, motor B | motor B, motor A, **12 V input** |
| 12 V and 5 V outputs (J28, J32) | lower right corner | right edge; J28 has its own fuse F2 (2 A) |
| Motor B (J10) | pin 1 = minus, pin 2 = plus | pin 1 = plus, pin 2 = minus |
| External SPI (J11), pins 1 to 6 | V_SPI, GND, CS, SCK, MISO, MOSI | V_SPI, GND, SCK, MOSI, MISO, CS (as the old documents said) |
| External I2C (J14), pins 1 to 4 | V_I2C, GND, SDA, SCL | GND, V_I2C, SCL, SDA (as the old documents said) |
| RP2040 debug | none: the RP2040 could not be programmed | J17 (SWD), the Pi header, and USB on test pads TP9, TP10 |
| OLED | tail soldered to the board, I2C address 0x3C | plugged into a soldered 15-pin connector, 4-wire SPI |
| Test points | none | TP1 to TP15 |
| Size, holes, camera slot | 85 x 56 mm, 4 x 3.2 mm, slot 3 x 17 mm | the same; the slot is 0.5 mm lower |

## Raspberry Pi header

| Item | v3.1 | v4 |
| --- | --- | --- |
| Pi 5 V (pins 2, 4) | joined with the +5V of the board | not connected |
| Pi 3.3 V (pins 1, 17) | joined with the +3V3 of the board | only switches the I2C transistors |
| Reset of the ESP32-S3 | pin 7, low = reset | pin 15, **high** = reset, through a transistor |
| Reset of the RP2040 | pin 13, low = reset | pin 13, **high** = reset, through a transistor |
| SWD of the RP2040 | none | pin 18 SWDIO, pin 22 SWCLK |
| Signal lines | direct | with series resistors; I2C is cut off while the Pi or the board is off |

## Pin map

| Group | v3.1 | v4 |
| --- | --- | --- |
| DC motor A | ESP32-S3: PWMA IO4, AIN1 IO5, AIN2 IO6 | ESP32-S3: PWMA IO4, AIN1 IO5, AIN2 IO8 |
| DC motor B | ESP32-S3: PWMB IO17, BIN1 IO15, BIN2 IO16 | ESP32-S3: PWMB IO16, BIN1 IO7, BIN2 IO15 |
| Motor standby | ESP32-S3: MOTOR_STBY IO7 | ESP32-S3: MOTOR_STBY IO6 |
| Stepper | ESP32-S3: STEP IO9, DIR IO10, STEP_EN IO11, STEP_UART IO12, STEP_DIAG IO13 | ESP32-S3: STEP IO9, DIR IO11, STEP_EN_N IO10, STEP_UART IO13, STEP_DIAG IO12 |
| Servos 1 to 4 | ESP32-S3: SERVO_1 IO14, SERVO_2 IO21, SERVO_3 IO47, SERVO_4 IO48 | ESP32-S3: SERVO_1 IO38, SERVO_2 IO37, SERVO_3 IO36, SERVO_4 IO35 |
| External SPI | ESP32-S3: EXT_SPI_SCK IO40, EXT_SPI_MOSI IO42, EXT_SPI_MISO IO41, EXT_SPI_CS IO39 | ESP32-S3: EXT_SCK IO47, EXT_MOSI IO21, EXT_MISO IO14, EXT_CS IO48 |
| 5 V TTL port | RP2040: TTL_TX GPIO10, TTL_RX GPIO11 | ESP32-S3: TTL_TX IO17, TTL_RX IO18 |
| MCU link | ESP_RP_TX ESP32-S3 IO18 and RP2040 GPIO21, ESP_RP_RX ESP32-S3 IO8 and RP2040 GPIO20 | ESP_LINK_TX ESP32-S3 IO41 and RP2040 GPIO21, ESP_LINK_RX ESP32-S3 IO40 and RP2040 GPIO20 |
| Pi UART | RP2040: RPI_RX GPIO0, RPI_TX GPIO1 | RP2040: PI_RX GPIO0, PI_TX GPIO1 |
| Pi SPI and interrupt | RP2040: RPI_MOSI GPIO19, RPI_MISO GPIO16, RPI_SCLK GPIO18, RPI_CE0 GPIO17, RPI_IRQ GPIO22 | RP2040: PI_MOSI GPIO16, PI_MISO GPIO19, PI_SCLK GPIO22, PI_CE0 GPIO17, PI_IRQ GPIO18 |
| CAN | RP2040: CAN_SCK GPIO2, CAN_MOSI GPIO3, CAN_MISO GPIO4, CAN_CS GPIO5, CAN_INT GPIO6 | RP2040: SPI1_SCK GPIO10, SPI1_MOSI GPIO15, SPI1_MISO GPIO24, CAN_CS GPIO28, CAN_INT GPIO29 |
| RS-485 | RP2040: RS485_TX GPIO8, RS485_RX GPIO9, RS485_DE GPIO7 | RP2040: RS485_TX GPIO2, RS485_RX GPIO5, RS485_DE GPIO3 |
| I2C | RP2040: SDA GPIO12, SCL GPIO13 | RP2040: SDA GPIO4, SCL GPIO25 |
| IMU | RP2040: IMU_INT GPIO14, BNO_NRST GPIO24 | RP2040: IMU_INT GPIO6, BNO_NRST GPIO7 |
| Alarms | RP2040: BMS_ALERT GPIO15, PWR_FAIL_N GPIO23 | MON_ALERT_N ESP32-S3 IO2 and RP2040 GPIO23, PWR_FAIL_N ESP32-S3 IO39 |
| OLED | on the I2C bus; OLED_RST went to no MCU | RP2040: OLED_CS GPIO14, OLED_DC GPIO13, OLED_RST GPIO11 |
| RGB LEDs | RP2040: LED_DATA_RAW GPIO25 | RP2040: LED_DATA GPIO8 |
| Analog | RP2040: ADC_1 GPIO26, ADC_2 GPIO27, DAC_1 GPIO28, DAC_2 GPIO29 | RP2040: ADC_1 GPIO26, ADC_2 GPIO27, DAC_1 GPIO12, DAC_2 GPIO9 |

## Protection and power

| Item | v3.1 | v4 |
| --- | --- | --- |
| 12 V input | no protection | fuse 7 A, reverse-polarity transistor, TVS diode |
| USB supply | fed the whole +5V, with the servos | feeds only the logic and the display (+5V_SYS) |
| Capacitors of the 5 V buck | 22 uF in, 22 uF out | 2 x 330 uF in, 330 uF out, low ESR |
| Catch diode of the buck | SS34, 3 A | B540C, 5 A |
| DC motor current | 1.2 A in the documents | 0.7 A continuous per motor |
| Stepper current | 2 A RMS in the documents | 1.2 A RMS |
| Low-battery warning | at 9.44 V, to the RP2040 | on below 9.2 V, off above 9.6 V, to the ESP32-S3 |
| Over-current alarm | to the RP2040 only | to both MCUs |
| RS-485 idle bias | 2 x 10k, too weak | 2 x 390 ohm |

## Errors of v3.1 that v4 corrects

- IMU: SDA and SCL were exchanged at the BNO055.
- Pi SPI: MOSI and MISO were on the wrong pins for the slave mode of the RP2040.
- Stepper driver: the charge pump capacitor was 100 nF; it must be 22 nF.
- The one-wire UART of the stepper driver had no resistors.

## Layers and manufacturing

Still 4 layers, 1.6 mm, JLCPCB, ENIG, holes not below 0.3 mm. Inner layer 1 is ground without cuts. Inner layer 2 is 3.3 V with areas for the other supplies (v3.1: one 3.3 V plane with some supply tracks). The number of parts grew from 157 to 232, without test points and holes.
