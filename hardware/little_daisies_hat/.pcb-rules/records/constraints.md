# Stage constraints: Declarations, constraints compiled and installed

- Passed by: Claude Code, 2026-12-26T01:01:48
- Blocks: (the stage is not done by block)
- Board: little_daisies_hat.kicad_pcb sha256 631e0233abb3af5f
- Brief read: brief-constraints.md sha ffb24f2f4bede054

## What was done

Change 0008: fabrication data declared (FR-4 Tg 150 or higher, ENIG, green mask, white legend); board-wide solder mask expansion 0 for the webs at U17 and U18. Compiled and installed.

## Evidence

- holds: all exit conditions met
- check: {"verdict": "pass", "counts": {"error": 0, "warning": 103, "waived": 0}, "time": "2026-12-26T01:01:40", "current": true}
- inspect: {"verdict": "pass", "counts": {"error": 0, "advisory": 0, "warning": 301, "info": 168, "waived": 2, "waived_warnings": 0}, "time": "2026-12-26T01:00:54", "current": true, "by_section": {"widths": 1, "pairs": 7, "planes": 59, "craft": 58, "layers": 2, "reference": 1, "guide": 87, "returns": 1, "ground": 37, "assembly": 2, "guides": 34, "crosstalk": 14}}
- routing: {"connections": 443, "unrouted": 0, "worst_detour": [["/comms/can/CANH", 2.41], ["/comms/rs485/RS485_B", 1.7], ["/comms/rs485/RS485_A", 1.52], ["/comms/rs485/RS485_A", 1.45], ["/motion/stepper/STEP_OB2", 1.29]], "hints": 74}
- documents as recorded: requirements 2609fe443a0d4400, interview ed8c2f6c47a7b902, blocks 12e13ec52b4e7542

## Deviations

- none
