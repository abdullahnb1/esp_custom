# Stage mechanical: Mechanical and floorplan

- Passed by: Claude Code, 2026-12-25T23:43:34
- Blocks: (the stage is not done by block)
- Board: little_daisies_hat.kicad_pcb sha256 0fab627402cb7064
- Brief read: brief-mechanical.md sha e705e8b600c5fa44

## What was done

Change 0007: floorplan region oled gets a piece on the bottom below the display, cut out of region buck_5v; outline, holes and slot unchanged.

## Evidence

- holds: all exit conditions met
- notes: 22 floorplan warnings (`pcbrules floorplan`)
- check: {"verdict": "fail", "counts": {"error": 499, "warning": 574, "waived": 0}, "time": "2026-12-25T22:55:01", "current": true}
- inspect: {"verdict": "fail", "counts": {"error": 14, "advisory": 0, "warning": 144, "info": 43, "waived": 2, "waived_warnings": 0}, "time": "2026-12-25T22:55:02", "current": true, "by_section": {"pairs": 8, "high_current": 4, "layers": 2, "blocks": 118, "reference": 2, "guide": 1, "escape": 7, "assembly": 4, "mask": 2, "guides": 2, "ground": 10}}
- routing: {"connections": 443, "unrouted": 441, "worst_detour": [], "hints": 144}
- floorplan: {"regions": 22, "keepouts": 0, "origins": ["chosen"], "counts": {"error": 0, "warning": 22, "note": 5, "waived": 0}, "board": {"outline_area": 4703.2, "outline_from": "the saved board's Edge.Cuts", "demand": {"top": 3345.6, "bottom": 3663.5, "either": 6772.7, "total": 13781.9}, "capacity": {"top": 4530.1, "bottom": 4530.1}, "fill": 0.4, "smallest_area": 7064.0, "smallest": [104.2, 68.6], "no_size": 0, "real_fill": {"top": 0.783, "bottom": 0.434}}}
- documents as recorded: requirements 2609fe443a0d4400, interview ed8c2f6c47a7b902, blocks 12e13ec52b4e7542

## Deviations

- D-005 M-03: The Pi socket J13 stands inside the 3.75 mm free ring of mounting holes H1 and H2 on the underside. Reason: The Raspberry Pi drawing fixes both the holes and the header. The plastic body is 0.5 mm from a 6 mm washer or spacer and the nearest pad edge about 1 mm, more than the 0.75 mm asked for wiring. Accepted by: Zafer Doğan Budak (recorded by Claude Code: "Yes go on with your recommendations"); waives MNT-001 'mounting hole H1 (M3), B.Cu: part(s) J13', MNT-001 'mounting hole H2 (M3), B.Cu: part(s) J13'
