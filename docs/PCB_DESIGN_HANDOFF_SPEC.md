> **This page describes the old board v3.1. Do not build it and do not order its files.** The current board is [little daisies HAT v4](../hardware/little_daisies_hat/README.md). The pin map and the connectors are different.

# Little Daisies Robotics HAT (`esp_custom` v3.1) — Hardware Design & Handoff Specification

> **Audience:** PCB Design & Hardware Engineer taking over layout, schematic refinement, or revision work on the **Little Daisies Robotics HAT (`esp_custom`)**.
>
> **Purpose:** This document defines **every functional requirement and the exact IC/component chosen to implement it**, **all physical and mechanical constraints**, the **4-layer PCB stackup strategy**, **JLCPCB lowest-cost + ROMER SMT manufacturing rules**, and a **detailed engineering trade-off analysis comparing the current `RP2040` dual-MCU architecture against a single-MCU + GPIO expander / pin multiplexer architecture**.

---

## Table of Contents

1. [System Overview & Current Revision (`v3.1`)](#1-system-overview--current-revision-v31)
2. [Functional Requirements & Component Implementation Plan](#2-functional-requirements--component-implementation-plan)
3. [Physical & Mechanical Limitations](#3-physical--mechanical-limitations)
4. [4-Layer PCB Stackup & Routing Architecture](#4-4-layer-pcb-stackup--routing-architecture)
5. [Manufacturing Design Selections (JLCPCB Low-Cost + ROMER SMT)](#5-manufacturing-design-selections-jlcpcb-low-cost--romer-smt)
6. [Architecture Trade-Off Study: `RP2040` Co-Processor vs. Pin Multiplexer / GPIO Expander](#6-architecture-trade-off-study-rp2040-co-processor-vs-pin-multiplexer--gpio-expander)
7. [Handoff Checklist & Repository File Map](#7-handoff-checklist--repository-file-map)

---

## 1. System Overview & Current Revision (`v3.1`)

The board is a **Raspberry Pi 4B full-size (`85.0 × 56.0 mm`) 4-layer double-sided robotics controller HAT** that combines:

* Wireless motion control (**DC motors**, **NEMA-17 stepper motor**, **4× RC servos**)
* Industrial fieldbus interfaces (**CAN bus with selectable `60 Ω / 120 Ω` termination**, **RS485**, **5V TTL UART**) on compact horizontal **JST-GH 1.25 mm** connectors
* Direct **Raspberry Pi 4B HAT** communication (UART, SPI, I2C, IRQ, Reset) with **no external USB cable**
* **9-DOF IMU**, **3-channel bus voltage/current monitoring**, and **3S LiPo low-battery supervision**
* **Selectable `3.3 V / 5 V`** external I2C and SPI buses
* **Permanent onboard `0.91"` OLED** (soldered directly, not swappable) + **4× RGB status LEDs** + rail power LEDs
* **Dedicated `+12V OUT` and `+5V OUT`** JST-XH power headers
* **Bottom-side THT-free thermal pad zones** so heat-generating power regulators and motor drivers couple directly to an aluminum heatsink/chassis through a silicone thermal pad.

In the current **`v3.1`** baseline (`hardware/little_daisies_dev_board.kicad_pcb`), **93 out of 157 components (`59.2%`)** are sourced directly from **ROMER's existing SMT feeder stock**, with the remaining parts verified in stock at LCSC, Özdisan, DigiKey, Mouser, and BuyDisplay in [`manufacturing/purchase_list.xlsx`](../manufacturing/purchase_list.xlsx).

---

## 2. Functional Requirements & Component Implementation Plan

Every subsystem below is written as **Need → Selected Component(s) → How It Is Implemented → Selection Rationale**.

### 2.1 Motion Control, Wireless & Native USB-C MCU

* **Requirement:** We need Wi-Fi/BLE connectivity, high-speed PWM/stepper motion control, and direct USB-C programming/debugging without wasting board area on an external USB-to-UART bridge chip.
* **Selected Component:** **`ESP32-S3-WROOM-1-N16`** (`U3`, Top side — **ROMER Feeder Stock**).
* **How It Is Implemented:**
  * Directly connects to the USB-C receptacle **`J1`** (`UJ20-C-H-G-SMT-1-P16-TR`, **ROMER stock**) through its **native USB-OTG pins (`GPIO19` = `USB_DN`, `GPIO20` = `USB_DP`)**, protected by **`USBLC6-2SC6`** (`U1`, **ROMER stock**, placed on `B.Cu` directly underneath `J1`) and `BZT52B6V2T-HT` (`D1`, **ROMER stock**) with `5.1 kΩ` CC pull-downs (`R1`, `R2`) for proper USB-C 5V sink negotiation.
  * Tactile switches **`SW1` (RST)** and **`SW2` (BOOT)** (`PTS810-SJS-250`, **ROMER stock**) flank `J1` on the right edge for manual reset and ROM bootloader entry.
  * Drives all actuators directly: Dual DC motor driver (`U6`, 7 pins), NEMA stepper driver (`U13`, 5 pins), 4× RC servo PWM headers (`J2`–`J5`, 4 pins), External SPI (`J11` via `U19`, 4 pins), and high-speed inter-MCU UART (`ESP_RP_TX`/`ESP_RP_RX`, Pins 11–12) to the secondary MCU.
* **Why This Chip:** Already stocked on ROMER's SMT line (`N16` = 16 MB Flash), and its built-in USB peripheral **eliminates `CH340G` + its `12 MHz` crystal + load caps** compared to older `ESP32-WROOM-32E` designs.

### 2.2 Communications, Sensor & Raspberry Pi Bridge Co-Processor (Current Baseline)

* **Requirement:** We need simultaneous real-time handling of CAN, RS485, 5V TTL UART, Raspberry Pi HAT SPI/UART/I2C, IMU, power monitor, OLED display, WS2812B LEDs, and 4× analog expansion ports without running out of GPIOs or hardware UART/SPI blocks on the ESP32-S3.
* **Selected Components:** **`RP2040`** (`U11`, QFN-56, Top) + **`W25Q16JVSSIQ`** (`U12`, SOIC-8 208 mil, 16 Mbit QSPI Flash, Top) + **`12 MHz` 3225 crystal** (`Y2`) + **`SW3` BOOTSEL** button.
* **How It Is Implemented:**
  * `U12` (QSPI Flash) is placed immediately adjacent to `U11`'s QSPI bank (`Pins 51–56`) with `1 kΩ` `R41` + `SW3` on `QSPI_SS` for USB/BOOTSEL flashing, and `10 kΩ` `R40` pull-up.
  * `Y2` (`12 MHz`), `18 pF` load caps (`C32`/`C33`), and `1 kΩ` series damping resistor (`R42`) sit immediately beside `U11` `XIN`/`XOUT` (`Pins 20–21`).
  * Local `100 nF` / `1 µF` decoupling caps (`C34`–`C40`) sit directly underneath `U11` on `B.Cu`.
  * Handles RPi HAT UART0 (`GPIO0/1`), CAN SPI (`GPIO2–6`), RS485 (`GPIO7–9`), 5V TTL UART (`GPIO10–11`), shared I2C (`GPIO12–13`), sensor interrupts/resets (`GPIO14–15`, `GPIO22–24`), RPi HAT SPI0 (`GPIO16–19`), inter-MCU UART (`GPIO20–21`), RGB LEDs (`GPIO25`), and ADC/DAC headers (`GPIO26–29`).
* **Architectural Note:** See **[Section 6](#6-architecture-trade-off-study-rp2040-co-processor-vs-pin-multiplexer--gpio-expander)** for a detailed evaluation of replacing `RP2040` with an I2C GPIO expander / pin multiplexer before finalizing the next revision.

### 2.3 Direct Raspberry Pi 4B HAT Interface (No External USB Cable)

* **Requirement:** When mounted on a Raspberry Pi 4B as a HAT, the Pi must communicate directly with the controller board over the 40-pin header with zero external USB cables.
* **Selected Component:** **`J13`** — Standard `2×20` `2.54 mm` Female Stacking Header (soldered on the **Bottom** side for HAT mounting).
* **How It Is Implemented:**
  * **UART0 (`Pins 8, 10`):** `RPI_TX` / `RPI_RX` → `RP2040` (`GPIO0/1`) for direct serial telemetry/command link.
  * **SPI0 (`Pins 19, 21, 23, 24`):** `RPI_MOSI`, `RPI_MISO`, `RPI_SCLK`, `RPI_CE0` → `RP2040` (`GPIO16–19`) for high-throughput binary transfers.
  * **I2C1 (`Pins 3, 5`):** `SDA` / `SCL` tied into the shared `3.3 V` I2C bus (allows Pi to directly query `BNO055`, `INA3221`, or OLED if desired).
  * **Control (`Pin 11` + Reset lines):** `RPI_IRQ`, `RP_RUN` (Pi can reset `RP2040`), and `RPI_ESP_RST` (Pi can reset `ESP32-S3`).
  * **Power (`Pins 2, 4` `+5V`; `Pins 6, 9, 14, 20, 25, 30, 34, 39` `GND`):** Shared common ground and 5V HAT power bus (verify back-powering diode/power-path rules if powering RPi and HAT simultaneously!).

### 2.4 CAN Bus Communication (with Selectable `60 Ω / 120 Ω` Termination)

* **Requirement:** We need industrial CAN 2.0B communication on this PCB with selectable `60 Ω`, `120 Ω`, or Open termination, broken out on a horizontal 4-pin JST-GH 1.25 mm connector.
* **Selected Components:**
  * **`MCP2515-I/ST`** (`U14`, TSSOP-20) — Standalone SPI-to-CAN 2.0B controller + **`16 MHz` crystal** (`Y3`) + `18 pF` (`C41`, `C42`).
  * **`SN65HVD230DR`** (`U15`, SOIC-8) — 3.3V CAN differential transceiver (avoids 5V level shifting on `CAN_TXD`/`CAN_RXD`).
  * **`SW6`** (2-position SMD DIP switch, `2.54 mm`) + **`R45` (`120 Ω`)** + **`R51` (`120 Ω`)** — Selectable termination network.
  * **`J23`** (`SM04B-GHS-TB`) — Horizontal 4-pin JST-GH 1.25 mm connector (`+5V`, `CANH`, `CANL`, `GND`).
* **How It Is Implemented:**
  * `U14` connects to `RP2040` over SPI (`CAN_SCK`, `CAN_MOSI`, `CAN_MISO`, `CAN_CS`, `CAN_INT`) and drives `U15`'s `TXD`/`RXD` at 3.3 V.
  * `U15` outputs differential `CANH` and `CANL` directly to `J23`.
  * Across `CANH`–`CANL`, `SW6` switches two parallel `120 Ω` resistors (`R45`, `R51`):
    * **Both OFF:** Open (`∞ Ω` — mid-bus node)
    * **DIP 1 ON, DIP 2 OFF:** **`120 Ω`** (standard end-of-bus node)
    * **DIP 1 ON, DIP 2 ON:** **`60 Ω`** (`120 Ω || 120 Ω` — single-node bench test or full bus termination)
* **Note for Option B (Single-MCU):** If `RP2040` is removed and CAN is moved to `ESP32-S3`, the `ESP32-S3` has a built-in TWAI (CAN 2.0B) controller — so `U14` (`MCP2515`), `Y3`, `C41`, `C42`, and `R46` can be deleted completely while keeping `U15` (`SN65HVD230DR`), `SW6`, `R45`/`R51`, and `J23`!

### 2.5 RS485 Communication

* **Requirement:** We need half-duplex industrial RS485 differential serial communication on a horizontal 4-pin JST-GH 1.25 mm connector at lowest practical BOM cost.
* **Selected Components:** **`SP3485EN-L/TR`** (`U16`, SOIC-8) + `120 Ω` termination (`R47`) + `10 kΩ` fail-safe bias resistors (`R54` pull-up on A, `R55` pull-down on B) + **`J24`** (`SM04B-GHS-TB`, horizontal 4-pin JST-GH: `+5V`, `RS485_A`, `RS485_B`, `GND`).
* **How It Is Implemented:**
  * `U16` is powered from `+3V3` and controlled by `RP2040` via `RS485_TX` (`DI`), `RS485_RX` (`RO`), and `RS485_DE` (tied to `DE` + `/RE` for half-duplex direction control).
  * `R47` (`120 Ω`) terminates `A`–`B`, while `R54`/`R55` prevent false start bits when the differential bus is idle.
* **Why This Chip:** `SP3485EN-L/TR` is a 100% pin-compatible, 10 Mbps 3.3V drop-in replacement for `MAX3485ESA+` at **~\$0.25 vs. ~\$10.00** (saving ~\$9.75 per board with identical footprint and performance).

### 2.6 5V TTL Serial Communication

* **Requirement:** We need a 5V-tolerant / 5V-logic UART serial port (for 5V GPS modules, servos, Arduinos, or industrial sensors) on a horizontal 4-pin JST-GH 1.25 mm connector.
* **Selected Components:** **`TXS0102DCUR`** (`U17`, VSSOP-8) + **`J25`** (`SM04B-GHS-TB`, horizontal 4-pin JST-GH: `+5V`, `TTL_TX_5V`, `TTL_RX_5V`, `GND`).
* **How It Is Implemented:**
  * `U17` is an auto-direction bidirectional level translator (`VCCA = +3V3`, `VCCB = +5V`, `OE` pulled high via `R56` `10 kΩ` with `C46`/`C52` `100 nF` decoupling).
  * Translates `TTL_TX`/`TTL_RX` (3.3 V) ↔ `TTL_TX_5V`/`TTL_RX_5V` (5.0 V) cleanly without needing a direction GPIO.

### 2.7 Selectable `3.3 V / 5 V` External I2C and External SPI Buses

* **Requirement:** External sensors and modules connected to the I2C (`J14`) and SPI (`J11`) headers may operate at either `3.3 V` or `5 V`; the user must be able to switch each bus independently.
* **Selected Components:**
  * **External I2C:** **`SW4`** (SPDT slide switch `PCM12`) + **`TXS0102DCUR`** (`U18`, VSSOP-8, Top) + `2 kΩ` pull-ups (`R22`, `R23`) + **`J14`** (`1×4` 2.54 mm header: `GND`, `V_I2C`, `EXT_SCL`, `EXT_SDA`).
  * **External SPI:** **`SW5`** (SPDT slide switch `PCM12`) + **`TXS0104EPWR`** (`U19`, TSSOP-14, Bottom) + **`J11`** (`1×6` 2.54 mm header: `V_SPI`, `GND`, `SCK`, `MOSI`, `MISO`, `CS`).
* **How They Are Implemented:**
  * `SW4` connects `V_I2C` (and `U18`'s `VCCB` + `J14` Pin 2 power) to either **`+3V3`** or **`+5V`**. `U18` translates the internal `3.3 V` `SDA`/`SCL` bus cleanly to `V_I2C` (supports open-drain I2C natively!).
  * `SW5` connects `V_SPI` (and `U19`'s `VCCB` + `J11` Pin 1 power) to either **`+3V3`** or **`+5V`**. `U19` translates `ESP32-S3`'s 4 SPI lines (`EXT_SPI_SCK/MOSI/MISO/CS`) to `V_SPI`.
* **Engineering Caution for Teammate:** `TXS0104E` uses one-shot edge accelerators for push-pull SPI; keep external SPI traces short (`< 10 cm`) and avoid heavy capacitive loads (`> 50 pF`). If very high-speed (`> 20 MHz`) unidirectional SPI is required in a future revision, a directional shifter like `TXU0304` (3-out / 1-in fixed direction) is even more noise-immune than `TXS0104E`.

### 2.8 Dual Brushed DC Motor Driver

* **Requirement:** Drive 2× brushed DC motors directly from the `+12V` / 3S LiPo battery rail with PWM speed and direction control.
* **Selected Components:** **`TB6612FNG`** (`U6`, SSOP-24, Bottom Thermal Pad Zone) + **`J15` (`MOTOR_A`)** & **`J10` (`MOTOR_B`)** 2-pin `2.54 mm` screw terminals.
* **How It Is Implemented:**
  * Powered from `+12V` (`VM`) and `+3V3` (`VCC`) with `C10`/`C12` decoupling and `10 kΩ` `R11` on `MOTOR_STBY`.
  * Controlled by `ESP32-S3` (`PWMA`, `AIN1`, `AIN2`, `MOTOR_STBY`, `BIN1`, `BIN2`, `PWMB`).
  * Placed on **`B.Cu`** inside `THERMAL PAD ZONE (POWER + DC)` for heatsink pad coupling.
* **Why NOT ROMER's `DRV8833RTYR`:** Although ROMER has `DRV8833` in feeder stock, its absolute maximum `VM` is **`10.8 V`** — connecting a 12 V supply or fully charged 3S LiPo (`12.6 V`) would destroy it instantly. `TB6612FNG` is rated up to **`15 V`** (`1.2 A` continuous / `3.2 A` peak per channel).

### 2.9 NEMA Stepper Motor Driver

* **Requirement:** Drive a bipolar NEMA-17 stepper motor silently with microstepping and sensorless stall detection on a 4-pin JST-XH connector.
* **Selected Components:** **`TMC2209-LA-T`** (`U13`, VQFN-28-1EP `5×5 mm`, Bottom `TMC2209 PAD`) + dual **`0.11 Ω` 1206 sense resistors** (`R35`, `R36`) + **`J27`** (`B4B-XH-A` 4-pin JST-XH `2.50 mm`).
* **How It Is Implemented:**
  * Powered by `+12V` (`VS`, bulk `22 µF` `C26` + `100 nF` `C27`) and `+3V3` (`VCC_IO`, `C28`), with internal charge pump (`C31` `100 nF` across `CPO`/`CPI`, `C30` `100 nF` on `VCP`, `C29` `4.7 µF` on `5VOUT`).
  * Controlled by `ESP32-S3`: `STEP`, `DIR`, `STEP_EN` (pulled up by `R33` `10 kΩ` so driver boots safely disabled!), single-wire `STEP_UART`, and `STEP_DIAG` (StallGuard4 interrupt).
  * Exposed bottom thermal pad (`3.7 × 3.7 mm`) sits inside the dedicated **`TMC2209 PAD`** zone on `B.Cu` with `GND` thermal vias.

### 2.10 Permanent Onboard OLED Display & User-Interface LEDs

* **Requirement:** Onboard screen must be **permanently soldered onto the PCB (NOT swappable via pin headers)**, paired with addressable RGB LEDs and dedicated rail power indicators for immediate visual diagnostics.
* **Selected Components:**
  * **`DISP1` — EastRising `ER-OLED0.91-3W`** (bare `0.91"` 128×32 white SSD1306 OLED panel with 15-pin `0.50 mm` FPC tail, soldered directly to custom footprint `esp_custom:OLED_0.91_128x32_15Pin_FPC_Solder`).
  * **`D3`–`D6` — 4× `WS2812B-2020`** (`2.0 × 2.0 mm` addressable RGB LEDs) + `330 Ω` series resistor (`R48`) + `100 nF` (`C47`).
  * **`D7` (Green `+3V3`), `D8` (Red `+5V`), `D9` (Blue `+12V`)** — `0603` LEDs (**ROMER Feeder Stock**) with `1 kΩ` / `2 kΩ` current-limit resistors (`R49`, `R50`, `R52`).
* **How It Is Implemented:**
  * `DISP1` runs its internal SSD1306 charge pump off `+3V3` using flying caps `C53`/`C54` (`1 µF`), decoupling `C55`/`C56`, `VCOMH`/`VCC` `4.7 µF` caps (`C57`/`C58`), `390 kΩ` `IREF` bias (`R58`), and `10 kΩ` reset pull-up (`R57`). Communicates via shared I2C (`0x3C`) + `OLED_RST` (`RP2040` `GPIO15`).
  * `D3`–`D6` are daisy-chained in a horizontal status bar directly beneath the OLED and driven from `RP2040` `GPIO25`.

### 2.11 9-DOF IMU, 3-Channel Power Monitor & Power-Fail Supervisor

* **Requirement:** Onboard orientation sensing (sensor-fused quaternions/Euler angles), real-time voltage/current telemetry on `+12V`, `+5V`, and `+3V3`, plus clean auxiliary rails and 3S LiPo low-voltage cutoff warning.
* **Selected Components:**
  * **`BNO055`** (`U9`, LGA-28, Top) — Bosch 9-DOF absolute orientation IMU on I2C (`0x28`), powered from clean `+3V3_SENS` with `IMU_INT` and `BNO_NRST` to `RP2040`.
  * **`INA3221AIRGVR`** (`U10`, VQFN-16, Bottom) — TI 3-channel I2C (`0x40`) bus voltage/current monitor sensing across **`10 mΩ` 1206 shunts** (`R24` on `+12V`, `R25` on `+5V`, `R26` on `+3V3`), with `BMS_ALERT` to `RP2040`.
  * **`MAX6793TPSD2+T`** (`U8`, TQFN-20, Bottom) — ADI high-voltage (`5–72 V`) dual LDO + power-fail supervisor providing low-noise `+3V3_SENS` & `+5V_AUX`, and monitoring `+12V` via resistor divider `R30` (`100 kΩ`) / `R31` (`15 kΩ`) to assert `PWR_FAIL_N` when 3S LiPo drops below **~9.44 V**.

### 2.12 Main Power Tree & Auxiliary Power Outputs

* **Requirement:** Accept `12 V` / 3S LiPo input on a screw terminal, generate `5 V` (`3 A`) and `3.3 V` (`800 mA`) rails efficiently, and provide dedicated `2-pin` JST-XH `12 V` and `5 V` output connectors.
* **Selected Components:**
  * **`J16`** (2-pin screw terminal) + **`D10`** (`SS34` Schottky protection) + **`C11`** (`10 µF / 50 V` electrolytic) → `+12V_IN` → shunt `R24` → `+12V`.
  * **`LM2596S-5.0`** (`U4`, TO-263-5, Bottom) + **`L1`** (`33 µH / 3 A`, `7.3×7.3×4.5 mm`) + **`D2`** (`SS34` catch diode) + `22 µF` input/output caps (`C19`, `C20`) → `+5V_BUCK` → shunt `R25` → `+5V`.
  * **`AMS1117-3.3`** (`U2`, SOT-223, Bottom — **ROMER Feeder Stock**) + `10 µF` (`C3`, `C4`) + **`FB1`** (`BLM18EG101TN1D` ferrite bead — **ROMER Stock**) → `+3V3_RAW` → shunt `R26` → `+3V3`.
  * **`J28` (`+12V OUT`)** & **`J32` (`+5V OUT`)** — Vertical 2-pin JST-XH `2.50/2.54 mm` headers (`B2B-XH-A`). *(Note: v3.0 had 4× each `J28`–`J31` & `J32`–`J35`; v3.1 compacted to 1× each `J28` & `J32` to free right-edge space for USB-C + buttons. If your build requires 2–4× each, the schematic can easily duplicate `J28`/`J32` onto the spare space near the right/lower edge.)*

---

## 3. Physical & Mechanical Limitations

Your teammate **must preserve** the following hard mechanical constraints when modifying placement or routing:

### 3.1 Board Outline & Raspberry Pi 4B Compatibility
* **Dimensions:** **`85.0 × 56.0 mm`** (`X = 100.0 .. 185.0 mm`, `Y = 50.0 .. 106.0 mm` in KiCad coordinates), **`3.0 mm` corner radii**, **`1.6 mm` PCB thickness**.
* **4× Mounting Holes (`H1`–`H4`):**
  * Exact RPi 4B coordinates: `(103.5, 53.5)`, `(103.5, 102.5)`, `(161.5, 53.5)`, `(161.5, 102.5)` (`58.0 × 49.0 mm` pitch).
  * **Drill Size:** **`3.20 mm` NPTH** (M3 screw clearance; enlarged from standard M2.75 per user requirement).
  * **Electrical Isolation Rule (CRITICAL):** Every mounting hole has a **`r = 2.60 mm` 4-layer keepout circle** (`F.Cu`, `In1.Cu`, `In2.Cu`, `B.Cu`). **NEVER connect `GND`, `+3V3`, `+5V`, or `+12V` to any mounting hole!** Metal standoffs or chassis screws must remain 100% electrically isolated from the board rails.

### 3.2 CSI Camera Ribbon Cutout
* **Milled Slot (`Edge.Cuts`):** Vertical rounded slot **`3.0 mm` wide × `17.0 mm` long** centered at `X = 145.0 mm, Y = 85.5 .. 102.5 mm` aligned to the Raspberry Pi 4B CSI camera connector.
* **Keepout Margin:** Full 4-layer keepout rectangle `X = 142.8 .. 147.2 mm, Y = 84.8 .. 103.2 mm`. Keep all traces, vias, zone fills, components, and bottom silicone thermal pads strictly outside this slot so the camera flex cable passes freely.

### 3.3 Edge & RF Antenna Placement Limitations
* **Left Edge (`ESP32-S3` RF Keepout):** `U3` (`ESP32-S3-WROOM-1-N16`) is placed on the left edge with its PCB antenna pointing **outward**. All 4 copper layers (`F.Cu`, `In1.Cu`, `In2.Cu`, `B.Cu`) **must** remain completely void of copper, tracks, vias, and ground planes underneath the antenna region (otherwise Wi-Fi/BLE range drops by >15 dB).
* **Right Edge (Aligned with RPi 4B USB Hubs):** USB-C (`J1`) is centered at `y = 29.0 mm` from the top edge (`Y = 79.0 mm` in KiCad), flanked by `SW1` (RST) and `SW2` (BOOT), so the USB cable exits on the exact same side as the Raspberry Pi 4B USB/Ethernet ports.
* **Top Edge (`J13` HAT Header + Z-Height Clearance):** `J13` (`2×20` female header) is soldered on the **bottom side** when stacking onto a Raspberry Pi 4B. Use an **~11 mm tall stacking header** so that bottom-side components (`L1` = `4.5 mm` max height, `U4` TO-263 = `4.5 mm`) plus a `1.5–2.0 mm` silicone thermal pad clear the Raspberry Pi's SoC heatsink and PoE pins.
* **Bottom Edge (Aligned Horizontal JST-GH Ports):** `J23` (CAN), `J24` (RS485), and `J25` (5V TTL) sit flush along the bottom edge so mating JST-GH harnesses plug straight in horizontally without colliding with neighboring headers.

### 3.4 Bottom-Side THT-Free Thermal Pad Zones
* Two rectangular silkscreen zones on `B.Cu` — **`THERMAL PAD ZONE (POWER + DC)`** (`U4`, `L1`, `D2`, `U2`, `U10`, `U6`, `U8`, `R24`–`R26`) and **`TMC2209 PAD`** (`U13`, `R35`–`R36`) — are intentionally kept **100% free of through-hole (THT) component pins**.
* **Rule for Teammate:** Never place a THT header/terminal on `F.Cu` whose soldered pins protrude through the bottom side inside either thermal pad box, and keep `L1` height `<= 4.5 mm` so a single flat silicone pad contacts `U4`, `U2`, `U6`, `U8`, `U10`, and `U13` evenly.

### 3.5 Permanent Onboard OLED (`DISP1`) Mechanical Zone
* The bare `ER-OLED0.91-3W` glass panel (~`30 × 11.5 mm`) folds flat over the `0.91 OLED 128x32` silkscreen outline on `F.Cu` and adheres with thin Kapton / 3M VHB tape.
* **Rule for Teammate:** Do **not** place any component inside the OLED glass rectangle on `F.Cu`, and leave the 15-pin `0.50 mm` FPC solder pad bank accessible immediately below the glass outline for manual/hot-bar soldering **after** oven reflow.

---

## 4. 4-Layer PCB Stackup & Routing Architecture

### 4.1 Why 4 Layers (and Not 2 Layers)?
A board combining a `0.40 mm`-pitch QFN-56 (`RP2040`), `0.50 mm`-pitch QFN-28/LGA-28 (`TMC2209`, `BNO055`), a `12 V → 5 V 3 A` switching buck converter (`LM2596S`), high-speed differential pairs (`USB`, `CAN`, `RS485`), and double-sided SMT placement **requires 4 layers** for:
1. **Unbroken Ground Return & EMI Control:** A dedicated `In1.Cu` ground plane directly underneath `F.Cu` (~`0.20 mm` dielectric in JLCPCB's `JLC04161H-7628` stackup) minimizes loop inductance for USB-C, QSPI Flash, `12/16 MHz` crystals, and the buck switching node (`BUCK_SW`).
2. **Low-Impedance Power Delivery & Routing Density:** Dedicated `In2.Cu` `+3V3` plane eliminates voltage droop across `ESP32-S3` Wi-Fi TX bursts (`~500 mA` spikes) while freeing outer layers for dense fanout using economical `0.30 mm` vias.
3. **Minimal Cost Delta at JLCPCB:** For boards `<= 100 × 100 mm`, JLCPCB's standard 4-layer promo tier is only **~\$7 for 5 PCBs** — practically eliminating the cost barrier vs. 2-layer while cutting routing effort and EMI risk dramatically.

### 4.2 Layer-by-Layer Assignment (`JLC04161H-7628`, `1.6 mm` FR-4)

| Layer | Copper Weight | Role & Design Rules |
| :--- | :---: | :--- |
| **`F.Cu` (L1 — Top)** | `1 oz` (35 µm) | **Primary Components & Signal Layer:** `ESP32-S3`, `RP2040`, `W25Q16`, `BNO055`, `MCP2515`, `SN65HVD230`, `SP3485EN`, `TXS0102`, `DISP1` OLED, RGB/Power LEDs, switches, and all connectors. Route critical signals (`USB_DP/DN`, `QSPI`, crystals, `CANH/CANL`, `RS485_A/B`) cleanly on `F.Cu` over the `In1.Cu` ground reference. |
| **`In1.Cu` (L2 — Inner 1)** | `0.5 oz` (17.5 µm) | **Solid `GND` Reference Plane:** Continuous poured `GND` zone (`0.16 mm` clearance, `0.20 mm` thermal relief gap, `0.25 mm` spokes). Keepout voids strictly enforced under `ESP32-S3` antenna, `CSI CAM` slot, and 4× `3.2 mm` mounting holes. Avoid cutting long slots across high-speed return paths. |
| **`In2.Cu` (L3 — Inner 2)** | `0.5 oz` (17.5 µm) | **Solid `+3V3` Power Plane + Power Routing:** Continuous poured `+3V3` zone feeding all digital ICs, plus short inner-layer escapes and high-current `+12V`/`+5V` trunk routes where needed. Same RF/CSI/mounting-hole keepouts. |
| **`B.Cu` (L4 — Bottom)** | `1 oz` (35 µm) | **Thermal Pad Power/Motor Side & Decoupling:** Houses all high-dissipation power and motor ICs (`LM2596S-5`, `L1`, `D2`, `AMS1117-3.3`, `TB6612FNG`, `TMC2209`, `INA3221`, `MAX6793`, shunts `R24`–`R26`/`R35`–`R36`), plus underside decoupling caps (`C34`–`C40` under `RP2040`, `U1` under `J1`, `U19` under `J11`). |
| **`F/B.Mask`, `F/B.Paste`, `F/B.SilkS`, `Edge.Cuts`** | — | Green solder mask, white silkscreen (`0.15 mm` stroke, zero overlap with pads), solder paste stencil openings (`0.12 mm` stencil recommended), and `Edge.Cuts` with `3.0 mm` rounded corners + `17.0 × 3.0 mm` CSI slot. |

---

## 5. Manufacturing Design Selections (JLCPCB Low-Cost + ROMER SMT)

Every single design rule in [`hardware/little_daisies_dev_board.kicad_pro`](../hardware/little_daisies_dev_board.kicad_pro) was selected to avoid **100% of JLCPCB extra engineering fees** while remaining easy to assemble on ROMER's in-house SMT line:

### 5.1 JLCPCB Zero-Surcharge Rules (Must Not Be Violated!)

| Parameter | JLCPCB Free Standard Tier | Enforced Project Rule | Why It Matters for Cost |
| :--- | :---: | :---: | :--- |
| **Board Size** | `<= 100 × 100 mm` | **`85.0 × 56.0 mm`** | Stays in the ~\$7 / 5-pcs 4-layer promo tier |
| **Min Via Drill** | **`>= 0.30 mm`** | **`0.300 mm`** | Drills `< 0.30 mm` (e.g. `0.20 mm` or `0.15 mm`) trigger a **\$20–\$50+ micro-drill surcharge**! |
| **Min Via Pad OD** | `>= 0.45 mm` | **`0.550 mm`** (`0.125 mm` annular ring) | High yield & zero breakout risk |
| **Min Footprint PTH Drill** | **`>= 0.30 mm`** | **`0.300 mm`** | **CRITICAL:** KiCad's default `ESP32-S3-WROOM-1` footprint includes 12 built-in **`0.20 mm`** thermal pad drills — these **MUST remain resized to `0.30 mm` drill / `0.55 mm` pad** or JLCPCB will auto-bill the `0.20 mm` drill surcharge! |
| **Min Trace Width** | `>= 0.09 mm` (4L) / `>= 0.127 mm` safest | **`0.127 mm` (`5 mil`)** *(routed at `0.130 mm`)* | Zero fine-line surcharge; higher fab yield |
| **Min Clearance** | `>= 0.127 mm` (`5 mil`) | **`0.127 mm` (`5 mil`)** *(routed at `>= 0.130 mm`)* | Zero fine-spacing surcharge |
| **Min Hole-to-Hole** | `>= 0.50 mm` | **`0.50 mm`** | Avoids drill wall breakout |
| **Copper-to-Edge** | `>= 0.30 mm` | **`0.30 mm`** *(routed at `>= 0.38 mm`)* | Safe around board edge and CSI milled slot |
| **PCB Color** | Green (fastest/cheapest) | **Green + White Silkscreen** | No color-change surcharge or lead-time delay |
| **Via Covering** | Tented | **Tented** | Free standard option (no epoxy-fill surcharge) |

### 5.2 Surface Finish Selection (`ENIG` vs. `LeadFree HASL`)
* **If keeping `RP2040` (`0.40 mm` pitch QFN-56) + `BNO055` (`0.50 mm` LGA-28) + `DISP1` (`0.50 mm` FPC):** Choose **`ENIG-RoHS`** (~+\$16). Flat gold pads dramatically reduce solder bridging on `0.40 mm` QFN leads during reflow.
* **If migrating to Option B (no `RP2040`, see Section 6):** Minimum pitch relaxes to `0.50 mm` (`TMC2209`, `BNO055`, `TXS0102`, `DISP1`), where **`LeadFree HASL`** becomes much safer if absolute lowest bare-PCB cost is required (though ENIG still gives the cleanest LGA/FPC soldering).

### 5.3 ROMER In-House SMT Assembly & Reflow Order
1. **Use ROMER Feeder Parts First:** Keep exact ROMER MPNs/packages (`ESP32-S3-WROOM-1-N16`, `UJ20-C-H-G-SMT-1-P16-TR`, `USBLC6-2SC6`, `AMS1117-3.3`, `BLM18EG101TN1D`, `BZT52B6V2T-HT`, `PTS810-SJS-250`, `0603` R/G/B LEDs, `0402`/`0603`/`0805` passives). Full list is in Sheet 3 of [`manufacturing/purchase_list.xlsx`](../manufacturing/purchase_list.xlsx).
2. **Order Top + Bottom Stencils (`0.12 mm` stainless steel)** with the bare PCBs from JLCPCB.
3. **Assembly Sequence:**
   * **Step 1:** Paste & reflow **`B.Cu`** first (thermal pad power/motor zone + `U1` + `U19` + decouplers).
   * **Step 2:** Paste & reflow **`F.Cu`** second (**DO NOT place `DISP1` OLED in the reflow oven!**).
   * **Step 3:** Hand-solder / hot-bar bond **`DISP1`** (`ER-OLED0.91-3W`) onto its 15-pin FPC pads (`280–300 °C`), fold glass over silkscreen box, and secure with Kapton/VHB tape.
   * **Step 4:** Hand-solder THT connectors (`J13` on **Bottom**; `J2`–`J11`, `J14`–`J16`, `J27`, `J28`, `J32`, `C11` on **Top**).

---

## 6. Architecture Trade-Off Study: `RP2040` Co-Processor vs. Pin Multiplexer / GPIO Expander

> **Question from Project Owner:** *Right now we are using `RP2040` (`U11`) alongside `ESP32-S3` (`U3`) to solve pin shortage and split tasks. Would integrating a pin multiplexer / GPIO expander instead of `RP2040` be a better option?*

### 6.1 Crucial Engineering Distinction: Multiplexer vs. I2C GPIO Expander

Before comparing architectures, your teammate must distinguish two very different parts that are often both casually called "pin multiplexers":

1. **Analog/Digital Pin Multiplexer (e.g., `CD74HC4067`, `74HC4051`, `74HC4052`):**
   * Connects **1 MCU pin to 1 of N channels at a time** (like a rotary switch). **Unselected channels are disconnected (floating)!**
   * **Verdict:** **CANNOT** be used for motor direction (`AIN1/2`, `BIN1/2`), driver enables (`STBY`, `STEP_EN`), resets (`OLED_RST`, `BNO_NRST`), or interrupts (`IMU_INT`, `PWR_FAIL_N`) because those outputs must hold their logic level continuously!
   * *Where a mux DOES work:* Scanning multiple analog inputs (`ADC_1/2`) or switching between two non-simultaneous UARTs (`74HC4052`).
2. **Latched I2C / SPI GPIO Expander (e.g., TI `TCA9555PWR` / `PCA9555`, Microchip `MCP23017`, `AW9523B`):**
   * Adds **16 true latched digital I/O pins** over the **existing 2-wire I2C bus** (`SDA`/`SCL`) plus **1 open-drain `INT` pin** that aggregates all input interrupts (`IMU_INT`, `BMS_ALERT`, `PWR_FAIL_N`, `STEP_DIAG`, `RPI_IRQ`).
   * Costs **~\$0.35–\$0.70**, comes in easy-to-solder **`TSSOP-24`** (`0.65 mm` pitch) or `QFN-24`, needs **zero firmware**, **zero flash**, and **zero crystal**.

### 6.2 Quantitative Pin Budget: Can `ESP32-S3` Run the Entire Board Without `RP2040`?

Let's count every single signal required on this PCB against **`ESP32-S3-WROOM-1-N16`** (**36 GPIOs total**; subtracting `GPIO19/20` native USB-C and avoiding sensitive boot-strapping loads on `GPIO0/3/45/46` leaves **~30–32 completely safe GPIOs**, **3 hardware UARTs**, **2 general-purpose SPI hosts**, **2 I2C buses**, **1 native CAN/TWAI controller**, **8 LEDC PWM channels**, **RMT**, and **ADC1/ADC2**):

| Signal Group | Signals | Pin Count | Must Be Directly on `ESP32-S3`? | Can Go on `TCA9555` / `MCP23017` I2C Expander? |
| :--- | :--- | :---: | :---: | :---: |
| **Native USB-C** | `USB_DN`, `USB_DP` | 2 | **Yes** (`GPIO19/20`) | No |
| **DC Motors (`TB6612FNG`)** | `PWMA`, `PWMB` (fast PWM) | 2 | **Yes** (LEDC PWM) | No |
| **DC Motors (`TB6612FNG`)** | `AIN1`, `AIN2`, `BIN1`, `BIN2`, `MOTOR_STBY` | 5 | Optional | **YES** (latched outputs!) |
| **NEMA Stepper (`TMC2209`)** | `STEP` (high-freq pulse) | 1 | **Yes** (MCPWM / RMT) | No |
| **NEMA Stepper (`TMC2209`)** | `DIR`, `STEP_EN`, `STEP_DIAG` | 3 | Optional | **YES** (latched I/O + `INT`!) |
| **NEMA Stepper (`TMC2209`)** | `STEP_UART` (config only, 115.2k) | 1 | Soft-UART / RMT or shared UART | No |
| **4× RC Servos (`J2`–`J5`)** | `SERVO_1`..`SERVO_4` (50 Hz PWM) | 4 | **Yes** (LEDC PWM — or I2C `PCA9685`!) | Only via `PCA9685` PWM chip |
| **CAN Bus (`SN65HVD230`)** | `CAN_TXD`, `CAN_RXD` (**Native ESP32-S3 TWAI!**) | **2** *(saves 3 pins + deletes `MCP2515` & `Y3`!)* | **Yes** (Hardware TWAI) | No |
| **RS485 (`SP3485EN`)** | `RS485_TX`, `RS485_RX`, `RS485_DE` | 3 | **Yes** (`UART1` — native RS485 DE mode!) | No |
| **5V TTL Serial (`TXS0102`)** | `TTL_TX`, `TTL_RX` | 2 | **Yes** (`UART2`) | No |
| **RPi HAT Direct Link (`J13`)** | `RPI_TX`, `RPI_RX` (`UART0`) + `RPI_SPI` (4) | 6 | **Yes** (`UART0` + `SPI2`) | No |
| **External SPI (`J11`)** | `EXT_SPI_SCK`, `MOSI`, `MISO`, `CS` | 4 | **Yes** (`SPI3`) | No |
| **Shared I2C Bus** | `SDA`, `SCL` (`BNO055`, `INA3221`, `OLED`, `J14`, `J13`, Expander) | 2 | **Yes** (`I2C0`) | Shared bus! |
| **Slow Control & Alerts** | `OLED_RST`, `BNO_NRST`, `IMU_INT`, `BMS_ALERT`, `PWR_FAIL_N`, `RPI_IRQ` | 6 | Optional | **YES** (6 pins on expander + 1 `EXP_INT` to ESP32-S3!) |
| **RGB Status LEDs (`D3`–`D6`)** | `LED_DATA_RAW` | 1 | **Yes** (RMT) | No |
| **Analog Expansion (`J6`–`J9`)** | `ADC_1`, `ADC_2` (+ `DAC_1/2` PWM or I2C) | 2–4 | **Yes** (`ADC1` pins) | Optional (`ADS1115` / `MCP4728`) |

**Look at the totals for Single-MCU (`ESP32-S3` + `1× TCA9555` 16-bit I2C Expander):**
* **Direct `ESP32-S3` GPIOs required:** `2 (PWM) + 1 (STEP) + 1 (STEP_UART) + 4 (Servos) + 2 (TWAI CAN) + 3 (RS485) + 2 (TTL) + 6 (RPi UART+SPI) + 4 (Ext SPI) + 2 (I2C) + 1 (EXP_INT) + 1 (RGB) + 2 (ADC) =` **`31` GPIOs** (out of 32–34 usable — fits cleanly with **1–3 spare pins**, or **+4 more spare pins** if `RPi` uses UART+I2C without SPI, or if servos move to a `PCA9685`!).
* **Offloaded to `TCA9555` (`16` I/Os):** `5 (TB6612) + 3 (TMC2209) + 6 (Resets/Alerts) =` **`14` pins used** (2 spare GPIOs left over!).

### 6.3 Direct Comparison Matrix: `RP2040` vs. `ESP32-S3 + I2C GPIO Expander`

| Evaluation Criterion | Option A: Dual-MCU (`ESP32-S3` + `RP2040` — Current `v3.1`) | Option B: Single-MCU (`ESP32-S3` + `TCA9555` Expander + Native TWAI CAN) |
| :--- | :--- | :--- |
| **BOM Cost & Part Count** | Higher: adds `RP2040`, `W25Q16`, `Y2`, `SW3`, 10 passives, AND `MCP2515` + `Y3` + 3 passives (**~22 extra parts, +\$6–\$8/board**). | **Much Lower:** deletes ~22 parts (`RP2040`, `W25Q16`, `Y2`, `SW3`, `MCP2515`, `Y3`, caps/resistors) and adds **1× `TCA9555PWR` (~\$0.40)**! |
| **PCB Routing & Manufacturing Difficulty** | **Harder:** `RP2040` is a **`0.40 mm` pitch QFN-56** requiring tight fanout, extra vias, and strongly recommending **ENIG** finish (+\$16 at JLCPCB). | **Much Easier:** Eliminates the ONLY `0.40 mm` pitch IC on the entire board! `TCA9555PWR` is **`0.65 mm` TSSOP-24** — trivial to route, high assembly yield, even compatible with low-cost HASL. |
| **Firmware & Debugging Complexity** | **2× Firmware Stacks:** Must write, flash, version, and debug **two separate MCUs** (ESP-IDF/Arduino on ESP32-S3 + Pico SDK on RP2040) plus a custom inter-MCU UART protocol. | **Single Firmware Stack:** Everything lives in **one ESP-IDF / Arduino / PlatformIO project** flashed over a single USB-C cable (`J1`). |
| **Hardware UART Count** | **Winner (5+ UARTs):** `RP2040` has 2 HW UARTs + 8 PIO state machines (can run 6+ simultaneous UARTs effortlessly) + `ESP32-S3`'s 3 UARTs. | **Tight (3 HW UARTs):** `UART0` (RPi), `UART1` (RS485), `UART2` (5V TTL) consumes all 3 hardware UARTs; `TMC2209` config must use software/RMT UART (acceptable since TMC2209 is only configured at boot/rarely) or an I2C UART bridge (`SC16IS752`) if a 4th continuous UART is needed. |
| **Real-Time Determinism & Jitter** | **Winner:** `RP2040` handles CAN/RS485/RPi SPI/IMU with **zero Wi-Fi/FreeRTOS interrupt jitter**, while `ESP32-S3` focuses on motors + Wi-Fi. | **Good (Dual-Core ESP32-S3):** Pin Wi-Fi/BLE to Core 0 and real-time motion/CAN/RS485 to Core 1 in FreeRTOS; `TMC2209` `STEP` runs via hardware MCPWM/RMT (zero CPU jitter). |
| **DC Motor / Stepper `DIR` Switching Speed** | Instant (`< 100 ns` direct GPIO). | Fast enough for DC/stepper direction (`~50 µs` over `400 kHz` I2C), **except** never put `STEP` or `PWMA/PWMB` on the I2C expander (keep `STEP` and `PWM` directly on `ESP32-S3`!). |
| **Analog DAC (`DAC_1`, `DAC_2`)** | PWM-filtered via `RP2040` PIO/PWM. | Same (PWM-filtered on `ESP32-S3`), or add an I2C DAC (`MCP4725`/`MCP4728`) if true analog voltage output is needed. |

### 6.4 Final Recommendation for Your Teammate

* **Choose Option B (`ESP32-S3` + `TCA9555PWR` I2C GPIO Expander + Native `ESP32-S3` TWAI CAN) IF:**
  * Minimizing **manufacturing cost, soldering risk, PCB routing complexity, and firmware development time** is your top priority.
  * You do **not** need more than 3 simultaneous high-speed continuous UARTs (`RPi`, `RS485`, `5V TTL`; with `TMC2209` configured over soft-UART/RMT).
  * **Key reminder:** Use a **latched I2C GPIO expander (`TCA9555PWR` or `MCP23017`)**, **NOT** an unlatched pin multiplexer (`74HC4067`), and keep all fast/protocol pins (`PWM`, `STEP`, `UART`, `SPI`, `TWAI CAN`, `WS2812B`, `ADC`) directly on `ESP32-S3`!
* **Keep Option A (Current `v3.1` Dual-MCU `ESP32-S3` + `RP2040`) IF:**
  * You want **4+ simultaneous hardware-timed serial/PIO interfaces** (e.g., RPi SPI Slave + RPi UART + RS485 + 5V TTL + continuous TMC2209 UART telemetry + CAN) with complete isolation from ESP32-S3 Wi-Fi/BLE FreeRTOS scheduling.
  * You want to build immediately from the **already-completed `v3.1` schematic, BOM, CPL, and Excel purchase list** without redesigning the schematic.

---

## 7. Handoff Checklist & Repository File Map

### Current `v3.1` Layout Handoff Notes
* **Schematic ↔ PCB Sync:** `in_sync: true` (`0` errors, `0` warnings, `161` footprints = `157` components + `4` NPTH holes).
* **Current `v3.1` PCB State (`ca518cb`):** Reorganized layout with `0` clearance violations and `0` silkscreen overlaps (`462 / 466` connections routed; open in KiCad, press **`B`** to refill `In1.Cu`/`In2.Cu` zones, and complete the final 4 short 2-pad connections: `RS485_DE`, `RS485_RX`, `RS485_TX`, `STEP_VCP`). *(Note: commit `6dfb6a5` contains the earlier `v3.0` layout routed to `0` unconnected items with 4× `+12V` & 4× `+5V` JST-XH outputs if needed as reference.)*

### Key Project Files

| File | Description |
| :--- | :--- |
| [`hardware/little_daisies_dev_board.kicad_pro`](../hardware/little_daisies_dev_board.kicad_pro) | KiCad 10 project with JLCPCB low-cost (`0.30 mm` drill / `5 mil`) DRC rules |
| [`hardware/esp_main_board.kicad_sch`](../hardware/esp_main_board.kicad_sch) | Sheet 1 schematic: ESP32-S3, power tree, USB-C, JST-XH power out, SPI 3V3/5V, TB6612FNG, BNO055, INA3221, MAX6793 |
| [`hardware/rp2040_comms_peripherals.kicad_sch`](../hardware/rp2040_comms_peripherals.kicad_sch) | Sheet 2 schematic: RP2040, Flash, CAN + 60/120Ω DIP, RS485, TTL, TMC2209, permanent OLED FPC, I2C 3V3/5V, RPi HAT |
| [`hardware/little_daisies_dev_board.kicad_pcb`](../hardware/little_daisies_dev_board.kicad_pcb) | 4-layer `85.0 × 56.0 mm` double-sided PCB layout |
| [`manufacturing/purchase_list.xlsx`](../manufacturing/purchase_list.xlsx) | 3-sheet Excel procurement workbook (ROMER stock vs. verified online suppliers) |
| [`manufacturing/README.md`](../manufacturing/README.md) | Step-by-step JLCPCB bare PCB / PCBA ordering and ROMER assembly guide |
| [`docs/SCHEMATIC_WIRING_GUIDE.md`](SCHEMATIC_WIRING_GUIDE.md) | Complete pin-by-pin netlist tables and `SW4`/`SW5`/`SW6` truth tables |
| [`docs/component_specifications.md`](component_specifications.md) | Electrical specifications for all active ICs and connectors |
| [`docs/DATASHEET_LINKS.md`](DATASHEET_LINKS.md) | Direct official datasheet links for every IC and connector |
