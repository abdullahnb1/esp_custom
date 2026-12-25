# Block plan for little_daisies_hat

Written by `pcbrules new` on 2026-12-25. The schematic hierarchy, decided and approved before anything is drawn
(stage `architecture`, kb/workflow/stages/02-architecture.yaml). One row per sheet:

- **Block**: the sheet name, lower case with underscores. One leaf sheet per function; like things together.
- **Parent**: `root`, or the block this sheet sits inside (sheets may nest).
- **Sheet file**: its `.kicad_sch`, unique.
- **Function**: what it does and its main parts, in a few words.
- **Interface**: the nets that cross its edge. Rails and ground are power symbols; every other one is a sheet pin of that name.
- **Requirements**: the requirement ids it serves. Every `F-` requirement must be served by a block.
- **Order**: the order of design, 1 first. Critical blocks first.
- **Critical**: `yes` for blocks whose design decides the board (power path, switchers, sensitive analog, fast pairs).
- **Reuse**: `new`, or `library:<id>` for a block of kb/circuits/ (the library is not built yet: use `new`).

## Blocks

| Block | Parent | Sheet file | Function | Interface | Requirements | Order | Critical | Reuse |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| power | root | power.kicad_sch | container: input, regulators, monitor, outputs | PWR_FAIL_N, MON_ALERT_N, SDA, SCL, BNO_NRST | E-01 | 1 | yes | new |
| power_in | power | power_in.kicad_sch | 12 V terminal J16, fuse, reverse-polarity P-MOSFET, TVS | +12V_IN, GND | E-01, E-02 | 1 | yes | new |
| buck_5v | power | buck_5v.kicad_sch | LM2596S-5.0 12 V to 5 V, 33 uH, B540C, low-ESR electrolytics | +12V, +5V_BUCK, GND | E-03, E-07 | 2 | yes | new |
| ldo_3v3 | power | ldo_3v3.kicad_sch | AMS1117-3.3 from +5V_SYS, which a P-MOSFET feeds from +5V and a diode from VBUS | +5V, VBUS, +5V_SYS, +3V3_REG, GND | E-04 | 3 | yes | new |
| monitor | power | monitor.kicad_sch | INA3221 with three 10 mohm shunts in the 12 V, 5 V and 3.3 V paths, ferrite bead to +3V3 | +12V_IN, +12V, +5V_BUCK, +5V, +3V3_REG, +3V3, +3V3_SENS, SDA, SCL, MON_ALERT_N, GND | F-14 | 4 | yes | new |
| sensor_ldo | power | sensor_ldo.kicad_sch | MAX6793 dual LDO: +3V3_SENS, +5V_AUX, low-battery comparator, reset for the IMU. With the hysteresis resistor R94 the warning comes at about 9.2 V and clears at about 9.6 V, around the nominal 9.4 V of F-14 | +12V, +3V3_SENS, +5V_AUX, PWR_FAIL_N, BNO_NRST, GND | F-14 | 11 | no | new |
| power_out | power | power_out.kicad_sch | JST-XH 12 V and 5 V outputs, rail LEDs, rail test points | +12V, +5V, +3V3, +3V3_SENS, +5V_AUX, GND | F-13, F-16, T-04 | 12 | no | new |
| motion | root | motion.kicad_sch | container: ESP32-S3, USB, motor and servo outputs | ESP_LINK_TX, ESP_LINK_RX, ESP_RST_REQ, PWR_FAIL_N, MON_ALERT_N, TTL_TX, TTL_RX, EXT_SCK, EXT_MOSI, EXT_MISO, EXT_CS | F-01 | 5 | yes | new |
| usb | motion | usb.kicad_sch | USB-C receptacle, CC resistors, USBLC6 ESD, series resistors | VBUS, USB_DP_MCU, USB_DN_MCU, GND | F-01, E-09 | 5 | yes | new |
| esp32 | motion | esp32.kicad_sch | ESP32-S3-WROOM-1-N16, RST and BOOT buttons, reset request transistor | +3V3, USB_DP_MCU, USB_DN_MCU, PWMA, AIN1, AIN2, BIN1, BIN2, PWMB, MOTOR_STBY, STEP, DIR, STEP_EN_N, STEP_UART, STEP_DIAG, SERVO_1, SERVO_2, SERVO_3, SERVO_4, ESP_LINK_TX, ESP_LINK_RX, ESP_RST_REQ, PWR_FAIL_N, MON_ALERT_N, TTL_TX, TTL_RX, EXT_SCK, EXT_MOSI, EXT_MISO, EXT_CS, GND | F-01, M-08 | 6 | yes | new |
| dc_motors | motion | dc_motors.kicad_sch | TB6612FNG, two screw terminals, 12 V bulk capacitor | +12V, +3V3, PWMA, AIN1, AIN2, BIN1, BIN2, PWMB, MOTOR_STBY, GND | F-09, E-08 | 7 | yes | new |
| stepper | motion | stepper.kicad_sch | TMC2209-LA-T, sense resistors, JST-XH 4P | +12V, +3V3, STEP, DIR, STEP_EN_N, STEP_UART, STEP_DIAG, GND | F-10, E-08 | 8 | yes | new |
| servos | motion | servos.kicad_sch | four 3-pin servo headers, series resistors, 5 V bulk capacitor | +5V, SERVO_1, SERVO_2, SERVO_3, SERVO_4, GND | F-11 | 13 | no | new |
| comms | root | comms.kicad_sch | container: RP2040 and the communication ports | ESP_LINK_TX, ESP_LINK_RX, TTL_TX, TTL_RX, EXT_SCK, EXT_MOSI, EXT_MISO, EXT_CS, SDA, SCL, MON_ALERT_N, BNO_NRST, IMU_INT, PI_TX, PI_RX, PI_MOSI, PI_MISO, PI_SCLK, PI_CE0, PI_IRQ, RP_RST_REQ, SWCLK, SWDIO, SPI1_SCK, SPI1_MOSI, OLED_CS, OLED_DC, OLED_RST, LED_DATA, ADC_1, ADC_2, DAC_1, DAC_2 | F-02 | 9 | yes | new |
| rp2040 | comms | rp2040.kicad_sch | RP2040, W25Q16JV, 12 MHz crystal, BOOTSEL, SWD header, reset request transistor | +3V3, ESP_LINK_TX, ESP_LINK_RX, SDA, SCL, MON_ALERT_N, BNO_NRST, IMU_INT, PI_TX, PI_RX, PI_MOSI, PI_MISO, PI_SCLK, PI_CE0, PI_IRQ, RP_RST_REQ, SWCLK, SWDIO, SPI1_SCK, SPI1_MOSI, SPI1_MISO, CAN_CS, CAN_INT, OLED_CS, OLED_DC, OLED_RST, RS485_TX, RS485_RX, RS485_DE, LED_DATA, ADC_1, ADC_2, DAC_1, DAC_2, GND | F-02, F-03, E-11 | 9 | yes | new |
| can | comms | can.kicad_sch | MCP2515, SN65HVD230, 16 MHz crystal, termination DIP switch, JST-GH 4P | +3V3, +5V, SPI1_SCK, SPI1_MOSI, SPI1_MISO, CAN_CS, CAN_INT, GND | F-05, E-10 | 14 | no | new |
| rs485 | comms | rs485.kicad_sch | SP3485EN, termination and idle bias, JST-GH 4P | +3V3, +5V, RS485_TX, RS485_RX, RS485_DE, GND | F-06, E-10 | 15 | no | new |
| ttl_uart | comms | ttl_uart.kicad_sch | TXS0102 3.3 V to 5 V, JST-GH 4P | +3V3, +5V, TTL_TX, TTL_RX, GND | F-07 | 16 | no | new |
| ext_i2c | comms | ext_i2c.kicad_sch | TXS0102, 3.3 V / 5 V slide switch, 4-pin socket | +3V3_SENS, +5V, SDA, SCL, GND | F-08 | 17 | no | new |
| ext_spi | comms | ext_spi.kicad_sch | TXS0104E, 3.3 V / 5 V slide switch, 6-pin header | +3V3, +5V, EXT_SCK, EXT_MOSI, EXT_MISO, EXT_CS, GND | F-08 | 18 | no | new |
| pi_header | root | pi_header.kicad_sch | 2x20 socket on the bottom, series resistors, I2C isolation transistors, mounting holes | PI_TX, PI_RX, PI_MOSI, PI_MISO, PI_SCLK, PI_CE0, PI_IRQ, ESP_RST_REQ, RP_RST_REQ, SWCLK, SWDIO, SDA, SCL, +3V3_SENS, GND | F-03, F-04, F-17, E-05, E-06, M-02, M-03 | 10 | yes | new |
| ui | root | ui.kicad_sch | container: display and status LEDs | SPI1_SCK, SPI1_MOSI, OLED_CS, OLED_DC, OLED_RST, LED_DATA | F-12 | 19 | no | new |
| oled | ui | oled.kicad_sch | ER-OLED0.91-3W on a 15-pin FPC connector, charge-pump capacitors, 3.8 V regulator for VBAT | +3V3, +5V_SYS, SPI1_SCK, SPI1_MOSI, OLED_CS, OLED_DC, OLED_RST, GND | F-12 | 19 | no | new |
| status_leds | ui | status_leds.kicad_sch | four WS2812B-2020 with a Schottky diode in the supply for margin to their 5.3 V maximum | +5V, LED_DATA, GND | F-13 | 20 | no | new |
| sensors | root | sensors.kicad_sch | container: IMU and analog headers | SDA, SCL, IMU_INT, BNO_NRST, ADC_1, ADC_2, DAC_1, DAC_2 | F-14 | 21 | no | new |
| imu | sensors | imu.kicad_sch | BNO055 on the clean sensor rail, I2C pull-ups | +3V3_SENS, SDA, SCL, IMU_INT, BNO_NRST, GND | F-14 | 21 | no | new |
| analog | sensors | analog.kicad_sch | two ADC inputs and two PWM-DAC outputs with RC filters | +3V3, ADC_1, ADC_2, DAC_1, DAC_2, GND | F-15 | 22 | no | new |

