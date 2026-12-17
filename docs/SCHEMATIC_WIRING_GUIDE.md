# Little Daisies Dual-MCU Robotics HAT v2 (`esp_custom`): Schematic & Wiring Guide

This document describes the complete v2 two-sheet hierarchical schematic architecture, **ESP32-WROOM-32E (`U3`)** and **RP2040 (`U11`)** pin allocation split, direct Raspberry Pi HAT bus, serial JST-GH connectors, NEMA stepper driver, onboard OLED/LED UI, and power telemetry tree (`little_daisies_dev_board.kicad_pro`).

---

## 1. Dual-MCU Architecture Split

To eliminate pin shortages while keeping real-time motor timing deterministic and peripheral I/O flexible, the board divides responsibilities cleanly across two microcontrollers linked via a dedicated inter-MCU UART (`ESP_RP_TX` / `ESP_RP_RX`):

* **`ESP32-WROOM-32E` (`U3` — Motion & Wireless Controller):** Drives `TB6612FNG` dual DC motors (`U6`), `TMC2209-LA` NEMA stepper (`U13`), 4× RC servo outputs (`J2`–`J5`), and USB-C programming/debug (`CH340G` `U5`).
* **`RP2040` (`U11` — Comms, Sensor & UI Hub):** Manages CAN (`MCP2515` + `SN65HVD230`), RS485 (`MAX3485`), 5V TTL (`TXS0102`), direct Raspberry Pi HAT UART/SPI/I2C/IRQ bridge (`J13`), `BNO055` IMU (`U9`), `INA3221` power monitor (`U10`), 0.91" I2C OLED (`J26`), 4× `WS2812B-2020` RGB LEDs (`D3`–`D6`), and analog/expansion ports (`J6`–`J9`).

---

## 2. ESP32-WROOM-32E (`U3`) Pin Allocation Matrix

| ESP32 Pin | GPIO | Net Name | Subsystem / Target | Notes |
| :---: | :---: | :--- | :--- | :--- |
| **Pin 3** | `EN` | `ESP_EN` | Reset (`SW1`) + `RPI_ESP_RST` | 10 kΩ pull-up (`R4`) + 100 Ω (`R5`) + 10 µF (`C5`); RPi GPIO4 can reset ESP32 |
| **Pin 8** | `IO32` | `SERVO_3` | Servo Header (`J5`) | 50 Hz RC PWM |
| **Pin 9** | `IO33` | `SERVO_4` | Servo Header (`J3`) | 50 Hz RC PWM |
| **Pin 10** | `IO25` | `ESP_RP_TX` | **RP2040 (`U11.32`)** | Inter-MCU UART (ESP32 TX → RP2040 RX) |
| **Pin 11** | `IO26` | `ESP_RP_RX` | **RP2040 (`U11.31`)** | Inter-MCU UART (RP2040 TX → ESP32 RX) |
| **Pin 12** | `IO27` | `PWMB` | **TB6612FNG (`U6.15`)** | DC Motor B speed PWM |
| **Pin 13** | `IO14` | `SERVO_2` | Servo Header (`J4`) | 50 Hz RC PWM |
| **Pin 16** | `IO13` | `SERVO_1` | Servo Header (`J2`) | 50 Hz RC PWM |
| **Pin 23** | `IO15` | `BIN2` | **TB6612FNG (`U6.16`)** | DC Motor B direction bit 2 |
| **Pin 24** | `IO2` | `BIN1` | **TB6612FNG (`U6.17`)** | DC Motor B direction bit 1 (10 kΩ pull-down `R7`) |
| **Pin 25** | `IO0` | `ESP_BOOT` | Boot Button (`SW2`) | 10 kΩ pull-up (`R6`) + 100 Ω (`R10`) + 100 nF (`C9`) |
| **Pin 26** | `IO4` | `PWMA` | **TB6612FNG (`U6.23`)** | DC Motor A speed PWM |
| **Pin 27** | `IO16` | `AIN1` | **TB6612FNG (`U6.21`)** | DC Motor A direction bit 1 |
| **Pin 28** | `IO17` | `AIN2` | **TB6612FNG (`U6.22`)** | DC Motor A direction bit 2 |
| **Pin 29** | `IO5` | `MOTOR_STBY` | **TB6612FNG (`U6.19`)** | Active-high DC motor driver standby control |
| **Pin 30** | `IO18` | `STEP` | **TMC2209-LA (`U13.16`)** | NEMA stepper step pulse |
| **Pin 31** | `IO19` | `DIR` | **TMC2209-LA (`U13.19`)** | NEMA stepper direction |
| **Pin 33** | `IO21` | `STEP_UART` | **TMC2209-LA (`U13.14`)** | Single-wire PDN_UART configuration & diagnostics |
| **Pin 34** | `RXD0` | `UART_RX` | **CH340G (`U5.2`)** | USB-C UART RX |
| **Pin 35** | `TXD0` | `UART_TX` | **CH340G (`U5.3`)** | USB-C UART TX |
| **Pin 36** | `IO22` | `STEP_DIAG` | **TMC2209-LA (`U13.11`)** | StallGuard4 / fault diagnostic output |
| **Pin 37** | `IO23` | `STEP_EN` | **TMC2209-LA (`U13.2`)** | Active-low stepper enable (pulled up for safe boot) |

