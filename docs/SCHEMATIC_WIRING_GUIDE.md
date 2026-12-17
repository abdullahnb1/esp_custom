# Custom ESP32 Robotics HAT (`esp_custom`): Schematic & Wiring Guide

This document describes the complete schematic architecture, ESP32-WROOM-32E pin allocation, power tree, and subsystem wiring for the **Little Daisies Custom ESP32 Robotics HAT** (`little_daisies_dev_board.kicad_pro`).

---

## 1. ESP32-WROOM-32E (`U3`) Pin Allocation Matrix

| ESP32 Pin | GPIO | Net Name | Subsystem / Target | Notes |
| :---: | :---: | :--- | :--- | :--- |
| **Pin 3** | `EN` | `ESP_EN` | Reset Button (`SW1`) | 10 kΩ pull-up (`R4`) + 100 Ω (`R5`) + 10 µF (`C5`) |
| **Pin 4** | `SENSOR_VP` (GPIO36) | `IMU_INT` | **BNO055 IMU (`U9.14`)** | Dedicated input-only interrupt pin |
| **Pin 5** | `SENSOR_VN` (GPIO39) | `BMS_ALERT` | **INA3221 (`U10.8`, `U10.9`)** | Wired-OR `WARNING` + `CRITICAL` open-drain alert (10 kΩ pull-up `R29`) |
| **Pin 6** | `IO34` | `DAC_1` | Expansion Socket (`J8`) | 3.3V analog/input expansion |
| **Pin 7** | `IO35` | `DAC_2` | Expansion Socket (`J9`) | 3.3V analog/input expansion |
| **Pin 8** | `IO32` | `SERVO_3` | Servo Header (`J5`) | 50 Hz RC PWM |
| **Pin 9** | `IO33` | `SERVO_4` | Servo Header (`J3`) | 50 Hz RC PWM |
| **Pin 10** | `IO25` | `ADC_1` | Expansion Socket (`J6`) | 3.3V ADC/DAC expansion |
| **Pin 11** | `IO26` | `ADC_2` | Expansion Socket (`J7`) | 3.3V ADC/DAC expansion |
| **Pin 12** | `IO27` | `PWMB` | **TB6612FNG (`U6.15`)** | Motor B speed PWM |
| **Pin 13** | `IO14` | `SERVO_2` | Servo Header (`J4`) | 50 Hz RC PWM |
| **Pin 16** | `IO13` | `SERVO_1` | Servo Header (`J2`) | 50 Hz RC PWM |
| **Pin 23** | `IO15` | `BIN2` | **TB6612FNG (`U6.16`)** | Motor B direction bit 2 |
| **Pin 24** | `IO2` | `BIN1` | **TB6612FNG (`U6.17`)** | Motor B direction bit 1 (10 kΩ pull-down `R7`) |
| **Pin 25** | `IO0` | `ESP_BOOT` | Boot Button (`SW2`) | 10 kΩ pull-up (`R6`) + 100 Ω (`R10`) + 100 nF (`C9`) |
| **Pin 26** | `IO4` | `PWMA` | **TB6612FNG (`U6.23`)** | Motor A speed PWM |
| **Pin 27** | `IO16` | `AIN1` | **TB6612FNG (`U6.21`)** | Motor A direction bit 1 |
| **Pin 28** | `IO17` | `AIN2` | **TB6612FNG (`U6.22`)** | Motor A direction bit 2 |
| **Pin 29** | `IO5` | `CS` | Level-Shifted SPI (`Q6` → `J11.3`) | SPI Chip Select |
| **Pin 30** | `IO18` | `SCK` | Level-Shifted SPI (`Q5` → `J11.4`) | SPI Clock |
| **Pin 31** | `IO19` | `MISO` | Level-Shifted SPI (`Q4` → `J11.5`) | SPI MISO |
| **Pin 33** | `IO21` | `SDA` | **System I2C Bus** | Shared by **BNO055 (`0x28`)**, **INA3221 (`0x40`)**, and level-shifter `Q7` → `J14.3` |
| **Pin 34** | `RXD0` | `UART_RX` | **CH340G (`U5.2`)** | USB-UART RX |
| **Pin 35** | `TXD0` | `UART_TX` | **CH340G (`U5.3`)** | USB-UART TX |
| **Pin 36** | `IO22` | `SCL` | **System I2C Bus** | Shared by **BNO055 (`0x28`)**, **INA3221 (`0x40`)**, and level-shifter `Q8` → `J14.4` |
| **Pin 37** | `IO23` | `MOSI` | Level-Shifted SPI (`Q3` → `J11.6`) | SPI MOSI |

---

## 2. Power Architecture & Telemetry Tree

