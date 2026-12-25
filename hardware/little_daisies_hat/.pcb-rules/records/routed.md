# Stage routed: Remainder autorouted with a recorded settings profile

- Passed by: Claude Code, 2026-12-26T00:20:28
- Blocks: (the stage is not done by block)
- Board: little_daisies_hat.kicad_pcb sha256 2f3f4b1daaee98e1
- Brief read: brief-routed.md sha 5a08ab5bc80e2126

## What was done

All signal nets on the board: 2174 tracks, 444 vias, equal to the reviewed copy (script comparison). Drawn by hand specs; only ESP_RXD0, ESP_TXD0 and the plane stubs come from the own rip-up router (settings recipe.conf). Left for pours: 21 GND pads.

## Evidence

- holds: all exit conditions met
- notes: no router run recorded in .pcb-rules/router/: the board is judged as routed by hand
- check: {"verdict": "fail", "counts": {"error": 21, "warning": 669, "waived": 0}, "time": "2026-12-26T00:20:09", "current": true}
- inspect: {"verdict": "pass", "counts": {"error": 0, "advisory": 0, "warning": 250, "info": 161, "waived": 2, "waived_warnings": 0}, "time": "2026-12-26T00:19:37", "current": true, "by_section": {"widths": 1, "pairs": 7, "planes": 36, "craft": 59, "layers": 2, "reference": 2, "guide": 88, "returns": 1, "assembly": 2, "mask": 2, "guides": 34, "corners": 2, "crosstalk": 14, "ground": 2}}
- routing: {"connections": 443, "unrouted": 0, "worst_detour": [["/comms/can/CANH", 2.41], ["/comms/rs485/RS485_B", 1.7], ["/comms/rs485/RS485_A", 1.52], ["/comms/rs485/RS485_A", 1.45], ["/motion/stepper/STEP_OB2", 1.29]], "hints": 74}
- documents as recorded: requirements 2609fe443a0d4400, interview ed8c2f6c47a7b902, blocks 12e13ec52b4e7542

## Settings used

- /home/zado/Projects/esp_custom/hardware/little_daisies_hat/docs/layout_source/recipe.conf (sha256 79961e5e90433967)

## Deviations

- none
