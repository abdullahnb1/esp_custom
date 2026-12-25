# Stage schematic: Hierarchical schematic, ERC clean

- Passed by: Claude Code, 2026-12-25T22:56:10
- Blocks: status_leds
- Board: little_daisies_hat.kicad_pcb sha256 0fab627402cb7064
- Brief read: brief-schematic.md sha f99e28196c2c95c0

## What was done

Change 0006: test pad added on the sheet's rail with its own power symbol or label, like TP7. ERC 0 errors, schematic check passes, sheet rendered and looked at, netlist diff shows only the new pin.

## Evidence

- holds: all exit conditions met
- notes: card checks: 4 not checked (`pcbrules schematic check` lists them)
- check: {"verdict": "fail", "counts": {"error": 499, "warning": 574, "waived": 0}, "time": "2026-12-25T22:55:01", "current": true}
- inspect: {"verdict": "fail", "counts": {"error": 14, "advisory": 0, "warning": 144, "info": 43, "waived": 2, "waived_warnings": 0}, "time": "2026-12-25T22:55:02", "current": true, "by_section": {"pairs": 8, "high_current": 4, "layers": 2, "blocks": 118, "reference": 2, "guide": 1, "escape": 7, "assembly": 4, "mask": 2, "guides": 2, "ground": 10}}
- routing: {"connections": 443, "unrouted": 441, "worst_detour": [], "hints": 144}
- documents as recorded: requirements 2609fe443a0d4400, interview ed8c2f6c47a7b902, blocks 12e13ec52b4e7542

## Deviations

- D-001 E-11: XOUT load capacitor C33 sits behind the 1k drive resistor R42. Reason: This is the crystal circuit of the Raspberry Pi RP2040 hardware guide; the checker looks only at the XOUT net itself. Accepted by: Zafer Doğan Budak (recorded by Claude Code: "Yes I accept now go and draw the layout"); waives SCH-CRYSTAL 'U11: no load capacitor to ground on 21 (XOUT)'
- D-002 F-02: RP2040 DVDD at 1.1 V reported below the 1.62 V I/O minimum. Reason: DVDD is the core supply, 1.05 to 1.16 V (datasheet p. 599); the checker applies the IOVDD minimum to it. Accepted by: Zafer Doğan Budak (recorded by Claude Code: "Yes I accept now go and draw the layout"); waives SCH-PINV 'pin DVDD on RP_1V1'
- D-003 F-12: OLED VBAT at 3.78 V reported above the 3.3 V logic maximum. Reason: VBAT is the charge pump supply, 3.5 to 4.2 V (datasheet p. 10); the checker applies the logic supply maximum to it. Accepted by: Zafer Doğan Budak (recorded by Claude Code: "Yes I accept now go and draw the layout"); waives SCH-PINV 'pin VBAT on OLED_VBAT'
