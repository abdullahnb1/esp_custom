> **This page describes the old board v3.1. Do not build it and do not order its files.** The current board is [little daisies HAT v4](../hardware/little_daisies_hat/README.md). The pin map and the connectors are different.

# Little Daisies Dual-MCU Robotics HAT v3.1 — Reorganized ROMER Edition (`esp_custom`)

Custom **85.0 × 56.0 mm (full Raspberry Pi 4B form factor) 4-layer double-sided** robotics controller HAT powered by **Dual MCUs (`ESP32-S3-WROOM-1-N16` + `RP2040`)**, optimized for **ROMER's in-house SMT feeder inventory (59.2% of board components already in stock!)** and **JLCPCB's lowest-cost standard 4-layer manufacturing tier (ZERO extra drill/trace surcharges)**.

Designed in **KiCad 10**, validated and synced with [`kicad-tools`](https://github.com/rjwalters/kicad-tools) + [`michpro/kicad-tools`](https://github.com/michpro/kicad-tools) Agent Skill.

### PCB Previews (Top & Bottom Thermal-Pad Side)

| Top Side (`F.Cu` — Left ESP32-S3, Center OLED, Right USB-C + Flanking RST/BOOT, 1× 5V + 1× 12V JST-XH, Aligned Bottom Comms) | Bottom Side (`B.Cu` — THT-Free Thermal Pad Zones: Power, DC & Stepper Drivers) |
| :---: | :---: |
| ![PCB Top Preview](images/pcb_top_3d.png) | ![PCB Bottom Preview](images/pcb_bottom_3d.png) |

---

## v3.1 Architecture & Feature Highlights

* **Full Raspberry Pi 4B Form Factor (`85.0 × 56.0 mm`) with Isolated `3.2 mm` Mounting Holes:**
  * Official RPi 4B board outline (`3.0 mm` rounded corners) and `58.0 × 49.0 mm` mounting hole pitch (`H1`–`H4`).
  * All four mounting holes are **3.2 mm NPTH (non-plated through-hole)** surrounded by `r = 2.6 mm` 4-layer copper keepout zones — **zero GND or PWR connections** to mounting screws/standoffs.
  * Includes the official RPi 4B **17.0 × 3.0 mm milled CSI camera ribbon cutout** (`Edge.Cuts`) with full 4-layer keepout clearance.
* **Dual-MCU Workload Split (`ESP32-S3-WROOM-1-N16` + `RP2040`):**
  * **`ESP32-S3-WROOM-1-N16` (`U3` — ROMER Feeder Stock):** Native USB-C (`GPIO19/20`, eliminating the legacy `CH340G` bridge & 12 MHz crystal!), Wi-Fi/BLE, dual DC motor driver (`TB6612FNG`), NEMA stepper driver (`TMC2209-LA`), 4× RC servo PWM headers (`J2`–`J5`), external SPI bus (`J11`), and inter-MCU UART (`ESP_RP_TX`/`ESP_RP_RX`).
  * **`RP2040` (`U11`) + `W25Q16JVSSIQ` 16 Mbit QSPI Flash (`U12`):** Industrial comms & sensor hub — CAN bus, RS485, 5V TTL serial, direct Raspberry Pi 40-pin HAT bridge (UART0 + SPI0 + I2C1 + IRQ + Reset, zero external USB cable needed), 9-DOF IMU (`BNO055`), 3-channel power monitor (`INA3221`), permanent onboard OLED, 4× WS2812B RGB LEDs, and analog expansion (`J6`–`J9`).
* **Permanent Onboard `0.91"` 128×32 OLED Display (`DISP1` — NOT Swappable):**
  * Bare **EastRising `ER-OLED0.91-3W`** (SSD1306 I2C) glass panel soldered permanently onto a custom **15-pin 0.50 mm pitch FPC direct-solder footprint** (`esp_custom:OLED_0.91_128x32_15Pin_FPC_Solder`) with onboard charge-pump capacitors (`C53`–`C58`) and bias/reset passives (`R57`, `R58`).
* **Selectable `3.3V / 5V` Logic Voltage for BOTH I2C & SPI:**
  * **I2C Voltage Select (`SW4` + `U18` `TXS0102DCUR` → `J14`):** Slide switch `SW4` selects `3.3V` or `5V` for external I2C devices on `J14` (`GND`, `V_I2C`, `EXT_SCL`, `EXT_SDA`).
  * **SPI Voltage Select (`SW5` + `U19` `TXS0104EPWR` → `J11`):** Slide switch `SW5` selects `3.3V` or `5V` for external SPI devices on `J11` (`V_SPI`, `GND`, `SCK`, `MOSI`, `MISO`, `CS`).
* **Dedicated Power Distribution Outputs (2× JST-XH 2.50/2.54 mm 2-Pin):**
  * **1× `+12V OUT` (`J28`)** and **1× `+5V OUT` (`J32`)** vertical 2-pin JST-XH headers (`B2B-XH-A`) in the lower-right corner for powering peripheral boards, cameras, LIDARs, or fans directly from the HAT.
* **Ergonomic Reorganized Edge Layout:**
  * **Right Edge (Aligned with Raspberry Pi 4B USB Hubs):** USB-C (`J1`, centered at `y = 29.0 mm` aligned with the RPi USB 3.0 hub) flanked by **`SW1` (RST)** on one side and **`SW2` (BOOT)** on the other, preserving the native ESP32-S3 USB-C + `USBLC6-2SC6` (`U1`) connection style.
  * **Left Edge:** `ESP32-S3-WROOM-1-N16` (`U3`) with outward-facing PCB antenna and dedicated 4-layer antenna keepout zone, above the `12V_IN` (`J16`) and DC motor (`J15`, `J10`) screw terminals.
  * **Bottom Edge (`F.Cu`, Aligned in One Line):** Horizontal JST-GH 4-pin industrial communication ports — **`J23` (CAN)**, **`J24` (RS485)**, and **`J25` (5V TTL)** — evenly spaced along the bottom edge.
* **Industrial Serial Ports (Horizontal JST-GH 1.25 mm) with Selectable CAN `60 Ω / 120 Ω` Termination:**
  * **CAN Bus (`J23`):** `MCP2515-I/ST` (`U14`) + `SN65HVD230DR` (`U15`) + **2-position SMD DIP switch `SW6`** with dual `120 Ω` resistors (`R45`, `R51`):
    * **DIP 1 ON, DIP 2 OFF:** `120 Ω` standard end-node termination
    * **DIP 1 ON, DIP 2 ON:** **`60 Ω`** (`120 Ω || 120 Ω`) dual/split-bus termination
    * **Both OFF:** Open (mid-bus node, no termination)
  * **RS485 (`J24`):** Cost-optimized pin-compatible **`SP3485EN-L/TR`** (`U16`, \$0.25 vs \$10 MAX3485!) with `120 Ω` termination & fail-safe biasing.
  * **5V TTL UART (`J25`):** `TXS0102DCUR` (`U17`) bidirectional 3.3V ↔ 5V auto-direction UART shifter.
* **ROMER Feeder Stock Reuse & Online-Verified Excel Purchase List:**
  * **93 / 157 components (`59.2%`)** come directly from ROMER's existing SMT feeder inventory (`ESP32-S3-WROOM-1-N16`, `UJ20-C-H-G-SMT-1-P16-TR` USB-C, `USBLC6-2SC6`, `AMS1117-3.3`, `BLM18EG101TN1D`, `BZT52B6V2T-HT`, `PTS810-SJS-250`, `0603` Red/Green/Blue LEDs, and exact `0402`/`0603`/`0805` passives).
  * Complete styled 3-sheet Excel procurement workbook at **[`manufacturing/purchase_list.xlsx`](../manufacturing/purchase_list.xlsx)** with real-time verified supplier links, MPNs, LCSC/Özdisan/DigiKey/Mouser/BuyDisplay stock & unit pricing.
* **JLCPCB Lowest-Cost Standard 4-Layer Design Criteria (ZERO Extra Surcharges):**
  * Board size `85.0 × 56.0 mm` (`<= 100 × 100 mm` promo tier).
  * **Minimum via drill & pad drill `>= 0.300 mm`** (0.30 mm drill / 0.55 mm OD everywhere — **ZERO micro-drill fee!**; even `ESP32-S3-WROOM-1` built-in thermal vias are resized to `0.30 mm`).
  * **Minimum trace width & copper clearance `>= 0.130 mm`** (`> 0.127 mm / 5 mil` standard 4-layer capability — **ZERO fine-trace fee!**).

---

## Key Hardware Subsystems

| Subsystem | Component | RefDes | Side | Source | Key Details |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Motion / Wi-Fi MCU** | Espressif **ESP32-S3-WROOM-1-N16** | `U3` | Top | **ROMER** | Native USB-C, Wi-Fi/BLE, DC motors, TMC2209, 4× servos, Ext SPI |
| **Comms / Sensor MCU** | Raspberry Pi **RP2040** + **W25Q16JVSSIQ** | `U11`, `U12` | Top | Purchase | Dual M0+, 16 Mbit QSPI Flash, 12 MHz XTAL, `SW3` BOOTSEL |
| **Permanent Onboard OLED** | EastRising **ER-OLED0.91-3W** (SSD1306) | `DISP1` | Top | Purchase | Direct-solder 15-pin 0.50 mm FPC (NOT swappable), I2C `0x3C` |
| **Status & Power LEDs** | 4× **WS2812B-2020** + **0603 G/R/B LEDs** | `D3`–`D9` | Top | Mix | RGB bar (`RP2040` driven) + `+3V3` (G), `+5V` (R), `+12V` (B) |
| **NEMA Stepper Driver** | ADI/Trinamic **TMC2209-LA-T** (QFN-28) | `U13`, `J27` | Bot / Top | Purchase | Silent 2A RMS Step/Dir/UART/StallGuard, 4-pin JST-XH NEMA |
| **Dual DC Motor Driver** | Toshiba **TB6612FNG** (SSOP-24) | `U6`, `J10`, `J15` | Bot / Top | Purchase | Dual H-bridge (`+12V` VM, 15V rated; ROMER DRV8833 max 10.8V) |
| **CAN-to-Serial + 60/120Ω** | **MCP2515-I/ST** + **SN65HVD230DR** + **SW6** | `U14`, `U15`, `SW6`, `J23` | Top | Purchase | 2-pos DIP selects `120 Ω` / `60 Ω` / Open; JST-GH 4P horiz |
| **RS485-to-Serial** | MaxLinear **SP3485EN-L/TR** (SOIC-8) | `U16`, `J24` | Top | Purchase | Pin-compatible MAX3485 drop-in (\$0.25), JST-GH 4P horiz |
| **5V TTL Serial** | TI **TXS0102DCUR** (VSSOP-8) | `U17`, `J25` | Top | Purchase | Bidirectional 3.3V ↔ 5V UART shifter, JST-GH 4P horiz |
| **3.3V/5V Selectable I2C** | **SW4** + TI **TXS0102DCUR** → `J14` | `SW4`, `U18`, `J14` | Top | Purchase | Slide switch selects `3.3V` or `5V` external I2C bus |
| **3.3V/5V Selectable SPI** | **SW5** + TI **TXS0104EPWR** → `J11` | `SW5`, `U19`, `J11` | Top / Bot | Purchase | Slide switch selects `3.3V` or `5V` external SPI bus |
| **Power Outputs (2×)** | 1× **+12V OUT** + 1× **+5V OUT** (`B2B-XH-A`) | `J28`, `J32` | Top | Purchase | 2× JST-XH 2.50/2.54 mm 2-pin headers |
| **9-DOF IMU** | Bosch **BNO055** (LGA-28) | `U9` | Top | Purchase | 9-axis sensor fusion on I2C (`0x28`), `IMU_INT`, `BNO_NRST` |
| **3-Ch Power Monitor** | TI **INA3221AIRGVR** (VQFN-16) | `U10` | Bot | Purchase | I2C (`0x40`), monitors `+12V`/`+5V`/`+3V3` via 10 mΩ shunts |
| **HV Dual LDO & Supv.** | ADI **MAX6793TPSD2+T** (TQFN-20) | `U8` | Bot | Purchase | Clean `+3V3_SENS` & `+5V_AUX`, ~9.44 V 3S PFI (`PWR_FAIL_N`) |
| **5V Buck & 3.3V LDO** | TI **LM2596S-5.0** + **AMS1117-3.3** | `U4`, `U2` | Bot | Mix | 12V→5V 3A buck (`U4`) + ROMER `AMS1117-3.3` (`U2`) |
| **USB-C + ESD** | **UJ20-C-H-G-SMT-1-P16-TR** + **USBLC6-2SC6** | `J1`, `U1` | Top / Bot | **ROMER** | Direct ESP32-S3 native USB-C (`SW1` RST, `SW2` BOOT) |
| **RPi 40-Pin HAT + CSI** | **2×20 HAT Header** + **17×3 mm CSI Slot** | `J13`, `H1`–`H4` | Top | Purchase | Direct UART0/SPI0/I2C1/IRQ/Reset + isolated `3.2 mm` NPTH holes |

---

## Verification Summary (KiCad 10 + `kicad-tools` + Freerouting 2.6.0)

* **Schematic ↔ PCB Sync (`kct validate --sync`):** `in_sync: true` — **0 errors, 0 warnings** (`161` footprints = `157` components + `4` NPTH mounting holes, `180` nets).
* **4-Layer Routing & Silkscreen Audit:**
  * **Routed:** `2,718` trace segments, `403` vias, **`0` clearance violations** (`462 / 466` connections routed; open in KiCad to refill `In1.Cu`/`In2.Cu` zones with `B` and finish the final 4 short 2-pad nets `RS485_DE`, `RS485_RX`, `RS485_TX`, `STEP_VCP`).
  * **Silkscreen:** `110` Top (`F.SilkS`) + `67` Bottom (`B.SilkS`) labels — **`0` text-on-text overlaps**, **`0` silkscreen-on-pad overlaps**.
* **JLCPCB Low-Cost Standard 4-Layer Audit:**
  * **Min via drill:** **`0.300 mm`** (`>= 0.300 mm`, ZERO surcharge)
  * **Min via pad OD:** **`0.550 mm`** (`>= 0.450 mm`)
  * **Min footprint drill:** **`0.300 mm`** (`>= 0.300 mm`, ZERO surcharge)
  * **Min track width & clearance:** **`0.130 mm`** (`> 0.127 mm / 5 mil`, ZERO surcharge)
  * **Board dimensions:** **`85.0 × 56.0 mm`** (`<= 100 × 100 mm` promo tier)

---

## Repository Structure

```text
esp_custom/
├── .agents/skills/kicad-tools/             # Integrated kicad-tools Agent Skill (michpro/kicad-tools)
├── hardware/                               # KiCad 10 project, 2-sheet schematics, 4-layer PCB & custom libs
│   ├── little_daisies_dev_board.kicad_pro  # JLCPCB low-cost 0.30mm drill / 5-mil design rules
│   ├── little_daisies_dev_board.kicad_sch  # Root sheet
│   ├── esp_main_board.kicad_sch            # Sheet 1: ESP32-S3, power tree, 1x 12V + 1x 5V JST-XH out, SPI 3V3/5V, TB6612, BNO055, INA3221
│   ├── rp2040_comms_peripherals.kicad_sch  # Sheet 2: RP2040, Flash, CAN+60/120R DIP, RS485, TTL, TMC2209, OLED FPC, I2C 3V3/5V, RPi HAT
│   ├── little_daisies_dev_board.kicad_pcb  # 85x56mm 4-layer reorganized PCB (0 clearance violations, 0 silkscreen overlaps)
│   ├── sym-lib-table & fp-lib-table
│   └── libs/
│       ├── esp_custom.kicad_sym            # Self-contained v3 schematic symbols
│       └── esp_custom.pretty/              # Custom OLED_0.91_128x32_15Pin_FPC_Solder footprint
├── manufacturing/                          # JLCPCB fabrication + ROMER SMT procurement package
│   ├── README.md                           # Step-by-step JLCPCB low-cost ordering & ROMER assembly guide
│   ├── purchase_list.xlsx                  # 3-sheet Excel Purchase List (ROMER stock vs Online Suppliers)
│   ├── gerbers/                            # 4-layer Gerber X2 + Excellon drill + drill map
│   ├── gerbers_jlcpcb.zip                  # Ready-to-upload JLCPCB Gerber archive
│   ├── bom_jlcpcb.csv                      # Grouped BOM (71 lines, 157 components)
│   └── cpl_jlcpcb.csv                      # Both-sides CPL (92 Top + 65 Bottom = 157 components)
├── docs/
│   ├── PCB_DESIGN_HANDOFF_SPEC.md          # Complete hardware handoff spec: component rationale, physical limits, 4L stackup, DFM & RP2040 vs Expander trade-off
│   ├── SCHEMATIC_WIRING_GUIDE.md           # Complete v3.1 pinouts, DIP/switch truth tables & connector pin maps
│   ├── component_specifications.md         # Technical specs for all ICs, OLED FPC & connectors
│   ├── DATASHEET_LINKS.md                  # Official manufacturer datasheet & supplier links
│   └── images/
│       ├── pcb_top_3d.png                  # High-res 2000x1400 Top PCB preview
│       └── pcb_bottom_3d.png               # High-res 2000x1400 Bottom PCB preview (Thermal Pad Zones)
└── README.md
```
