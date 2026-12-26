> **This page describes the old board v3.1. Do not build it and do not order its files.** The current board is [little daisies HAT v4](../hardware/little_daisies_hat/README.md). The pin map and the connectors are different.

# JLCPCB Low-Cost Ordering & ROMER Assembly Guide (`esp_custom` v3)

Step-by-step instructions to manufacture the **Little Daisies Dual-MCU Robotics HAT v3 (`85.0 × 56.0 mm`, 4-layer, double-sided)** on **JLCPCB's lowest-cost standard 4-layer tier (ZERO extra drill/trace fees)** and assemble it using **ROMER's in-house SMT feeders** plus the verified Excel purchase list.

---

## 1. Files in This Directory

| File / Folder | Purpose |
| :--- | :--- |
| [`gerbers_jlcpcb.zip`](gerbers_jlcpcb.zip) | **Upload to JLCPCB (PCB Fabrication):** Complete 4-layer Gerber X2 set (`F.Cu`, `In1.Cu`, `In2.Cu`, `B.Cu`, `F/B.Mask`, `F/B.Paste`, `F/B.Silkscreen`, `Edge.Cuts` with CSI slot) + Excellon drill (`.drl`) & drill map. |
| [`purchase_list.xlsx`](purchase_list.xlsx) | **ROMER Procurement Workbook (3 Sheets):** Summary Dashboard, **Parts to Purchase** (38 lines / 70 pcs, ~\$32.43/board, verified in stock at LCSC / Özdisan / DigiKey / Mouser / BuyDisplay with direct URLs), and **ROMER Feeder Stock** (21 lines / 93 pcs = **57.1% of board already in stock!**). |
| [`bom_jlcpcb.csv`](bom_jlcpcb.csv) | **Grouped BOM (`77` unique lines, `163` components, NPTH mounting holes excluded):** Ready for either JLCPCB PCBA or ROMER SMT programming. |
| [`cpl_jlcpcb.csv`](cpl_jlcpcb.csv) | **Both-Sides Pick-and-Place CPL (`98` Top + `65` Bottom = `163` components):** Formatted with standard centroid headers (`Designator`, `Mid X`, `Mid Y`, `Layer`, `Rotation`). |
| [`gerbers/`](gerbers/) | Uncompressed individual Gerber and drill files for local inspection. |

> **Visual Reference:** Compare component pin-1 orientations against [`../docs/images/pcb_top_3d.png`](../docs/images/pcb_top_3d.png) and [`../docs/images/pcb_bottom_3d.png`](../docs/images/pcb_bottom_3d.png).

---

## 2. How v3 Eliminates JLCPCB Extra Manufacturing Fees

Every PCB design rule in v3 was audited to stay **100% inside JLCPCB's lowest-cost standard 4-layer pricing bracket**:

| JLCPCB Cost Factor | Standard Free Tier | v3 Audited Actual | Extra Fee |
| :--- | :---: | :---: | :---: |
| **Board Area** | `<= 100 × 100 mm` | **`85.0 × 56.0 mm`** (RPi 4B) | **\$0** |
| **Min Via Drill Size** | **`>= 0.30 mm`** | **`0.300 mm`** (100% of 619 vias & ESP32-S3 thermal drills) | **\$0** *(avoids \$20–\$50 small-drill surcharge!)* |
| **Min Via Annular / Pad OD** | `>= 0.45 mm` | **`0.550 mm`** (0.125 mm annular ring) | **\$0** |
| **Min Trace / Space (4-Layer)** | `>= 3.5 mil` (`>= 5 mil` safest) | **`0.129 mm` (`5.08 mil`)** | **\$0** |
| **Min Hole-to-Hole Clearance** | `>= 0.50 mm` | **`>= 0.515 mm`** | **\$0** |
| **Copper-to-Edge Clearance** | `>= 0.30 mm` | **`>= 0.38 mm`** | **\$0** |
| **4× Mounting Holes (`H1`–`H4`)** | `3.2 mm` NPTH | **`3.20 mm` NPTH + `r = 2.6 mm` keepout** (zero GND/PWR) | **\$0** |

---

## 3. Step-by-Step JLCPCB Bare PCB Order (For In-House ROMER SMT Assembly)

If you are assembling the boards in-house at **ROMER** using your existing SMT feeders + [`purchase_list.xlsx`](purchase_list.xlsx), order bare PCBs + stencils as follows:

