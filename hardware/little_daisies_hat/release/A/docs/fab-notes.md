# Fabrication notes: little_daisies_hat.kicad_pcb

Written by `pcbrules fabnotes` on 2026-12-26 from .pcb-rules/project.yaml and the sources the board loads. Text only: nothing was written into the board. Put the notes on the fabrication drawing (Copperpour) or into the order by hand.

## Notes

1. Fabricate to IPC class 2. Accept to IPC-A-600H Acceptability of Printed Boards, revision H, 2010-04, class 2. (IPC-A-600 is named for acceptance; it is not a loaded rule source of this board.)
2. Designed to: IPC-2221B Generic Standard on Printed Board Design, revision B, 2012-11; IPC-2221A Generic Standard on Printed Board Design, revision A, 2003-05, class 2.
3. Fabricator: JLCPCB, to its published capabilities (JLCPCB PCB Manufacturing & Assembly Capabilities, 2026-11-13; fab profile jlcpcb).
4. 4 copper layers. Finished board thickness 1.6 mm.
5. Finished copper: outer 1 oz, inner 0.5 oz.
6. Stackup: JLC04161H-7628 (jlcpcb's published stackup, https://jlcpcb.com/impedance); build to it.
7. Base material: FR-4, Tg 150 or higher (JLCPCB: TG155).
8. Surface finish: ENIG.
9. Solder mask both sides, colour green. Vias tented (covered by the mask) on both sides.
10. Silkscreen colour: white.
11. Controlled impedance: USB 90 ohm differential +-10 % on /motion/usb/USB_DP_CON, /motion/usb/USB_DN_CON, /motion/usb/USB_DP, /motion/usb/USB_DN; the fab adjusts width and gap to its stackup and states the result.
12. Via-in-pad: vias in pads U11.57, U13.29, U8.21, U10.17, U4.3 are open or tented thermal vias in the exposed pads; no filling ordered (ground and heat path of the exposed pads and of the LM2596 tab).
13. Minimum features in the compiled design rules (the smallest any net may use): conductor width 0.09 mm (jlcpcb, JLCPCB-traces-01); conductor spacing 0.09 mm (jlcpcb, JLCPCB-traces-01); via drill 0.15 mm (jlcpcb, JLCPCB-drill-09); plated hole drill 0.15 mm (jlcpcb, JLCPCB-drill-01); annular ring, external, as designed 0.175 mm (ipc-class-2, IPC2221B-9.1.1-04).
14. Board outline 85 x 56 mm per the Edge.Cuts layer; holes per the drill files.
15. Large solid copper under the solder mask (GND on F.Cu 801.5 mm2; GND on B.Cu 777.3 mm2): use the fab's process for mask adhesion on large copper (IPC2221B-4.6.1.1-03, MSK-001).
16. Put the order number at the text JLCJLCJLCJLC on the bottom side

## Where these come from

- IPC class 2: ipc_class in project.yaml.
- Sources loaded: ipc-2221b, ipc-2152, ipc-2221a, layout-craft, jlcpcb, house, vendor-espressif, vendor-raspberrypi.
- Also followed in the design (not fabrication requirements): ipc-2152 (2 documents).
- Also followed in the design (not fabrication requirements): layout-craft (17 documents).
- Also followed in the design (not fabrication requirements): house (Board owner's layout feedback on rhex-gas-pcb (house rules), 2026-11-14).
- Also followed in the design (not fabrication requirements): vendor-espressif (2 documents).
- Also followed in the design (not fabrication requirements): vendor-raspberrypi (2 documents).
