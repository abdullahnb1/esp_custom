> **This page describes the old board v3.1. Do not build it and do not order its files.** The current board is [little daisies HAT v4](../hardware/little_daisies_hat/README.md). The pin map and the connectors are different.

# Little Daisies Dual-MCU Robotics HAT v3 — Schematic & Wiring Guide

Complete pin mapping, switch truth tables, and subsystem wiring reference for **v3 (`85.0 × 56.0 mm`, `ESP32-S3-WROOM-1-N16` + `RP2040`)**.

---

## 1. Dual-MCU Architecture & Inter-MCU Link

| Link / Bus | Signal | ESP32-S3 (`U3`) | RP2040 (`U11`) | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Inter-MCU UART** | `ESP_RP_TX` | Pin 11 (`GPIO17`) | Pin 31 (`GPIO20`) | High-speed UART ESP32-S3 → RP2040 |
| **Inter-MCU UART** | `ESP_RP_RX` | Pin 12 (`GPIO18`) | Pin 32 (`GPIO21`) | High-speed UART RP2040 → ESP32-S3 |
| **Native USB-C** | `USB_DN` / `USB_DP` | Pin 13 (`GPIO19`) / Pin 14 (`GPIO20`) | — | Direct USB-C (`J1`) via `USBLC6-2SC6` (`U1`) — no CH340G needed! |
| **ESP32-S3 Reset / Boot** | `ESP_EN` / `ESP_BOOT` | Pin 3 (`EN`) / Pin 27 (`GPIO0`) | `RPI_ESP_RST` via `J13` | Tactile buttons `SW1` (RST) & `SW2` (BOOT) |
| **RP2040 Flash (QSPI)** | `QSPI_CLK/SS/D0..D3` | — | Pins 51–56 | Connected directly to `W25Q16JVSSIQ` (`U12`) + `SW3` BOOTSEL |
| **RP2040 Crystal** | `RP_XIN` / `RP_XOUT` | — | Pins 20–21 | `12 MHz` crystal (`Y2`) + `1 kΩ` series (`R42`) + `18 pF` (`C32`/`C33`) |

---

## 2. Switch Configuration Truth Tables (`SW4`, `SW5`, `SW6`)

### A. CAN Bus Termination DIP Switch (`SW6` — 2-Pos SMD DIP, `R45 = 120 Ω`, `R51 = 120 Ω`)

| DIP 1 (`CAN_T1`) | DIP 2 (`CAN_T2`) | Effective `CANH`–`CANL` Termination | Use Case |
| :---: | :---: | :---: | :--- |
| **OFF** | **OFF** | **Open (∞ Ω)** | Mid-bus CAN node (already terminated at both ends) |
| **ON** | **OFF** | **`120 Ω`** | Standard ISO 11898 end-of-bus node |
| **OFF** | **ON** | **`120 Ω`** | Equivalent single `120 Ω` termination |
| **ON** | **ON** | **`60 Ω`** (`120 Ω \|\| 120 Ω`) | Bench single-node test or full bus termination |

### B. External I2C Logic Voltage Select (`SW4` → `U18` `TXS0102DCUR` → `J14`)

| `SW4` Position | `V_I2C` Rail | `J14` (`EXT_SCL` / `EXT_SDA`) Voltage |
| :---: | :---: | :--- |
| **Position 1 (`3.3V`)** | `+3V3` | `3.3 V` I2C logic & `3.3 V` power on `J14` Pin 2 |
| **Position 2 (`5V`)** | `+5V` | `5.0 V` level-shifted I2C logic & `5.0 V` power on `J14` Pin 2 |

### C. External SPI Logic Voltage Select (`SW5` → `U19` `TXS0104EPWR` → `J11`)

| `SW5` Position | `V_SPI` Rail | `J11` (`SCK/MOSI/MISO/CS`) Voltage |
| :---: | :---: | :--- |
| **Position 1 (`3.3V`)** | `+3V3` | `3.3 V` SPI logic & `3.3 V` power on `J11` Pin 1 |
| **Position 2 (`5V`)** | `+5V` | `5.0 V` level-shifted SPI logic & `5.0 V` power on `J11` Pin 1 |

---

## 3. ESP32-S3 (`U3`) Pin Assignment (Motion, Servos, External SPI)

| Subsystem | Signals | ESP32-S3 Pins | Connector / IC |
| :--- | :--- | :--- | :--- |
| **Dual DC Motor (`TB6612FNG` `U6`)** | `PWMA`, `AIN1`, `AIN2`, `MOTOR_STBY`, `BIN1`, `BIN2`, `PWMB` | Pins 4, 5, 6, 7, 8, 9, 10 | `J15` (Motor A), `J10` (Motor B) |
| **NEMA Stepper (`TMC2209` `U13`)** | `STEP`, `DIR`, `STEP_EN`, `STEP_UART`, `STEP_DIAG` | Pins 17, 18, 19, 20, 21 | `J27` (4-pin JST-XH: `OA1`, `OA2`, `OB1`, `OB2`) |
| **4× RC Servos** | `SERVO_1`, `SERVO_2`, `SERVO_3`, `SERVO_4` | Pins 22, 23, 24, 25 | `J2`, `J4`, `J5`, `J3` (`GND`, `+5V`, `PWM`) |
| **External SPI (3.3V/5V via `U19`)** | `EXT_SPI_SCK`, `EXT_SPI_MOSI`, `EXT_SPI_MISO`, `EXT_SPI_CS` | Pins 29, 30, 31, 32 | `J11` (`V_SPI`, `GND`, `SCK`, `MOSI`, `MISO`, `CS`) |

