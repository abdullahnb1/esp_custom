# JLCPCB Ordering & Assembly Guide (`esp_custom` v2)

Step-by-step instructions to order the **Little Daisies Dual-MCU Robotics HAT v2** (`56 × 65 mm`, 4-layer, double-sided SMD + THT) from **JLCPCB**.

---

## 1. Files in This Directory

| File / Folder | Purpose on JLCPCB |
| :--- | :--- |
| [`gerbers_jlcpcb.zip`](gerbers_jlcpcb.zip) | **Upload in Step 1 (PCB Fabrication):** Complete 4-layer Gerber X2 set (`F.Cu`, `In1.Cu`, `In2.Cu`, `B.Cu`, `F/B.Mask`, `F/B.Paste`, `F/B.Silkscreen`, `Edge.Cuts` with CSI camera cutout) + Excellon drill (`.drl`) & drill map. |
| [`bom_jlcpcb.csv`](bom_jlcpcb.csv) | **Upload in Step 2 (PCBA BOM):** Grouped Bill of Materials (`61` unique part lines, `138` total components, with `Comment`, `Designator`, `Footprint`, `Quantity`, and `Sides`). |
| [`cpl_jlcpcb.csv`](cpl_jlcpcb.csv) | **Upload in Step 2 (PCBA CPL):** Pick-and-place centroid file formatted with JLCPCB headers (`Designator`, `Mid X`, `Mid Y`, `Layer`, `Rotation`) covering **both sides** (`100` Top + `38` Bottom). |
| [`gerbers/`](gerbers/) | Uncompressed individual Gerber and drill files (for inspection in KiCad Gerber Viewer or online viewers). |

> **Visual Reference:** Keep [`../docs/images/pcb_top_3d.png`](../docs/images/pcb_top_3d.png) and [`../docs/images/pcb_bottom_3d.png`](../docs/images/pcb_bottom_3d.png) open during JLCPCB's 3D Component Placement Preview to double-check every IC pin-1 orientation and connector facing direction.

---

## 2. Step-by-Step JLCPCB Order Process

### Step 1 — Upload Gerbers & Configure PCB Fabrication