### Step 1 — Upload Gerbers
1. Go to [https://cart.jlcpcb.com/quote](https://cart.jlcpcb.com/quote) and click **Add Gerber file**.
2. Upload **`gerbers_jlcpcb.zip`**.
3. Confirm the Gerber preview shows:
   * Board size: **`85.0 × 56.0 mm`**, **`4 Layers`**.
   * **4× `3.2 mm` NPTH corner holes** (`58.0 × 49.0 mm` RPi 4B pitch) with clean copper-free rings around them.
   * **17.0 × 3.0 mm CSI camera ribbon cutout** cleanly routed on the bottom-center edge.

### Step 2 — Select Lowest-Cost 4-Layer Fabrication Options

| Setting | Recommended Value | Cost / Engineering Rationale |
| :--- | :--- | :--- |
| **Base Material** | `FR-4` | Standard rigid PCB |
| **Layers** | `4` | `F.Cu` / `In1.Cu (GND)` / `In2.Cu (+3V3)` / `B.Cu` |
| **PCB Thickness** | `1.6 mm` | Standard Raspberry Pi HAT thickness |
| **PCB Color** | **`Green`** | Fastest lead time & lowest cost (\$7 base tier for 5 pcs!) |
| **Silkscreen** | `White` | High contrast for `THERMAL PAD ZONE`, `1:120R 1+2:60R`, and port labels |
| **Surface Finish** | **`LeadFree HASL`** *(Lowest Cost)* or **`ENIG-RoHS`** *(Best for 0.4 mm QFN)* | **Budget tip:** LeadFree HASL saves ~\$16 vs ENIG, but **ENIG-RoHS** is strongly recommended for reliable reflow of the 0.40 mm-pitch `RP2040` QFN-56, 0.50 mm `BNO055` LGA-28, and `ER-OLED0.91-3W` 0.50 mm FPC solder pads. |
| **Outer / Inner Copper** | `1 oz` / `0.5 oz` (`JLC04161H-7628`) | Lowest-cost default 4-layer stackup |
| **Min Via Hole Size / Diameter** | **`0.3 mm / (0.4 / 0.45 mm)`** | **DO NOT select 0.15/0.20 mm!** This board uses **100% `0.30 mm` drill / `0.55 mm` OD vias** — keeps you in the \$0-surcharge tier! |
| **Via Covering** | `Tented` | Free default option |
| **Mark on PCB** | `Order Number (Specify Position)` or `Remove Order Number` | Standard |
| **Flying Probe Test** | `Fully Test` | Free on 4-layer boards |
| **SMD Stencil** *(if assembling at ROMER)* | **Add 1× Frameless or Framed Top + Bottom Stencil** (`0.12 mm` thickness, electropolished optional) | Needed for clean solder paste printing on `RP2040`, `TMC2209`, `BNO055`, `INA3221`, `MAX6793`, and `DISP1` FPC pads! |

---

## 4. Alternative: Ordering Full Turnkey PCBA from JLCPCB

If you prefer JLCPCB to assemble the SMD components directly instead of ROMER in-house SMT:
1. Toggle **PCB Assembly → ON**, select **Standard PCBA** and **Both Sides** (`98` Top + `65` Bottom; note that Economic PCBA only supports single-sided assembly).
2. Upload **`bom_jlcpcb.csv`** and **`cpl_jlcpcb.csv`**.
3. **Uncheck THT connectors** (`J13` 2×20 HAT socket, `J2`–`J9`, `J10`/`J15`/`J16` screw terminals, `J11`, `J14`, `J27` NEMA, `J28`–`J35` 8× JST-XH power outputs, `C11`) and **`DISP1`** (`ER-OLED0.91-3W` bare glass panel — must be hot-bar / hand-soldered AFTER reflow so oven heat does not damage the OLED polarizer!) to save on THT hand-soldering fees.
4. Use JLCPCB's 3D placement preview against [`../docs/images/pcb_top_3d.png`](../docs/images/pcb_top_3d.png) and [`../docs/images/pcb_bottom_3d.png`](../docs/images/pcb_bottom_3d.png) to verify rotations before checkout.

---

## 5. ROMER Procurement & In-House Assembly Workflow

### Step A — Order Non-ROMER Parts via [`purchase_list.xlsx`](purchase_list.xlsx)
1. Open **`manufacturing/purchase_list.xlsx`**.
2. **Sheet 3 (`ROMER Feeder Stock`)** lists the **93 components (21 unique lines = 57.1% of board)** you already have loaded on ROMER SMT feeders (`ESP32-S3-WROOM-1-N16`, `UJ20-C-H-G-SMT-1-P16-TR` USB-C, `USBLC6-2SC6`, `AMS1117-3.3`, `BLM18EG101TN1D`, `BZT52B6V2T-HT`, `PTS810-SJS-250`, `0603` R/G/B LEDs, and `0402`/`0603`/`0805` passives).
3. **Sheet 2 (`Parts to Purchase`)** lists all **70 components (38 unique lines, ~\$32.43/board)** to order from **LCSC**, **Özdisan (Turkey local fast shipping)**, **DigiKey / Mouser**, and **BuyDisplay (EastRising)** for `ER-OLED0.91-3W`.
   * *Cost note:* `MAX3485` (~\$10) was replaced with pin-compatible **`SP3485EN-L/TR`** (~\$0.25, LCSC `C8963`).
   * *Safety note:* ROMER's `DRV8833RTYR` feeder part is rated only to `10.8 V max` (unsafe on 12V / 3S LiPo), so **`TB6612FNG`** (`15 V max`) is retained on the purchase list.

### Step B — Double-Sided Reflow & Permanent OLED FPC Soldering
1. **Reflow Pass 1 (Bottom Side — `B.Cu` Thermal Pad Zone):** Print solder paste on `B.Cu`, place the `65` bottom SMD parts (`U4`, `L1`, `D2`, `U2`, `U6`, `U8`, `U10`, `U13`, `U19`, `U1`, shunts & decouplers), and reflow.
2. **Reflow Pass 2 (Top Side — `F.Cu`):** Print solder paste on `F.Cu`, place the top SMD parts (**leave `DISP1` unpopulated during oven reflow!**), and reflow.
3. **Solder Permanent `0.91"` OLED (`DISP1` — `ER-OLED0.91-3W`):**
   * Pre-tin the 15 `0.50 mm`-pitch FPC pads of `DISP1` lightly with leaded or low-temp solder and flux.
   * Align the bare `ER-OLED0.91-3W` flex tail precisely over pads `1`–`15` (`Pin 1` on left) and tack down with a flat/T-tip soldering iron (`~280–300 °C` for 2–3 s) or hot-bar bonder.
   * Fold the OLED glass panel cleanly over its white `0.91 OLED 128x32` silkscreen outline and secure the back of the glass with thin double-sided Kapton / 3M VHB tape (the PCB area underneath the glass is kept completely component-free!).
4. **Hand-Solder THT Connectors:**
   * Solder **`J13` (2×20 female HAT header)** on the **bottom side** (use a tall ~11 mm stacking header if mounting onto a Raspberry Pi 4B so the `B.Cu` thermal pad clears the Pi cleanly).
   * Solder `J2`–`J9`, `J10`/`J15`/`J16` screw terminals, `J11` (Ext SPI), `J14` (Ext I2C), `J27` (NEMA JST-XH 4P), `J28`–`J31` (4× `+12V OUT` JST-XH 2P), `J32`–`J35` (4× `+5V OUT` JST-XH 2P), and `C11` (`10 µF/50V` — observe polarity!) on the **top side**.

### Step C — Silicone Thermal Pad & First Power-On Test
1. Apply a **1.5–2.0 mm non-conductive silicone thermal pad** (`>= 3 W/m·K`) across `THERMAL PAD ZONE (POWER + DC)` and `TMC2209 PAD` on `B.Cu` (keeping clear of the `CSI CAM` slot).
2. Set **`SW4` (I2C)** and **`SW5` (SPI)** to **`3.3V`** initially, and **`SW6` (CAN)** to **DIP 1 ON / DIP 2 OFF (`120 Ω`)** or **Both ON (`60 Ω`)** as required by your CAN bus topology.
3. Power first via **USB-C (`J1`)** or a current-limited **12 V bench supply (`J16`, 300 mA limit)**:
   * Verify **`D7` (`+3V3` Green)**, **`D8` (`+5V` Red)**, and **`D9` (`+12V` Blue)** illuminate.
   * Confirm **native USB-C** enumerates `ESP32-S3` directly (hold `SW2` BOOT + tap `SW1` RST to enter ROM bootloader), and `SW3` BOOTSEL enumerates `RP2040` (or flash over Raspberry Pi HAT SPI/UART).
   * Verify I2C scan detects **`0x28` (`BNO055`)**, **`0x40` (`INA3221`)**, and **`0x3C` (permanent onboard `ER-OLED0.91-3W`)**, and test `+12V OUT` (`J28`–`J31`) and `+5V OUT` (`J32`–`J35`) outputs.
