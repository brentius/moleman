# Scanning tunneling microscope

This project aims to build an open-source scanning tunneling microscope, from the scan head and tunneling-current readout to feedback control and image acquisition. Work is at the initial layout stage. The design takes inspiration from [Dimsmary/OpenSTM](https://github.com/Dimsmary/OpenSTM).

## Repository layout

| Directory | Contents |
| --- | --- |
| `cad/` | Mechanical design of the scan head, tip and sample mounts, and enclosure |
| `pcb/` | Electronic schematics and board layouts |
| `code/` | Instrument firmware, host control, and acquisition software |
| `sim/` | Models and simulations of the mechanics, electronics, and feedback loop |
| `BOTS/` | Agent-maintained local planning notes, excluded from Git |

## Licenses

Original software, firmware, and simulation code use [GPL-3.0-only](GPL-3.0-only.txt). Original mechanical designs, schematics, board layouts, and documentation use [CC BY-SA 4.0](CC-BY-SA-4.0.txt). Third-party materials retain their respective licenses.
