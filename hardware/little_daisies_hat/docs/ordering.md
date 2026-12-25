# How to order this board (revision A)

JLCPCB makes the bare boards. ROMER solders the parts. They get different files.

| Who | File | For what |
| --- | --- | --- |
| JLCPCB | `release/A/little_daisies_hat-gerbers.zip` | the bare board |
| ROMER | `romer_assembly/little_daisies_hat-romer-revA.zip` | stencil, parts list, placement list, drawings |

**Never give ROMER the file `release/A/assembly/little_daisies_hat-cpl-jlcpcb.csv`.** Its angles are turned to the part drawings of JLCPCB, partly by guess: 61 parts have another angle there than on the board, among them electrolytic capacitors that would be fitted the wrong way round. It is only useful if JLCPCB should ever do the assembly, and then every angle must be checked in their preview first.

## 1. Before you order

1. **Buy U8 first**: MAX6793TPSD2+, or MAX6795TPSD2+ for the same pads. No shop has confirmed stock. Without it the motion sensor, the current monitor and the I2C bus do not work.
2. Check the stock of the other parts on the day (`docs/purchase_list.md`). Few were left of U19 (68 pieces at DigiKey on 2026-12-25).
3. **Ask ROMER whether their machine needs a panel with rails.** The board is a single piece of 85 x 56 mm. The antenna of U3 stands about 6 mm over the left edge, and the USB socket is at the lower edge. If they need rails, say so before the order to JLCPCB.
4. Ask ROMER who orders the solder stencils. Both sides need one. The paste layers are in the Gerber zip.

## 2. Settings at JLCPCB

Upload the zip. The names on the page can be slightly different.

| Setting | Value | Why |
| --- | --- | --- |
| Base material | FR-4 | |
| Layers | 4 | |
| Size | 85 x 56 mm | the page should find this by itself; if not, stop |
| Quantity | 5 | the plan of this project; few boards first |
| Thickness | 1.6 mm | |
| Material type | TG155 or higher | heat |
| Colour | green, white text | the small gaps between pads need the green mask; do not choose black or white |
| Surface finish | ENIG | fine pitch parts and flat pads |
| Outer copper | 1 oz | current |
| Inner copper | 0.5 oz | |
| Layer order | L1 F_Cu, L2 In1_Cu, L3 In2_Cu, L4 B_Cu | |
| Impedance control / stackup | yes, JLC04161H-7628 | USB lines, 90 ohm |
| Via covering | tented | |
| Smallest via | 0.3 mm hole, 0.65 mm pad | |
| Order number on the board | "specify position" | the text JLCJLCJLCJLC on the bottom marks the place |
| Confirm production file | yes | you can look at it before they start |
| Electrical test | flying probe, all boards | |
| PCB assembly | off | ROMER does it |

Look at the preview: 4 copper layers, rounded corners, one long slot, 4 large mounting holes. Compare it with `docs/review/gerbers_top.png` and `gerbers_bottom.png`; a second program made these pictures from the same files.

`release/A/docs/fab-notes.md` has the same facts as formal notes. Its note 13 lists the limits of the factory, not of this board: the smallest hole here is 0.3 mm and the narrowest track is 0.15 mm.

## 3. ROMER

Send the ROMER zip. The instructions in it are in Turkish and English. Ask them to send a photo of the first finished board, both sides, before they make the rest. Compare the marks with the placement drawing.

## 4. After the boards arrive

Follow `docs/first_power.md`, step by step. Do not connect 12 V directly.

## 5. If the board changes

Run `pcbrules change`, do the stages again, then `pcbrules release build --by NAME`, then `python3 romer_assembly/make_romer_files.py REV`. The script refuses if the board is not the released one.
