# Brief for drawing schematic blocks (stage `schematic`)

PRJ = /home/zado/Projects/esp_custom/hardware/little_daisies_hat, KiCad 10.0.9. PCB = /home/zado/agent-dotfiles/repos/pcb-rules/bin/pcbrules (-C PRJ).
You are the only writer of KiCad files now; they change ONLY through Copperpour MCP tools (load with ToolSearch).
Read first: skills/schematic-wiring/SKILL.md, skills/kicad-operation/SKILL.md, agents/schematic-designer.md in /home/zado/agent-dotfiles/repos/pcb-rules,
kb/playbooks/schematic-review.md there, and `PCB brief schematic --block B` for your first block.

Truth: PRJ/parts.yaml (value, MPN, footprint, function) and PRJ/parts/symbols.yaml (symbol and net per pin NUMBER). Every net must come out exactly so.
The sheets exist with their hierarchical labels; move these labels to where the wires end.

Quality wanted: the owner called the old schematic "unacceptable": loose parts joined only by labels. So here:
- Real wires inside a block. Signal flow left to right, supply on top, ground at the bottom. Local labels only where a wire would cross half the sheet.
- Decoupling capacitors grouped at their IC's supply pins; dividers, RC filters, crystals, feedback drawn in their usual recognisable form.
- Power symbols up, GND down. Hierarchical labels at the sheet edge, at the end of a wire. No overlaps of symbols, wires, fields or text; nothing outside
  the frame or in the title block. Values, references readable and horizontal. A short text note for each non-obvious value or strap (threshold, current,
  boot state, "set with power off"), with the datasheet page where parts.yaml has it.
- Set fields on each symbol: Value, Footprint, Datasheet, MPN, Manufacturer, LCSC (when in parts.yaml), so the BOM comes from the schematic.
- No-connect flags on unused pins. PWR_FLAG once per net that needs it: GND, +12V_IN, +12V, +5V_BUCK, +5V, +5V_SYS, +3V3, VBUS, LED_VDD, each on the block that makes the net.
- Rails: lib_id little_daisies:<rail> for +3V3_SENS, +5V_SYS, +5V_AUX, +12V_IN, +5V_BUCK, +3V3_REG; stock power: for +12V, +5V, +3V3, VBUS, GND.
- Multi-pin supply groups: all wired; hidden stacked pins through the visible one.
After each block: netlist against symbols.yaml (write a small script once, outside PRJ, that exports the netlist with kicad-cli and compares EVERY pin of the
block: exact net partition), ERC for the sheet, `PCB schematic check` as the brief says, overlap and page-fit checks, and LOOK at a rendered PNG and fix what is ugly.

Do not edit parts.yaml, symbols.yaml, project.yaml, docs/. If a net there is wrong, draw nothing doubtful silently: report it. Do not pass stages, run git, or start subagents.
Report (under 350 words): blocks done, comparison result (pins compared, mismatches), ERC and check outputs, what you saw in the renders, open points.
