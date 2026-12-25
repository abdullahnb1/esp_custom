# Stage parts: Component selection and part cards

- Passed by: Claude Code, 2026-12-25T22:55:38
- Blocks: rp2040
- Board: little_daisies_hat.kicad_pcb sha256 0fab627402cb7064
- Brief read: brief-parts.md sha 679c1fe21b42378b

## What was done

Change 0006: test pad added on the rail that had none (TP11 to TP15, copper only, TestPoint_Pad_D1.0mm like TP7). parts check, library check and schematic check pass; netlist compared before and after: only the five new pins differ.

## Evidence

- holds: all exit conditions met
- notes: derating: house defaults, not approved by the owner (kb/parts/derating.yaml `approved_by`); no LCSC number on 151 of 235 rows: those are not checked for stock; no Copperpour catalog at /home/zado/.copperpour/jlcpcb_parts.sqlite3: stock not checked
- check: {"verdict": "fail", "counts": {"error": 499, "warning": 574, "waived": 0}, "time": "2026-12-25T22:55:01", "current": true}
- inspect: {"verdict": "fail", "counts": {"error": 14, "advisory": 0, "warning": 144, "info": 43, "waived": 2, "waived_warnings": 0}, "time": "2026-12-25T22:55:02", "current": true, "by_section": {"pairs": 8, "high_current": 4, "layers": 2, "blocks": 118, "reference": 2, "guide": 1, "escape": 7, "assembly": 4, "mask": 2, "guides": 2, "ground": 10}}
- routing: {"connections": 443, "unrouted": 441, "worst_detour": [], "hints": 144}
- documents as recorded: requirements 2609fe443a0d4400, interview ed8c2f6c47a7b902, blocks 12e13ec52b4e7542

## Deviations

- D-004 E-02: Part cards AO4407A and AO3401A stay draft. Reason: The verifier refuses P-channel currents printed with a minus sign; claude read the ratings on page 1 of both datasheets. Accepted by: Zafer Doğan Budak (recorded by Claude Code: "Yes I accept now go and draw the layout"); waives PART-CARD-STATUS 'AO4407A', PART-CARD-STATUS 'AO3401A'
