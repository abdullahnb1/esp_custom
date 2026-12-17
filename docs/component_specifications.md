# Component Selection and Technical Specifications

Technical specifications for the primary ICs and power architecture of the **Little Daisies Custom ESP32 Robotics HAT (`esp_custom`)**.

---

## 1. 9-DOF Absolute Orientation IMU (`U9`): Bosch **BNO055**
* **Package:** `Package_LGA:LGA-28_5.2x3.8mm_P0.5mm`
* **Type:** Intelligent 9-axis sensor (3-axis accelerometer, 3-axis gyroscope, 3-axis magnetometer + Cortex-M0+ sensor fusion).
* **Supply Rail:** `+3V3_SENS` (from `U8` MAX6793 OUT1) with `C21`, `C22` (`100 nF`) decoupling and `C23` (`100 nF`) on `CAP` (pin 9).
* **Interface:** I2C (`PS0 = GND`, `PS1 = GND`), 7-bit address **`0x28`** (`COM3 = GND`).
* **Connections:**
  * `COM1` (pin 19) → `SDA` (ESP32 GPIO21)
  * `COM0` (pin 20) → `SCL` (ESP32 GPIO22)
  * `INT` (pin 14) → `IMU_INT` (ESP32 GPIO36 / `SENSOR_VP`)
  * `~RESET` (pin 11) → `BNO_NRST` (driven by `U8` MAX6793 `~RESET`, 10 kΩ pull-up `R28`)
  * `~BOOT_LOAD_PIN` (pin 4) → 10 kΩ pull-up `R27` to `+3V3_SENS`

---

## 2. High-Voltage Dual LDO & Supervisor (`U8`): ADI **MAX6793TPSD2+T**
* **Package:** `Package_DFN_QFN:TQFN-20-1EP_5x5mm_P0.65mm_EP3.1x3.1mm`
* **Input Range:** 5 V – 72 V (`+12V` battery rail, `C16` `1 µF` bypass).
* **Regulated Outputs:**
  * **OUT1 (`+3V3_SENS`):** Fixed `+3.3 V` (`SET1 = GND`), 150 mA max, `C17` (`10 µF` 0805) — dedicated low-noise rail for `BNO055` and `INA3221`.
  * **OUT2 (`+5V_AUX`):** Fixed `+5.0 V`, 150 mA max, `C18` (`10 µF` 0805) — clean auxiliary 5 V rail.
* **Supervisory Features:**
  * Active-low push-pull `~RESET` (pin 8) connected to `BNO_NRST` (87.5% reset threshold on OUT1).
  * Power-Fail Comparator (`PFI` pin 16) monitoring `+12V` via `R30` (`100 kΩ`) / `R31` (`15 kΩ`) → triggers `~PFO` (`PWR_FAIL_N`, `R32` 10 kΩ pull-up) below ~9.44 V.
  * Watchdog disabled by default (`WD-DIS = GND`, `WDI = GND`); `CSWT`, `CSRT`, `~HOLD` tied to `+3V3_SENS`.

---

## 3. Triple-Channel Power Monitor (`U10`): TI **INA3221**
* **Package:** `Package_DFN_QFN:Texas_RGV0016A_VQFN-16-1EP_4x4mm_P0.65mm_EP2.1x2.1mm`
* **Supply Rail:** `+3V3_SENS` (`VS` pin 4, `VPU` pin 16, `C24` `100 nF` bypass).
* **Interface:** I2C (`A0 = GND`, 7-bit address **`0x40`**), shared on ESP32 GPIO21/GPIO22.
* **Channels (all `10 mΩ` 1206 shunts):**
  * **CH1 (`R24`):** `+12V_IN` → `+12V` (total battery input voltage & current)
  * **CH2 (`R25`):** `+5V_BUCK` → `+5V` (5 V buck converter output voltage & current)
  * **CH3 (`R26`):** `+3V3_REG` → `+3V3` (3.3 V LDO output voltage & current)
* **Alerts:** `WARNING` (pin 8) & `CRITICAL` (pin 9) wired-OR to `BMS_ALERT` (`R29` 10 kΩ pull-up) → ESP32 GPIO39 (`SENSOR_VN`).

---

## 4. Main Power Converters (`U4`, `U2`)
* **5 V Buck Converter (`U4`, LM2596S-5, TO-263-5):** Converts `+12V` to `+5V_BUCK` (3 A) using `L1` (`33 µH`), `D2` (`SS34` SMA Schottky), `C19` (`22 µF` 1206 input), `C20` (`22 µF` 1206 output), and `C25` (`100 nF`).
* **3.3 V Main LDO (`U2`, AMS1117-3.3, SOT-223):** Converts `+5V` to `+3V3_REG` (800 mA) for ESP32-WROOM-32E, TB6612FNG logic, level shifters, and Raspberry Pi HAT header.

---

## 5. Dual DC Motor Driver (`U6`): Toshiba **TB6612FNG**
* **Package:** `Package_SO:SSOP-24_5.3x8.2mm_P0.65mm`
* **Motor Power (`VM`):** `+12V` (`C11` `10 µF/50 V` electrolytic + `C12` `100 nF`).
* **Control Pins:** `AIN1` (GPIO16), `AIN2` (GPIO17), `PWMA` (GPIO4), `BIN1` (GPIO2 + `R7` 10 kΩ pull-down), `BIN2` (GPIO15), `PWMB` (GPIO27), `STBY` (`R11` 10 kΩ pull-up to `+3V3`).
* **Outputs:** `J15` (`DC_A+`/`DC_A-`), `J10` (`DC_B-`/`DC_B+`).

---

## 6. Interfaces, Level Shifters & Buttons
* **USB-C & UART (`J1`, `U1`, `U5`, `Y1`):** CH340G + 12 MHz crystal + USBLC6-2SC6 ESD + 5.1 kΩ CC1/CC2 pull-downs (`R1`, `R2`).
* **Level Shifters (`Q3`–`Q8`, BSS138):** 4× SPI (`J11`) and 2× I2C (`J14`) channels translating between `+3V3` and `+XV` (selectable 3.3 V / 5 V via `J12`).
* **Servos & Analog (`J2`–`J9`):** 4× 3-pin servo headers (`SERVO_1`–`SERVO_4`) and 4× 3-pin ADC/DAC sockets (`ADC_1`, `ADC_2`, `DAC_1`, `DAC_2`).
* **Raspberry Pi 4 Header (`J13`):** 2×20 HAT connector providing `+3V3`, `+5V`, and `GND`.
* **Buttons (`SW1`, `SW2`):** SMD tactile `EN` (Reset) and `BOOT` (GPIO0) buttons with RC debounce/delay networks.