```text
  12V / 3S LiPo Input (J16)
         │
         ▼ (+12V_IN)
  [ R24: 10 mΩ Shunt ] ◄──── INA3221 (U10) Channel 1 (Pack V & Total I)
         │
         ▼ (+12V)
         ├──► TB6612FNG Motor Driver (U6 VM)
         ├──► MAX6793TPSD2+T HV Dual LDO & Supervisor (U8 IN, 5V–72V)
         │       ├── OUT1 (+3V3_SENS, 150 mA, C17 10 µF) ──► BNO055 (U9) & INA3221 (U10)
         │       ├── OUT2 (+5V_AUX, 150 mA, C18 10 µF)   ──► Clean Auxiliary 5V Rail
         │       ├── PFI (R30 100 kΩ / R31 15 kΩ)        ──► ~9.44 V 3S Low-Battery Monitor (~PFO)
         │       └── ~RESET (BNO_NRST)                   ──► BNO055 Hardware Power-On Reset
         └──► LM2596S-5 5V/3A Buck Converter (U4 + L1 33 µH + D2 SS34 + C19/C20)
                 │ (+5V_BUCK)
                 ▼
          [ R25: 10 mΩ Shunt ] ◄──── INA3221 (U10) Channel 2 (5V Rail V & I)
                 │
                 ▼ (+5V)  ◄── (Optional USB-C VBUS via R3 0 Ω jumper)
                 ├──► 4× Servo Headers (J2–J5), RPi 4 Header (J13), CH340G (U5), J12/J22
                 └──► AMS1117-3.3 Main 3.3V LDO (U2)
                         │ (+3V3_REG)
                         ▼
                  [ R26: 10 mΩ Shunt ] ◄──── INA3221 (U10) Channel 3 (3.3V Rail V & I)
                         │
                         ▼ (+3V3)
                         └──► ESP32-WROOM-32E (U3), TB6612FNG VCC, Level Shifters, RPi Header (J13)
```

---

## 3. Newly Integrated ICs

### A. `U8`: MAX6793TPSD2+T (TQFN-20, 5 × 5 mm)
* **Input (`IN` pins 17, 18; `ENABLE1` pin 20; `ENABLE2` pin 15):** `+12V` with `C16` (`1 µF`) bypass to `GND`.
* **Regulator 1 (`OUT1` pins 1, 2; `SET1` pin 3 → `GND`):** Fixed `+3.3 V` (`+3V3_SENS`, `C17` `10 µF` 0805) powering `BNO055` and `INA3221` isolated from noisy ESP32 Wi-Fi TX bursts.
* **Regulator 2 (`OUT2` pins 13, 14):** Fixed `+5.0 V` (`+5V_AUX`, `C18` `10 µF` 0805).
* **Supervisory & Watchdog:** `CSWT` (pin 5), `CSRT` (pin 6), and `~HOLD` (pin 12) tied to `+3V3_SENS` (internal fixed timeouts); `WD-DIS` (pin 9) and `WDI` (pin 11) tied to `GND` (watchdog disabled by default); `~RESET` (pin 8) drives `BNO_NRST` to `U9.11`.
* **Power-Fail Monitor:** `PFI` (pin 16) driven by `R30` (`100 kΩ`) / `R31` (`15 kΩ`) from `+12V` (1.231 V threshold → trips at **9.44 V** for 3S LiPo protection); `~PFO` (pin 4) pulled up via `R32` (`10 kΩ`) to `+3V3_SENS`.

### B. `U9`: Bosch BNO055 9-DOF IMU (LGA-28, 5.2 × 3.8 mm)
* **Power:** `VDD` (pin 3) and `VDDIO` (pin 28) on `+3V3_SENS` (`C21`, `C22` `100 nF`); internal regulator `CAP` (pin 9) decoupled via `C23` (`100 nF`) to `GND`.
* **I2C Mode & Address:** `PS0` (pin 6) = `GND`, `PS1` (pin 5) = `GND` (I2C mode); `COM3` (pin 17) = `GND` (I2C address **`0x28`**); `COM1` (pin 19) = `SDA`; `COM0` (pin 20) = `SCL`.
* **Control & Interrupt:** `~BOOT_LOAD_PIN` (pin 4) pulled up via `R27` (`10 kΩ`); `~RESET` (pin 11) connected to `BNO_NRST` (`R28` `10 kΩ` pull-up); `INT` (pin 14) connected to `IMU_INT` → ESP32 `GPIO36` (`SENSOR_VP`).
* **Clock:** Internal oscillator used (`XIN32`/`XOUT32` left unconnected per datasheet).

### C. `U10`: Texas Instruments INA3221 (VQFN-16, 4 × 4 mm)
* **Power & I2C:** `VS` (pin 4) and `VPU` (pin 16) on `+3V3_SENS` (`C24` `100 nF`); `A0` (pin 5) = `GND` (I2C address **`0x40`**); `SDA` (pin 7) / `SCL` (pin 6) on ESP32 I2C bus.
* **Sensing Channels:**
  * **CH1 (`IN+1`/`IN-1`):** Across `R24` (`10 mΩ` 1206) between `+12V_IN` and `+12V`.
  * **CH2 (`IN+2`/`IN-2`):** Across `R25` (`10 mΩ` 1206) between `+5V_BUCK` and `+5V`.
  * **CH3 (`IN+3`/`IN-3`):** Across `R26` (`10 mΩ` 1206) between `+3V3_REG` and `+3V3`.
* **Alerts:** `WARNING` (pin 8) and `CRITICAL` (pin 9) wired-OR to `BMS_ALERT` (`R29` `10 kΩ` pull-up) → ESP32 `GPIO39` (`SENSOR_VN`).