## How the blocks connect

- power_in -> +12V_IN -> monitor (shunt) -> +12V -> buck_5v, sensor_ldo, dc_motors, stepper, power_out
- buck_5v -> +5V_BUCK -> monitor (shunt) -> +5V -> ldo_3v3, servos, status_leds, the communication connectors
- ldo_3v3 -> +5V_SYS -> oled (from +5V, or from VBUS while USB is plugged in)
- usb -> VBUS -> ldo_3v3 (diode) -> +5V_SYS: bench and programming supply for the logic and the display without 12 V
- ldo_3v3 -> +3V3_REG -> monitor (shunt, ferrite) -> +3V3 -> both MCUs and the logic
- sensor_ldo -> +3V3_SENS -> imu, monitor, the I2C pull-ups. Without 12 V the sensors and the I2C bus are off together
- esp32 <-> rp2040 over ESP_LINK_TX / ESP_LINK_RX (UART)
- rp2040 SPI1 is shared by can and oled (one chip select each); rp2040 SPI0 is the Pi's slave port
- esp32 drives dc_motors, stepper, servos, ttl_uart and ext_spi, and sees PWR_FAIL_N and MON_ALERT_N so it can stop the motors
- pi_header <-> rp2040 (UART0, SPI0, IRQ, SWD, reset), pi_header -> esp32 (reset), pi_header <-> I2C through two transistors
