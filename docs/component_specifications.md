# Component Selection and Technical Specifications (v2)

Technical specifications for all primary ICs, power regulators, motor drivers, communication transceivers, and UI components on the **Little Daisies Dual-MCU Robotics HAT v2 (`esp_custom`)**.

---

## 1. Dual Microcontrollers (`U3`, `U11`, `U12`)
* **Motion & Wireless MCU (`U3`): Espressif `ESP32-WROOM-32E`** (`F.Cu`)
  * Dual-core Xtensa LX6, 2.4 GHz Wi-Fi + Bluetooth/BLE, dedicated PCB antenna keepout zone on all 4 layers.
  * Dedicated to real-time motor control (`TB6612FNG` DC motors, `TMC2209-LA` stepper, 4× RC servos) and USB-C programming (`CH340G`).
* **Comms, Sensor & UI MCU (`U11`): Raspberry Pi `RP2040`** (`QFN-56-1EP_7x7mm_P0.4mm`, `F.Cu`)
  * Dual-core ARM Cortex-M0+ (133 MHz), 264 KB SRAM, 2× UART, 2× SPI, 2× I2C, 8× PIO state machines, 12 MHz crystal (`Y2`), internal 1.1V LDO (`RP_1V1`), tactile `BOOTSEL` switch (`SW3`).
  * **External QSPI Flash (`U12`): Winbond `W25Q16JVSS`** (`SOIC-8`, 16 Mbit / 2 MB, `F.Cu`).

---

## 2. NEMA Stepper & Dual DC Motor Drivers (`U13`, `U6` — Bottom Thermal Pad Zone)
* **NEMA Stepper Motor Driver (`U13`): Trinamic `TMC2209-LA`** (`QFN-28-1EP_5x5mm_P0.5mm`, `B.Cu`)
  * Up to 2.0 A RMS (2.8 A peak), 4.75 V – 29 V (`+12V` VM), 256 microstepping interpolation, StealthChop2 silent operation, SpreadCycle, StallGuard4 (`STEP_DIAG` → ESP32 GPIO22), single-wire UART (`STEP_UART` → ESP32 GPIO21).
  * `STEP` (ESP32 GPIO18), `DIR` (ESP32 GPIO19), `STEP_EN` (ESP32 GPIO23), dual `0.11 Ω` sense resistors (`BRA`/`BRB`), charge-pump caps (`CPO`/`CPI`/`VCP`), `5VOUT` bypass, and 4-pin **JST XH 2.50 mm** output (`J27`).
* **Dual DC Motor Driver (`U6`): Toshiba `TB6612FNG`** (`SSOP-24`, `B.Cu`)
  * Dual H-bridge (`+12V` VM), 1.2 A continuous / 3.2 A peak per channel, driving `J15` (Motor A) and `J10` (Motor B), with ESP32-controlled `MOTOR_STBY` (GPIO5).

---

## 3. Industrial Serial Converters with Horizontal JST GH 1.25 mm Connectors (`U14`–`U17`, `J23`–`J25`)
* **CAN-to-Serial (`U14`, `U15`, `J23`, `F.Cu`):**
  * **Controller (`U14`): Microchip `MCP2515-I/ST`** (`TSSOP-20`) — CAN 2.0B controller on `RP2040` SPI0 (`CAN_SCK/MOSI/MISO/CS/INT`) with external 8 MHz crystal (`Y3`).
  * **Transceiver (`U15`): TI `SN65HVD230`** (`SOIC-8`) — 3.3V CAN bus transceiver with `120 Ω` bus termination.
  * **Connector (`J23`):** JST GH 4-pin horizontal SMD (`SM04B-GHS-TB`, 1.25 mm pitch) — `+5V`, `CANH`, `CANL`, `GND`.