---

## 3. RP2040 (`U11`) Pin Allocation Matrix

| RP2040 Pin | GPIO | Net Name | Subsystem / Target | Notes |
| :---: | :---: | :--- | :--- | :--- |
| **Pin 2** | `GPIO0` | `RPI_RX` | **RPi HAT `J13.10`** | UART0 TX → Raspberry Pi UART0 RXD (direct HAT serial) |
| **Pin 3** | `GPIO1` | `RPI_TX` | **RPi HAT `J13.8`** | UART0 RX ← Raspberry Pi UART0 TXD (direct HAT serial) |
| **Pin 4** | `GPIO2` | `CAN_SCK` | **MCP2515 (`U14.14`)** | SPI0 SCK for CAN controller |
| **Pin 5** | `GPIO3` | `CAN_MOSI` | **MCP2515 (`U14.16`)** | SPI0 TX for CAN controller |
| **Pin 6** | `GPIO4` | `CAN_MISO` | **MCP2515 (`U14.17`)** | SPI0 RX for CAN controller |
| **Pin 7** | `GPIO5` | `CAN_CS` | **MCP2515 (`U14.18`)** | CAN chip select |
| **Pin 8** | `GPIO6` | `CAN_INT` | **MCP2515 (`U14.13`)** | Active-low CAN interrupt |
| **Pin 9** | `GPIO7` | `RS485_DE` | **MAX3485 (`U16.2`, `U16.3`)** | Half-duplex DE/~RE direction control |
| **Pin 11** | `GPIO8` | `RS485_TX` | **MAX3485 (`U16.4`)** | UART1 TX → RS485 DI |
| **Pin 12** | `GPIO9` | `RS485_RX` | **MAX3485 (`U16.1`)** | UART1 RX ← RS485 RO |
| **Pin 13** | `GPIO10` | `TTL_TX` | **TXS0102 (`U17.5`)** | PIO/UART TX → 5V TTL level shifter (`J25.2`) |
| **Pin 14** | `GPIO11` | `TTL_RX` | **TXS0102 (`U17.4`)** | PIO/UART RX ← 5V TTL level shifter (`J25.3`) |
| **Pin 15** | `GPIO12` | `SDA` | **System I2C Bus** | Shared: `BNO055` (`0x28`), `INA3221` (`0x40`), `OLED` (`J26`), `RPi J13.3`, `J14` |
| **Pin 16** | `GPIO13` | `SCL` | **System I2C Bus** | Shared: `BNO055` (`0x28`), `INA3221` (`0x40`), `OLED` (`J26`), `RPi J13.5`, `J14` |
| **Pin 17** | `GPIO14` | `IMU_INT` | **BNO055 (`U9.14`)** | IMU interrupt |
| **Pin 18** | `GPIO15` | `BMS_ALERT` | **INA3221 (`U10.8`, `U10.9`)** | Wired-OR power monitor alert |
| **Pin 26** | `RUN` | `RP_RUN` | **RPi HAT `J13.13`** | Active-low RP2040 reset (RPi GPIO27 can reset RP2040) |
| **Pin 27** | `GPIO16` | `RPI_MISO` | **RPi HAT `J13.21`** | Direct RPi SPI0 MISO |
| **Pin 28** | `GPIO17` | `RPI_CE0` | **RPi HAT `J13.24`** | Direct RPi SPI0 CE0 |
| **Pin 29** | `GPIO18` | `RPI_SCLK` | **RPi HAT `J13.23`** | Direct RPi SPI0 SCLK |
| **Pin 30** | `GPIO19` | `RPI_MOSI` | **RPi HAT `J13.19`** | Direct RPi SPI0 MOSI |
| **Pin 31** | `GPIO20` | `ESP_RP_RX` | **ESP32 (`U3.11`)** | Inter-MCU UART (RP2040 TX → ESP32 RX) |
| **Pin 32** | `GPIO21` | `ESP_RP_TX` | **ESP32 (`U3.10`)** | Inter-MCU UART (ESP32 TX → RP2040 RX) |
| **Pin 34** | `GPIO22` | `RPI_IRQ` | **RPi HAT `J13.11`** | Interrupt request to Raspberry Pi GPIO17 |
| **Pin 35** | `GPIO23` | `PWR_FAIL_N` | **MAX6793 (`U8.4`)** | Active-low 3S low-battery warning (~9.44 V threshold) |
| **Pin 36** | `GPIO24` | `BNO_NRST` | **BNO055 (`U9.11`)** | Hardware reset line (also supervised by `U8.8`) |
| **Pin 37** | `GPIO25` | `LED_DATA_RAW` | **WS2812B Chain (`D3`–`D6`)** | 330 Ω series resistor (`R48`) → `D3.DIN` (`LED_D0`) |
| **Pin 38** | `GPIO26` (ADC0) | `ADC_1` | Expansion Header (`J6`) | 12-bit ADC input 1 |
| **Pin 39** | `GPIO27` (ADC1) | `ADC_2` | Expansion Header (`J7`) | 12-bit ADC input 2 |
| **Pin 40** | `GPIO28` (ADC2) | `DAC_1` | Expansion Header (`J8`) | Analog / PWM expansion 1 |
| **Pin 41** | `GPIO29` (ADC3) | `DAC_2` | Expansion Header (`J9`) | Analog / PWM expansion 2 |
| **Pins 51–56** | `QSPI` | `QSPI_*` | **W25Q16JVSS (`U12`)** | 16 Mbit external QSPI flash + `SW3` BOOTSEL on `QSPI_SS` |