1. Go to [https://cart.jlcpcb.com/quote](https://cart.jlcpcb.com/quote) and click **Add Gerber file**.
2. Upload **`gerbers_jlcpcb.zip`**.
3. Wait for the Gerber preview to load and verify:
   * Board dimensions auto-detect as **~56.0 × 65.0 mm** (`4 Layers`).
   * The rounded **17.0 × 3.0 mm CSI camera cutout slot** is visible on the left-lower region of the board outline.
   * The 4× Raspberry Pi HAT corner mounting holes (`M2.75`) are visible.
4. Select the following **PCB Fabrication Options**:

| Setting | Recommended Value | Why |
| :--- | :--- | :--- |
| **Base Material** | `FR-4` | Standard rigid PCB |
| **Layers** | `4` | `F.Cu` / `In1.Cu (GND)` / `In2.Cu (+3V3)` / `B.Cu` |
| **PCB Thickness** | `1.6 mm` | Standard HAT thickness |
| **PCB Color** | `Green` (or any color) | Green has fastest lead time & lowest cost |
| **Silkscreen** | `White` | High contrast for `THERMAL PAD ZONE` & port labels |
| **Surface Finish** | **`ENIG-RoHS`** *(Strongly Recommended)* | Flat gold finish is critical for fine-pitch QFN-56 (`RP2040`, 0.4 mm pitch), LGA-28 (`BNO055`), QFN-28 (`TMC2209`), TQFN-20 (`MAX6793`), and VQFN-16 (`INA3221`). Avoid HASL for 0.4 mm pitch QFNs. |
| **Outer Copper Weight** | `1 oz` | Standard (`0.5 oz` inner layers — `JLC04161H-7628` or `JLC04161H-3313`) |
| **Min Via Hole Size / Diameter** | **`0.15 mm`** *(auto-detected or select 0.15 mm capability)* | Board uses `0.15 mm` drill / `0.35 mm` pad vias (`0.090 mm` min trace, `0.100 mm` min clearance) |
| **Via Covering** | `Tented` *(or `Epoxy Filled & Capped` if preferred)* | Standard JLCPCB 4-layer option |
| **Remove Order Number** | `Specify a location` or `Yes` | Keeps silkscreen clean around connectors |
| **Flying Probe Test** | `Fully Test` *(default)* | Verifies 100% electrical continuity & isolation |

---

### Step 2 — Enable PCB Assembly (PCBA)

> **Skip to Step 5** if you only want bare PCBs and plan to hand-solder everything yourself (remember to add a **Top + Bottom SMD Stencil** if reflowing at home!).

1. Scroll down and toggle **PCB Assembly** → **ON**.
2. Set the following **PCBA Options**:

| Setting | Recommended Value | Notes |
| :--- | :--- | :--- |
| **PCBA Type** | **`Standard`** | Required for **Both Sides** assembly and fine-pitch/extended components (`Economic` only supports single-sided assembly) |
| **Assembly Side** | **`Both Sides`** | **83 SMD parts on Top** (`F.Cu`) + **38 SMD parts on Bottom** (`B.Cu` thermal-pad zone) |
| **PCBA Qty** | `2` or `5` | Minimum 2 boards for JLCPCB PCBA |
| **Tooling Holes** | `Added by JLCPCB` | Required for pick-and-place fixture |
| **Confirm Parts Placement** | `Yes` *(small extra fee, worth it for v1/v2 prototypes)* | JLCPCB engineer verifies final orientation before reflow |

3. Click **NEXT** to move to the BOM & CPL upload screen.

---

### Step 3 — Upload BOM & CPL Files

1. Click **Add BOM File** and upload **`bom_jlcpcb.csv`**.
2. Click **Add CPL File** and upload **`cpl_jlcpcb.csv`**.
3. Click **Process BOM & CPL**.

---

### Step 4 — Match Parts, Handle THT Headers & Verify Stock

JLCPCB will auto-match common passives and ICs. Review every line carefully:

#### A. Decide Whether to Assemble Through-Hole (THT) Connectors at JLCPCB or Hand-Solder
This board has **17 THT components** (`121` SMD + `17` THT = `138` total). Unchecking THT connectors on JLCPCB avoids per-joint hand-soldering fees and lets you choose exact header heights (especially for the Raspberry Pi HAT stacking socket `J13`):

| RefDes | Part | Recommendation |
| :--- | :--- | :--- |
| **`J13`** | `PinSocket_2x20_P2.54mm_Vertical` (Raspberry Pi 40-pin HAT header) | **Hand-solder on the BOTTOM side** using a standard 2×20 female HAT header (tall ~11 mm or stacking header) so the board plugs directly down onto a Raspberry Pi's 40-pin GPIO header with clear room for the `B.Cu` thermal pad! |
| **`J2`–`J5`, `J12`** | 1×3 2.54 mm male pin headers (4× Servos + `XV` voltage select) | Hand-solder or JLCPCB THT |
| **`J6`–`J9`, `J14`, `J26`** | 1×3 / 1×4 2.54 mm female sockets (ADC/DAC, I2C, **0.91" OLED `J26`**) | Hand-solder or JLCPCB THT |
| **`J10`, `J15`, `J16`** | 2-pin 2.54 mm screw terminal blocks (DC Motor A/B, `+12V` input) | Hand-solder or JLCPCB THT |
| **`J27`** | 4-pin **JST XH 2.50 mm** vertical header (`B4B-XH-A`, NEMA Stepper) | Hand-solder or JLCPCB THT |
| **`C11`** | `10 µF / 50 V` radial electrolytic (`D5.0 mm, P2.0 mm`) | Hand-solder or JLCPCB THT |

#### B. Key Active ICs & Special SMD Parts Checklist
Verify the exact package/footprint match on LCSC/JLCPCB for these critical SMD components (check package dimensions carefully before confirming):

| RefDes | Part | Exact Package / Footprint | Side | Notes |
| :---: | :--- | :--- | :---: | :--- |
| `U3` | **ESP32-WROOM-32E** | `ESP32-WROOM-32E` module | Top | Any flash size (4MB/8MB/16MB) pin-compatible |
| `U11` | **RP2040** | `QFN-56-1EP` (`7×7 mm`, `0.4 mm` pitch) | Top | Official Raspberry Pi `RP2040` |
| `U12` | **W25Q16JVSSIQ** | `SOIC-8` (`208 mil` / `5.3×5.3 mm`) | Top | Verify **wide SOIC-8 (208 mil)**, NOT narrow 150 mil! |
| `U13` | **TMC2209-LA-T** | `QFN-28-1EP` (`5×5 mm`, `0.5 mm` pitch) | Bottom | Trinamic/ADI silent stepper driver |
| `U6` | **TB6612FNG** | `SSOP-24` (`5.3×8.2 mm`, `0.65 mm` pitch) | Bottom | Toshiba dual DC motor driver |
| `U8` | **MAX6793TPSD2+T** | `TQFN-20-1EP` (`5×5 mm`, `0.65 mm` pitch) | Bottom | ADI/Maxim HV dual LDO + supervisor (may require Global Sourcing / DigiKey consign if out of JLCPCB stock) |
| `U9` | **BNO055** | `LGA-28` (`5.2×3.8 mm`, `0.5 mm` pitch) | Top | Bosch 9-DOF IMU |
| `U10` | **INA3221AIRGVR** | `VQFN-16-1EP` (`4×4 mm`, `0.65 mm` pitch) | Bottom | TI 3-channel power monitor |
| `U4` | **LM2596S-5.0** | `TO-263-5` (`D2PAK-5`) | Bottom | 5V 3A fixed buck converter |
| `U2` | **AMS1117-3.3** | `SOT-223-3` | Bottom | 3.3V 800 mA LDO |
| `U5` | **CH340G** | `SOIC-16` (`3.9×9.9 mm`) | Top | USB-to-UART bridge |
| `U1` | **USBLC6-2SC6** | `SOT-23-6` | Top | USB ESD protection |
| `U14` | **MCP2515-I/ST** | `TSSOP-20` (`4.4×6.5 mm`, `0.65 mm` pitch) | Top | SPI CAN controller |
| `U15` | **SN65HVD230DR** | `SOIC-8` (`3.9×4.9 mm`) | Top | 3.3V CAN transceiver |
| `U16` | **MAX3485ESA+** | `SOIC-8` (`3.9×4.9 mm`) | Top | 3.3V RS485 transceiver |
| `U17` | **TXS0102DCUR** | `VSSOP-8` (`2.3×2.0 mm`, `0.5 mm` pitch) | Top | Bidirectional 3.3V ↔ 5V level shifter |
| `J1` | **GT-USB-7010ASV** (or compatible 16P USB-C) | `USB_C_Receptacle_G-Switch_GT-USB-7010ASV` | Top | Confirm 4× mounting shield slot positions in 3D preview! |
| `J23`, `J24`, `J25` | **SM04B-GHS-TB** (JST GH 4-pin Horiz) | `1.25 mm` pitch horizontal SMD + 2 side tabs | Top | Confirm cable entry faces **OUTWARD** past board edge! |
| `D3`–`D6` | **WS2812B-2020** | `PLCC-4` (`2.0×2.0 mm`) | Top | Check notched Pin-1 / DIN orientation |
| `L1` | **33 µH** power inductor (≥ 3 A sat) | `7.3×7.3 mm` SMD (`H4.5 mm`) | Bottom | Keep height ≤ 4.5 mm for thermal pad clearance |
| `R24`, `R25`, `R26` | **10 mΩ (`0.01 Ω`)** 1% current sense | `1206` | Bottom | INA3221 shunts |
| `R35`, `R36` | **110 mΩ (`0.11 Ω`)** 1% current sense | `1206` | Bottom | TMC2209 stepper coil sense resistors |
| `Y1`, `Y2`, `Y3` | **12 MHz (`Y1`, `Y2`)**, **16 MHz (`Y3`)** | `3225` 4-pin SMD crystal | Top | Load capacitance ~12–18 pF (matches `C13/C14/C32/C33/C41/C42`) |

> **Tip on Out-of-Stock Parts:** If any IC (such as `MAX6793TPSD2+T` or `BNO055`) shows 0 stock at JLCPCB, use JLCPCB's **Global Sourcing Parts** feature to pre-order from DigiKey/Mouser directly into your JLCPCB Parts Library before submitting the PCBA order.

---

### Step 5 — Inspect Component Placement & Rotations in JLCPCB 3D Preview

KiCad and LCSC occasionally differ by 90°/180°/270° on default footprint zero-rotation. **Before clicking Add to Cart**, open **both Top and Bottom views** in JLCPCB's interactive placement editor and compare against [`../docs/images/pcb_top_3d.png`](../docs/images/pcb_top_3d.png) and [`../docs/images/pcb_bottom_3d.png`](../docs/images/pcb_bottom_3d.png):

1. **Top Side Checks:**
   * **`U3` (ESP32-WROOM-32E):** PCB antenna overhangs/aligns cleanly at the **top edge** (antenna side pointing UP).
   * **`U11` (RP2040):** Pin 1 dot at **top-left** corner.
   * **`J23` (CAN JST-GH):** Cable opening faces **UP** (top edge).
   * **`J24` (RS485 JST-GH) & `J25` (TTL JST-GH):** Cable openings face **DOWN** (bottom edge).
   * **`J1` (USB-C):** Receptacle opening faces **DOWN** (bottom edge), aligned with all 4 shield through-slots.
   * **`U14` (MCP2515), `U15` (SN65HVD230), `U16` (MAX3485), `U17` (TXS0102), `U12` (W25Q16), `U5` (CH340G), `U9` (BNO055), `U1` (USBLC6):** Verify every Pin-1 dot matches the silkscreen dot/chamfer.
   * **`D3`–`D6` (WS2812B-2020) & `D7`/`D8` (Power LEDs):** Verify cathode/Pin-1 marks match silkscreen.
2. **Bottom Side Checks (`THERMAL PAD ZONE`):**
   * **`U4` (LM2596S-5):** Metal tab faces **right** (toward the center of the board, matching the silkscreen outline).
   * **`U2` (AMS1117-3.3):** Metal tab faces **right**.
   * **`U13` (TMC2209-LA), `U8` (MAX6793TPSD2+T), `U10` (INA3221), `U6` (TB6612FNG):** Verify Pin-1 dots match silkscreen markers and exposed thermal pads align cleanly.
   * **`D2` (SS34 Schottky):** Verify cathode band aligns with the silkscreen cathode bar.

Use JLCPCB's rotate buttons (`90° / 180° / 270°`) to correct any offset parts directly in the preview, then click **Save to Cart** and complete checkout!

---

## 3. Post-Delivery Assembly & First Power-On Checklist

1. **Solder THT Headers (if not assembled by JLCPCB):**
   * Solder **`J13` (2×20 female HAT header)** on the **bottom side** if mounting directly onto a Raspberry Pi 4/5.
   * Solder `J2`–`J16`, `J26` (1×4 female socket for 0.91" SSD1306 I2C OLED), `J27` (JST XH 4-pin NEMA stepper), and `C11` (observe `+`/`-` polarity!) on the **top side**.
2. **Apply Silicone Thermal Pad (Bottom `THERMAL PAD ZONE`):**
   * Place a soft **1.5–2.0 mm thermally conductive silicone pad** (non-conductive, ≥ 3 W/m·K) across the bottom **`THERMAL PAD ZONE`** silkscreen box (`U4`, `U2`, `U8`, `U13`, `U6`) to bridge heat to an aluminum heatsink plate or robot chassis.
   * Ensure the pad does **not** obstruct the **17 × 3 mm CSI camera cutout slot**.
3. **CSI Camera Ribbon:**
   * Feed the Raspberry Pi CSI flex cable cleanly through the milled `CSI CAM` slot before bolting down the four M2.5 brass standoffs.
4. **First Power-On Smoke Test:**
   * Check continuity across `+12V`/`GND`, `+5V`/`GND`, and `+3V3`/`GND` with a multimeter (confirm no shorts).
   * Power first via **USB-C (`J1`)** or a current-limited **12 V bench supply (`J16`, 300 mA limit)** with no motors connected:
     * Verify **`D8` (`+5V` amber LED)** and **`D7` (`+3V3` green LED)** illuminate.
     * Measure `+5.0 V`, `+3.3 V`, `+3V3_SENS` (`3.3 V`), and `+5V_AUX` (`5.0 V`).
     * Flash `ESP32` via USB-C (`SW1` RST / `SW2` BOOT) and `RP2040` via `SW3` BOOTSEL (or over Raspberry Pi HAT SPI/UART/SWD).
   * Connect the **0.91" I2C OLED (`J26`)**, verify I2C scan detects **`0x28` (BNO055)**, **`0x40` (INA3221)**, and **`0x3C` (OLED)**, and then connect motors (`J10`, `J15`, `J27`).
