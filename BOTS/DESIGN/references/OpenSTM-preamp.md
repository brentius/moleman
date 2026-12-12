# OpenSTM preamp and head mechanics (source-derived)

Retrieved 2026-12-03 from github.com/Dimsmary/OpenSTM `main`, via the GitHub API. Local copies are in the session scratchpad and are not kept. The repo has no preamp schematic PDF. The circuit below comes from the PreAmp sheet inside `PCB/ProProject_扫描隧道显微镜OpenSTM_2023-09-09.epro` (EasyEDA Pro, sheet dated 2023-06-16), cross-checked against `PCB/BOM_PreAmp.xlsx` and `PCB/Gerber/Gerber_PreAmp_2023-08-25.zip`. Mechanics come from `3DModels/CNC/*.STEP` (mm, bounding boxes and circle radii parsed) and `Scanner_Mount.pdf`.

## Preamp circuit (netlist)

| Ref | Part | Connection |
|---|---|---|
| U2 | OPA627AU (SOIC-8), 233 CNY at Mouser | −IN = INPUT, +IN = GND, OUT = OUTPUT, pins 1/5/8 NC |
| R1 | HMC0603JT100M: 100 MΩ, ±5%, 0603 thick film, 50 V max | INPUT–OUTPUT |
| C7 | 0402CG5R0C500NT: **5 pF C0G** | INPUT–OUTPUT, **in parallel with R1** |
| R2 | 220 Ω 0402 | OUTPUT → FPC pin 5 |
| C2, C5 | 22 µF 35 V X5R 0805 | +15 V and −15 V to GND (no series R) |
| C1, C3, C4, C6 | 100 nF 0603 X7R | Rails to GND |
| U3 | SMD solder pad | INPUT (tip lead) |
| U1, U5, U6 | SMD solder pads | +15 V, −15 V, OUTPUT test/wire points |
| FPC1 | THD0510-05CL-GF, 5-pin 0.5 mm FPC | +15 V, GND, −15 V, GND, OUT (via R2) |

- Calculated transfer: −0.1 V/nA. Bandwidth 1/(2π·100 MΩ·5 pF) = **318 Hz**, plus strays. That is about 20× narrower than the 5–8 kHz assumed in our readout-feedback.md, and it fits OpenSTM's per-pixel step-and-check Z search, which is not a continuous loop.
- Board: **24.5 × 8.5 mm** outline, two plated 1.6 mm holes (M1.4) at one end, 2-layer. The parts total about 237.6 CNY, almost all of it the op-amp.
- Supply naming: the preamp and the PeizoConnector sheets label the rails ±15 V. The ControlBoard uses ±12 V, and the PowerBoard produces ±12VA/±12VB. The actual head supply is therefore probably ±12 V (inference; the net names differ between sheets).
- The FPC runs to a PeizoConnector board (36 × 23.5 mm outline). It carries 7 U.FL sockets for OUTPUT, Z±X, Z±Y and rails, so each signal leaves the head on its own micro-coax.
- Tip: an MMCX socket (KH-MMCX-KE-STM) on a Ø6 mm round PCB glued to the disc. SIG = tip, shell = GND. A lead runs from SIG to the preamp's INPUT pad.
- Readout on the ControlBoard: ADCIN buffered by an AD8671, into an **ADS8685** (16-bit), not the ADS8689 our firmware reading suggested. Their scanner DACs are 4× AD5761R + ADR421 + OPA2227.

## Head mechanics

| Part | Size (STEP bbox, mm) | Features |
|---|---|---|
| Scanner_Mount | 10 × 24 × 36 | Stepped bore, 9 mm below the top edge: Ø12.1 × 4 deep disc seat on the front face, Ø9.2 through. Preamp pocket 25 × 9 × 2 deep on the back face, 0.75–9.75 mm above the bottom edge. M1.4 tapped holes 5.0 apart in the pocket floor; M3 cover holes at ±15 from the centre, 3 mm above the bottom. M2 and M3 holes, 2× M5 to the base. A rectangular **preamp pocket on the back face** with 2× M1.4 tapped holes for the PCB |
| Preamp_cover | 36 × 10.5 × 2 plate | Two Ø3.2 holes (M3). Closes the pocket: the "full metal wrapping" from the v3 readme |
| Scanner_cover | 22 × 10 × 14 | Ø11.8 / Ø9.5 bores, around the disc front |

- Disc: the v2 docs used a Murata 7BB-20-6L0 (20 mm brass, 14 mm ceramic, brass grounded, four cut silver segments). The v3 mount's Ø12.1 seat implies a **~12 mm disc in v3** (inference; the v3 text does not state the part).
- Our CAD scanner block (10 × 36 × 24) matches Scanner_Mount exactly.