---

## 4. Direct Raspberry Pi 40-Pin HAT Interface (`J13`)

No USB cable is required when mounted as a Raspberry Pi HAT. `J13` provides direct bus communication, interrupts, reset control, and shared power:

| `J13` Pin | RPi Signal | Net Name | Connected To | Function |
| :---: | :--- | :--- | :--- | :--- |
| **1, 17** | `3V3` | `+3V3` | Main 3.3V Rail | Shared logic reference |
| **2, 4** | `5V` | `+5V` | Main 5V Buck Rail | Bidirectional 5V power (HAT can power Pi via `U4` 3A buck) |
| **3** | `GPIO2 (SDA1)` | `SDA` | `U11.15`, `U9`, `U10`, `J26` | Shared I2C bus |
| **5** | `GPIO3 (SCL1)` | `SCL` | `U11.16`, `U9`, `U10`, `J26` | Shared I2C bus |
| **7** | `GPIO4` | `RPI_ESP_RST` | ESP32 `EN` reset transistor/gate | Raspberry Pi can hardware-reset ESP32 |
| **8** | `GPIO14 (TXD0)` | `RPI_TX` | `RP2040` Pin 3 (`GPIO1`) | Direct RPi → HAT UART |
| **10** | `GPIO15 (RXD0)` | `RPI_RX` | `RP2040` Pin 2 (`GPIO0`) | Direct HAT → RPi UART |
| **11** | `GPIO17` | `RPI_IRQ` | `RP2040` Pin 34 (`GPIO22`) | HAT-to-Pi event interrupt |
| **13** | `GPIO27` | `RP_RUN` | `RP2040` Pin 26 (`RUN`) | Raspberry Pi can hardware-reset RP2040 |
| **19** | `GPIO10 (MOSI)` | `RPI_MOSI` | `RP2040` Pin 30 (`GPIO19`) | High-speed SPI0 MOSI |
| **21** | `GPIO9 (MISO)` | `RPI_MISO` | `RP2040` Pin 27 (`GPIO16`) | High-speed SPI0 MISO |
| **23** | `GPIO11 (SCLK)` | `RPI_SCLK` | `RP2040` Pin 29 (`GPIO18`) | High-speed SPI0 SCLK |
| **24** | `GPIO8 (CE0)` | `RPI_CE0` | `RP2040` Pin 28 (`GPIO17`) | High-speed SPI0 Chip Select |
| **6,9,14,20,25,30,34,39** | `GND` | `GND` | Solid `In1.Cu` GND Plane | Low-impedance ground return |

