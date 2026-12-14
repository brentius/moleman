# Scanning tunneling microscope

This project aims to build an open-source scanning tunneling microscope, from the scan head and tunneling-current readout to feedback control and image acquisition. Work is at the initial layout stage. The design takes inspiration from [Dimsmary/OpenSTM](https://github.com/Dimsmary/OpenSTM).

## Repository layout

| Directory | Contents |
| --- | --- |
| `cad/` | Mechanical design of the scan head, tip and sample mounts, and enclosure |
| `pcb/` | Electronic schematics and board layouts |
| `code/` | Instrument firmware, host control, and acquisition software |
| `sim/` | Models and simulations of the mechanics, electronics, and feedback loop |
| `BOTS/` | Agent-maintained design log, plans and design notes |

## Getting started

Tools used so far:

| Tool | Used for |
| --- | --- |
| Git | Version control |
| [KiCad 10](https://www.kicad.org/) | `pcb/stm_tia/` schematic and board (project-local footprints in `stm_tia.pretty/`) |
| Python 3.15+ (standard library only) | `python cad/assembly.py` regenerates the interactive 3D envelope view at `BOTS/DESIGN/stm-3d.html` |
| [Claude Code](https://claude.com/claude-code) (optional) | Agent workflow; project skills in `.claude/skills/`, and `.claude/settings.json` enables the Superpowers plugin, which Claude Code offers to install on first run |

```sh
git clone https://github.com/brentius/moleman.git STM
cd STM
python cad/assembly.py
```

`BOTS/` holds the design log (`BOTS/DESIGN.md`), plans and current status (`BOTS/PLANS/`), and design notes (`BOTS/DESIGN/`). The sol-loop, full-stop and llm-council Claude skills live in `.claude/skills/`.

## Licenses

Original software, firmware, and simulation code use [GPL-3.0-only](LICENSE-GPL-3.0-only.txt). Original mechanical designs, schematics, board layouts, and documentation use [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt). Third-party materials retain their respective licenses.
