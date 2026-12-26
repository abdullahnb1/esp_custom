> **This page describes the old board v3.1. Do not build it and do not order its files.** The current board is [little daisies HAT v4](../hardware/little_daisies_hat/README.md). The pin map and the connectors are different.

# Little Daisies Dual-MCU Robotics HAT v3 — Component Specifications

Detailed specifications for all active ICs, display, power rails, and connectors in **v3 (ROMER Edition)**. For full supplier stock, MPNs, and pricing, see [`../manufacturing/purchase_list.xlsx`](../manufacturing/purchase_list.xlsx).

---

## 1. Microcontrollers & Memory

* **`U3` — Espressif `ESP32-S3-WROOM-1-N16` *(ROMER Feeder Stock)*:**
  * Dual-core Xtensa LX7 (240 MHz), 16 MB Flash, Wi-Fi 802.11 b/g/n + Bluetooth 5 (LE), integrated **native USB-OTG (`GPIO19/20`)** eliminating external USB-UART bridge ICs.
  * Thermal pad built-in drill vias resized to `0.30 mm` drill / `0.55 mm` pad for JLCPCB zero-surcharge 4-layer fabrication.
* **`U11` — Raspberry Pi `RP2040` (QFN-56, `7×7 mm`, `0.40 mm` pitch):**
  * Dual ARM Cortex-M0+ up to 133 MHz, 264 KB SRAM, 8× PIO state machines, 2× UART, 2× SPI, 2× I2C, 4× 12-bit ADC.
* **`U12` — Winbond `W25Q16JVSSIQ` (SOIC-8 208 mil):**
  * 16 Mbit (2 MB) QSPI NOR Flash for `RP2040` firmware storage.

## 2. Permanent Onboard Display & Indicators

* **`DISP1` — EastRising `ER-OLED0.91-3W` (0.91" 128×32 White SSD1306 Bare OLED Panel):**
  * Permanently soldered onto `esp_custom:OLED_0.91_128x32_15Pin_FPC_Solder` (`0.50 mm` pitch FPC pads, NOT swappable).
  * Internal charge pump powered from `+3V3` via `1 µF` flying capacitors (`C53`, `C54`), `4.7 µF` `VCC`/`VCOMH` bulk caps (`C57`, `C58`), `390 kΩ` `IREF` bias (`R58`), and `10 kΩ` reset pull-up (`R57`). I2C address `0x3C`.
* **`D3`–`D6` — Worldsemi `WS2812B-2020` (4× Addressable RGB LEDs):**
  * Compact `2.0 × 2.0 mm` 5V addressable status bar driven from `RP2040` `GPIO25` through `330 Ω` series resistor (`R48`).
* **`D7`–`D9` — `0603` Power Indicator LEDs *(ROMER Feeder Stock)*:**
  * `D7` Green (`+3V3`), `D8` Red (`+5V`), `D9` Blue (`+12V`).

## 3. Motor Drivers (Bottom `B.Cu` Thermal Pad Zones)

* **`U13` — ADI / Trinamic `TMC2209-LA-T` (VQFN-28-1EP, `5×5 mm`):**
  * Up to `2.0 A RMS` (`2.8 A peak`) stepper driver, 256 microsteps, StealthChop2 silent drive, StallGuard4 sensorless homing (`STEP_DIAG`), single-wire UART (`STEP_UART`), `0.11 Ω` 1206 sense resistors (`R35`, `R36`). Drives 4-pin JST-XH `J27`.
* **`U6` — Toshiba `TB6612FNG` (SSOP-24):**
  * Dual H-bridge DC motor driver, `VM` up to `15 V` (`1.2 A` continuous / `3.2 A` peak per channel). Selected over ROMER's `DRV8833` (`10.8 V max`) for safe 12V / 3S LiPo operation.

## 4. Industrial Communications & Selectable Voltage Shifters

* **`U14` — Microchip `MCP2515-I/ST` (TSSOP-20) + `U15` — TI `SN65HVD230DR` (SOIC-8):**
  * CAN 2.0B controller (`16 MHz` crystal `Y3`) + 3.3V CAN transceiver feeding horizontal JST-GH `J23`.
  * **`SW6` (2-pos SMD DIP)** switches `R45` (`120 Ω`) and `R51` (`120 Ω`) in parallel to select **`120 Ω`**, **`60 Ω`**, or **Open** bus termination.
* **`U16` — MaxLinear `SP3485EN-L/TR` (SOIC-8):**
  * 3.3V half-duplex RS485 transceiver (up to 10 Mbps, pin-compatible drop-in for `MAX3485` at ~1/40th the cost!) with `120 Ω` termination (`R47`) and fail-safe biasing (`R54`/`R55`), feeding horizontal JST-GH `J24`.
* **`U17` & `U18` — TI `TXS0102DCUR` (VSSOP-8):**
  * `U17`: Auto-direction 3.3V ↔ 5V TTL UART shifter for horizontal JST-GH `J25`.
  * `U18`: Auto-direction 3.3V ↔ `V_I2C` (`3.3V` or `5V` selected via `SW4`) I2C level shifter for external I2C header `J14`.
* **`U19` — TI `TXS0104EPWR` (TSSOP-14):**
  * 4-channel auto-direction 3.3V ↔ `V_SPI` (`3.3V` or `5V` selected via `SW5`) SPI level shifter for external SPI header `J11`.

## 5. Power Tree & Sensors (Bottom `B.Cu` Thermal Zone + Top IMU)

* **`U4` — TI `LM2596S-5.0` (TO-263-5):** 12V → 5V `3 A` buck regulator (`L1` 33 µH, `D2` SS34 Schottky) powering the `+5V` rail and `4× +5V OUT` (`J32`–`J35`).
* **`U2` — `AMS1117-3.3` *(ROMER Feeder Stock)* (SOT-223):** 5V → 3.3V `800 mA` main logic LDO.
* **`U8` — ADI `MAX6793TPSD2+T` (TQFN-20):** High-voltage (`5–72 V`) dual LDO + power-fail supervisor providing low-noise `+3V3_SENS`, `+5V_AUX`, and ~`9.44 V` 3S LiPo low-battery `PWR_FAIL_N` interrupt.
* **`U10` — TI `INA3221AIRGVR` (VQFN-16):** 3-channel I2C (`0x40`) bus voltage & current monitor across `10 mΩ` 1206 shunts (`R24` `+12V`, `R25` `+5V`, `R26` `+3V3`).
* **`U9` — Bosch `BNO055` (LGA-28):** 9-DOF absolute orientation IMU (`0x28`) with integrated ARM Cortex-M0 sensor fusion.
* **Power Distribution Headers (`J28`–`J35`):** 8× JST-XH 2-pin (`B2B-XH-A`, 2.50/2.54 mm pitch) — `J28`–`J31` (`+12V OUT`) and `J32`–`J35` (`+5V OUT`).