---

## 4. RP2040 (`U11`) Pin Assignment (Comms, Sensors, OLED, RGB, RPi HAT)

| Subsystem | Signals | RP2040 Pins | Connector / IC |
| :--- | :--- | :--- | :--- |
| **RPi HAT UART0** | `RPI_RX`, `RPI_TX` | Pins 2, 3 (`GPIO0`, `GPIO1`) | `J13` Pins 8 & 10 (Direct Pi communication!) |
| **CAN Bus (`MCP2515` `U14`)** | `CAN_SCK`, `CAN_MOSI`, `CAN_MISO`, `CAN_CS`, `CAN_INT` | Pins 4–8 (`GPIO2`–`GPIO6`) | `U14` → `U15` (`SN65HVD230`) → `SW6` → `J23` |
| **RS485 (`SP3485EN` `U16`)** | `RS485_DE`, `RS485_TX`, `RS485_RX` | Pins 9, 11, 12 (`GPIO7`–`GPIO9`) | `U16` → `J24` (`+5V`, `A`, `B`, `GND`) |
| **5V TTL UART (`TXS0102` `U17`)** | `TTL_TX`, `TTL_RX` | Pins 13, 14 (`GPIO10`, `GPIO11`) | `U17` → `J25` (`+5V`, `TX_5V`, `RX_5V`, `GND`) |
| **Shared I2C Bus** | `SDA`, `SCL` | Pins 15, 16 (`GPIO12`, `GPIO13`) | `DISP1` (`0x3C`), `BNO055` (`0x28`), `INA3221` (`0x40`), `J13`, `U18`→`J14` |
| **Sensors & Alerts** | `IMU_INT`, `BMS_ALERT`, `BNO_NRST`, `PWR_FAIL_N` | Pins 17, 18, 36, 35 | `U9` (`BNO055`), `U10` (`INA3221`), `U8` (`MAX6793`) |
| **Permanent 0.91" OLED Reset** | `OLED_RST` | Pin 19 (`GPIO15`) | `DISP1` Pin 9 (`ER-OLED0.91-3W`) |
| **RPi HAT SPI0 + IRQ** | `RPI_MISO`, `RPI_CE0`, `RPI_SCLK`, `RPI_MOSI`, `RPI_IRQ` | Pins 27, 28, 29, 30, 34 | `J13` Pins 21, 24, 23, 19, 11 |
| **4× RGB LEDs (`WS2812B-2020`)** | `LED_DATA_RAW` | Pin 37 (`GPIO25`) | `R48` (`330 Ω`) → `D3` → `D4` → `D5` → `D6` |
| **Analog Expansion** | `ADC_1`, `ADC_2`, `DAC_1`, `DAC_2` | Pins 38, 39, 40, 41 (`GPIO26`–`GPIO29`) | `J6`, `J7`, `J8`, `J9` |

---

## 5. Connector Pinout Quick Reference

| Connector | Type | Pinout |
| :--- | :--- | :--- |
| **`J16`** | 2-pin Screw Terminal (2.54 mm) | `1: +12V_IN`, `2: GND` (Main 12V / 3S LiPo battery input) |
| **`J28`** | 1× **JST-XH 2-pin** (`B2B-XH-A`) | `1: +12V`, `2: GND` (Dedicated `+12V` power output) |
| **`J32`** | 1× **JST-XH 2-pin** (`B2B-XH-A`) | `1: +5V`, `2: GND` (Dedicated `+5V` power output) |
| **`J23`** (CAN) | **JST-GH 4-pin Horiz** (`SM04B-GHS-TB`) | `1: +5V`, `2: CANH`, `3: CANL`, `4: GND` |
| **`J24`** (RS485) | **JST-GH 4-pin Horiz** (`SM04B-GHS-TB`) | `1: +5V`, `2: RS485_A`, `3: RS485_B`, `4: GND` |
| **`J25`** (TTL 5V) | **JST-GH 4-pin Horiz** (`SM04B-GHS-TB`) | `1: +5V`, `2: TTL_TX_5V`, `3: TTL_RX_5V`, `4: GND` |
| **`J27`** (NEMA) | **JST-XH 4-pin** (`B4B-XH-A`) | `1: STEP_OA1`, `2: STEP_OA2`, `3: STEP_OB1`, `4: STEP_OB2` |
| **`J14`** (Ext I2C) | 1×4 2.54 mm Female Header | `1: GND`, `2: V_I2C (3.3V/5V)`, `3: EXT_SCL`, `4: EXT_SDA` |
| **`J11`** (Ext SPI) | 1×6 2.54 mm Female Header | `1: V_SPI (3.3V/5V)`, `2: GND`, `3: SCK`, `4: MOSI`, `5: MISO`, `6: CS` |
| **`DISP1`** (OLED) | 15-pin 0.50 mm FPC Direct-Solder | `1–4: C2P/C2N/C1N/C1P`, `5/7: +3V3`, `6/8/12: GND`, `9: RST`, `10: SCL`, `11: SDA`, `13: IREF`, `14: VCOMH`, `15: VCC` |
| **`H1`–`H4`** | 4× `3.2 mm` NPTH Mounting Holes | **Isolated** (`58.0 × 49.0 mm` RPi 4B pitch, ZERO GND/PWR connection) |