* **RS485-to-Serial (`U16`, `J24`, `F.Cu`):**
  * **Transceiver (`U16`): Maxim/ADI `MAX3485`** (`SOIC-8`) — 3.3V low-power 10 Mbps half-duplex RS485 transceiver on `RP2040` UART1 (`RS485_TX/RX/DE`), `120 Ω` termination and fail-safe biasing resistors.
  * **Connector (`J24`):** JST GH 4-pin horizontal SMD (`SM04B-GHS-TB`, 1.25 mm pitch) — `+5V`, `RS485_A`, `RS485_B`, `GND`.
* **TTL-to-Serial (`U17`, `J25`, `F.Cu`):**
  * **Level Shifter (`U17`): TI `TXS0102DCU`** (`VSSOP-8`) — 2-bit auto-direction 3.3V ↔ 5V bidirectional voltage translator on `RP2040` (`TTL_TX`/`TTL_RX`).
  * **Connector (`J25`):** JST GH 4-pin horizontal SMD (`SM04B-GHS-TB`, 1.25 mm pitch) — `+5V`, `TTL_TX_5V`, `TTL_RX_5V`, `GND`.

---

## 4. Onboard User Interface (`J26`, `D3`–`D8`, `SW1`–`SW3`)
* **Onboard OLED Socket (`J26`, `F.Cu`):** 1×4 2.54 mm female header (`GND`, `+3V3`, `SCL`, `SDA`) for standard 0.91" 128×32 SSD1306 I2C OLED modules.
* **RGB Status Bar (`D3`–`D6`, `F.Cu`):** 4× `WS2812B-2020` addressable RGB LEDs arranged horizontally at `3.1 mm` pitch directly under the OLED, driven by `RP2040` GPIO25 through a 330 Ω series resistor (`R48`).
* **Power Indicators (`D7`, `D8`, `F.Cu`):** Dedicated `+3V3` green SMD LED (`D7`) and `+5V` amber SMD LED (`D8`).
* **Buttons (`SW1`–`SW3`, `F.Cu`):** SMD tactile `ESP RST` (`SW1`), `ESP BOOT` (`SW2`), and `RP2040 BOOTSEL` (`SW3`).

---

## 5. Sensors, Power Architecture & Bottom Thermal-Pad Zone (`U8`–`U10`, `U4`, `U2`)
* **9-DOF IMU (`U9`): Bosch `BNO055`** (`LGA-28`, `F.Cu`) — I2C address `0x28`, powered by isolated `+3V3_SENS`, `IMU_INT` → `RP2040` GPIO14, `BNO_NRST` supervised by `U8`.
* **3-Channel Power Monitor (`U10`): TI `INA3221`** (`VQFN-16`, `B.Cu`) — I2C address `0x40`, monitors `+12V` (`R24`), `+5V` (`R25`), and `+3V3` (`R26`) via 10 mΩ 1206 shunts (`B.Cu`); `BMS_ALERT` → `RP2040` GPIO15.
* **HV Dual LDO & Supervisor (`U8`): ADI `MAX6793TPSD2+T`** (`TQFN-20`, `B.Cu`) — 5–72 V input (`+12V`), clean `+3V3_SENS` (150 mA) & `+5V_AUX` (150 mA), 3S low-battery PFI (~9.44 V) → `PWR_FAIL_N` (`RP2040` GPIO23).
* **5V Buck (`U4`, `LM2596S-5`, TO-263-5, `B.Cu`) & 3.3V LDO (`U2`, `AMS1117-3.3`, SOT-223, `B.Cu`):** Main 12V→5V (3 A) buck (`L1` 33 µH, `D2` SS34) and 5V→3.3V (800 mA) LDO positioned in the `B.Cu` thermal-pad zone for direct heatsink contact.
* **Raspberry Pi 40-Pin HAT (`J13`) + CSI Camera Slot:** Direct UART0, SPI0, I2C1, IRQ, and dual-MCU Reset lines, plus a milled **17.0 × 3.0 mm** rounded CSI ribbon pass-through cutout (`Edge.Cuts`) clear of all copper and components.