---

## 5. Serial Connectors (JST GH 1.25 mm Horizontal), Stepper & UI Pinouts

| Connector | Type | Pin 1 | Pin 2 | Pin 3 | Pin 4 | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`J23` (CAN)** | JST GH 4-pin Horiz (`SM04B-GHS-TB`) | `+5V` | `CANH` | `CANL` | `GND` | `MCP2515` + `SN65HVD230`, 120 Ω termination |
| **`J24` (RS485)** | JST GH 4-pin Horiz (`SM04B-GHS-TB`) | `+5V` | `RS485_A` | `RS485_B` | `GND` | `MAX3485` half-duplex, 120 Ω termination + bias |
| **`J25` (TTL)** | JST GH 4-pin Horiz (`SM04B-GHS-TB`) | `+5V` | `TTL_TX_5V` | `TTL_RX_5V` | `GND` | `TXS0102DCU` 3.3V ↔ 5V bidirectional |
| **`J26` (OLED)** | 1×4 2.54 mm Socket | `GND` | `+3V3` | `SCL` | `SDA` | Standard 0.91" 128×32 SSD1306 I2C OLED pinout |
| **`J27` (Stepper)** | JST XH 4-pin (`B4B-XH-A`) | `STEP_OA1` | `STEP_OA2` | `STEP_OB1` | `STEP_OB2` | Bipolar NEMA-17 coils A & B from `TMC2209-LA` (`U13`) |

---

## 6. Power Architecture & Bottom Thermal-Pad Zone (`B.Cu`)

All high-dissipation power converters, current-sense shunts, and motor drivers are intentionally placed on **`B.Cu`** inside the **`THERMAL PAD ZONE`** silkscreen box so a single flat silicone thermal pad can thermally couple them to an external heatsink or metal robot frame:

```text
  12V / 3S LiPo Input (J16)
         │
         ▼ (+12V_IN)
  [ R24: 10 mΩ Shunt (B.Cu) ] ◄──── INA3221 (U10, B.Cu) CH1
         │
         ▼ (+12V)
         ├──► TB6612FNG Dual DC Motor Driver (U6, B.Cu)  ──► J15 (Motor A), J10 (Motor B)
         ├──► TMC2209-LA NEMA Stepper Driver (U13, B.Cu) ──► J27 (NEMA-17 Stepper)
         ├──► MAX6793TPSD2+T HV Dual LDO & Supv. (U8, B.Cu)
         │       ├── OUT1 (+3V3_SENS, 150 mA) ──► BNO055 (U9) & INA3221 (U10)
         │       ├── OUT2 (+5V_AUX, 150 mA)   ──► Clean Auxiliary 5V Rail
         │       ├── PFI (~9.44 V 3S threshold) ──► PWR_FAIL_N → RP2040 GPIO23
         │       └── ~RESET (BNO_NRST)        ──► BNO055 Hardware Power-On Reset
         └──► LM2596S-5 5V/3A Buck Converter (U4, L1, D2 — B.Cu)
                 │ (+5V_BUCK)
                 ▼
          [ R25: 10 mΩ Shunt (B.Cu) ] ◄──── INA3221 (U10, B.Cu) CH2
                 │
                 ▼ (+5V)
                 ├──► 4× Servos (J2–J5), RPi HAT (J13), JST-GH Power (J23–J25), WS2812B (D3–D6), Amber LED (D8)
                 └──► AMS1117-3.3 Main 3.3V LDO (U2, B.Cu)
                         │ (+3V3_REG)
                         ▼
                  [ R26: 10 mΩ Shunt (B.Cu) ] ◄──── INA3221 (U10, B.Cu) CH3
                         │
                         ▼ (+3V3)
                         └──► ESP32 (U3), RP2040 (U11), W25Q16 (U12), CAN/RS485/TTL ICs, OLED (J26), Green LED (D7)
```
