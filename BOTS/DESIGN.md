# STM design log

## 2026-12-02 | First scan-head layout

The first sketch placed a horizontal tip opposite a vertical specimen. The proposed carriage moves the sample for coarse approach, while a segmented piezo disc moves the tip during imaging. Both assemblies share a rigid base. OpenSTM informed the division of motion. Dan Berard's replaceable, electrically insulated tip socket informed the exchange concept. [OpenSTM review](DESIGN/references/OpenSTM-v3.md) ? [Berard's scan head](https://dberard.com/home-built-stm/scan-head/)

## 2026-12-02 | Revised head and exchange clearances

Reviewing OpenSTM's assembly figures led us to recess the preamp behind and below the scanner in the same block. This shortens the sensitive tip-current connection and leaves the space above the carriage free for sample exchange. The revised sketch uses a top-loading cassette and the 15 ? 10 ? 4 mm sample-table envelope extracted from OpenSTM's STEP model. [Dimensioned layout](DESIGN/rough-layout.html)

For the mock-up, allow 6 mm of carriage retraction, a 16 mm wide opening and 15 mm of clear lift above the cassette. With 2 mm of tip exposed and 3 mm engaged in the socket, the proposed geometry leaves 1 mm nominal axial surplus after a 2 mm handling allowance. These are design assumptions. Check socket engagement, tweezer sweep and usable slide travel before fixing the mounting holes.

## 2026-12-02 | Socket selection and complete instrument layout

Selected Mill-Max 8210-0-15-15-04-27-04-0 and Ideal-tek 5A.SA.0 for the layout around 0.30 mm Pt wire. The 2.03 mm nominal socket depth supersedes the assumed 3 mm engagement. The existing 6 mm park stroke gives 1.97 mm calculated axial surplus after handling allowance. The local tweezer taper and extraction force are unmeasured. The TIA resides in the head; ADC, controller, DACs and supplies sit off the suspended platform. [System section and fit calculations](DESIGN/system-layout.html)

## 2026-12-02 | Damping stack and suspension frame

Sized the spring working point against 14.60 kg total moving mass, including the three plates and their cradle. The proposed 360 × 360 × 340 mm frame suspends a 280 mm cradle on 260 mm spring centres. With four 408 N/m springs the calculated vertical mode is 1.68 Hz. Procurement and load testing remain open. [Sizing and assumptions](DESIGN/isolation.md) · [3D assembly](DESIGN/stm-3d.html)

## 2026-12-02 | Compact suspension option

Proposed a 220 mm square frame around three 127 mm steel discs. It retains the scan head and removes the granite. The shorter springs require independent validation. The 360 mm model remains the reference. [Compact sizing](DESIGN/compact-isolation.md)

## 2026-12-02 | Compact frame selected

The compact suspension supersedes the 360 mm assembly. The model now uses 160 mm loaded springs, a 160 mm cradle and three steel discs. Fixed magnet bracket positions and 5 mm nominal gaps are illustrative. [Current 3D assembly](DESIGN/stm-3d.html)

## 2026-12-02 | Four corner springs and controller interior

The four-spring layout supersedes the compact three-spring triangle. A 140 mm square pattern supports the same nominal load and targets the same vertical frequency using softer individual springs. The controller now separates readout/bias, piezo drive, MCU and power. [Spring sizing](DESIGN/compact-isolation.md) and [controller layout](DESIGN/controller.md).

## 2026-12-03 | Readout range, loop bandwidth, STM32H7

100 MΩ TIA kept; 18-bit ADC at ±10.24 V (±102 nA full scale, 0.78 pA LSB, calculated). Z loop on log|I|, 50 kHz update, 300 Hz–1 kHz crossover target, limited by TIA (~5–8 kHz, stray Cf assumed) and unmeasured scanner resonance. STM32H7 supersedes the earlier FPGA plan: price difference ~£50 vs Cmod A7 (indicative UK prices 2026-12-03) and the loop does not need FPGA latency. SPI interfaces kept so an FPGA board can be substituted later. Evidence: OpenSTM firmware and paper, Berard pages. [Analysis](DESIGN/readout-feedback.md)

## 2026-12-03 | Drive DACs and preliminary BOM

User confirmed STM32H7. Z uses AD5761R fine (summed 1/8, 38 µV LSB) plus DAC8734 offset; DAC8734 also drives X, Y and bias (÷5, ±2 V); coarse uses the STM32 12-bit DAC and an OPA454 on +48 V (provisional). Low-voltage scanner drive follows OpenSTM and Berard. AD5781 rejected on cost. Loop latency budget relaxed from <10 µs to <25 µs (supersedes the earlier figure in readout-feedback.md). Preliminary BOM £1455 inc VAT with 15% contingency, using pure Pt wire and HOPG ZYH to fit £1500. [DACs](DESIGN/readout-feedback.md) · [BOM](DESIGN/bom.md)

## 2026-12-03 | Coarse stack and drive

Selected PI PICMA PL022.31 (2×2×2 mm, −20…120 V, 25 nF, literature) for the magnet-preloaded stick-slip slider used by OpenSTM, whose own stack (AL1.65×1.65×5D-4F, Taobao) lacks a datasheet. The drive is bipolar −12…+13 V from the STM32 12-bit DAC through an OPA552 on the existing ±15 V rails. This supersedes the OPA454 / +48 V provisional coarse drive, because OpenSTM states its control voltage does not exceed 15 V. A relay shorts the stack while imaging, since 16 nm/V (calculated) makes drive noise visible. BOM is now £1494 inc VAT. [Coarse drive](DESIGN/coarse-drive.md) · [BOM](DESIGN/bom.md)

## 2026-12-03 | Power supply plan

The 12 V 25 W adapter supersedes the 24 V 60 W assumption, because ADP5070 (as used by OpenSTM) is limited to 15 V input. The calculated load budget is +15 V 62 mA, −15 V 61 mA, +5 V A 5 mA, +3.3 V D 175 mA, about 3.7 W input. Quiescent currents are recalled typical values pending a datasheet check. Rails are ADP5070 ±17.5 V → LT3045/LT3094 ±15 V, LT3045 +5 V A, and a synced buck +5 V D → LDO +3.3 V D. Switchers are synced at 2.4 MHz (24 × ADC rate) so ripple aliases to DC. The coarse relay is now normally closed. The BOM is £1514 inc VAT, over budget by £14. [Power plan](DESIGN/power.md)

## 2026-12-03 | Controller board partitioning

The four controller boards and the head preamp now have parts, connectors and an MCU peripheral plan. The bias chain moves from the readout board to the drive board, so the readout board carries only the current path (supersedes that allocation in controller.md). MCU is STM32H723VGT6 at 480 MHz SYSCLK: the 240 MHz timer clock divides exactly to the 100 kHz CONVST and 2.4 MHz switcher sync, which 550 MHz would not. A difference receiver with a matched network rejects head-to-controller ground offset. Itemised connectors and precision parts raise the BOM to £1544 inc VAT. Pin functions are recalled from datasheets and need checking before the schematics. [Board design](DESIGN/controller-boards.md)

## 2026-12-03 | Three-board controller

User chose three boards: a PSU board, one main controller/converter board and the head TIA board. This supersedes the four-board split. The main board is a 4-layer L-shape (120 × 80 mm plus a 64 × 64 mm leg, 13,700 mm²) with readout, drive and MCU zones on one unbroken ground plane. The readout zone sits furthest from the PSU. The PSU board (48 × 56 mm) sits in the outer −Y notch, 4–6 mm from the main board. Ribbon cables are removed. A 2×20 expansion header with 0 Ω isolation links keeps the FPGA option without a respin. Fit was checked in the CAD model (3 mm wall clearance). Estimated savings in PCBs, assembly and connectors bring the BOM to £1461 inc VAT (£39 under budget); the savings are estimates. [Board design](DESIGN/controller-boards.md) · [3D cutaway](DESIGN/stm-3d.html)

## 2026-12-03 | PSU board stacked on main board

User chose to stack the two controller boards. This supersedes the side-by-side L-shaped layout. The main board becomes a 120 × 144 mm rectangle, with the same bounding size and fab cost. The PSU board sits 11 mm above the MCU zone on M3 standoffs, with a 2×8 header pair carrying the rails, five grounds, SYNC and PGOOD. The readout zone moved to the −Y head corner, diagonally opposite, 40 mm from the PSU (CAD). Two ground pours separate the switchers from the main board. PSU heat (about 1.2 W, estimate) rises away from the analogue parts. [Board design](DESIGN/controller-boards.md) · [3D cutaway](DESIGN/stm-3d.html)

## 2026-12-03 | Head TIA board scoped

This is the first entry in the board-by-board plan. OPA140AID (SOIC-8) replaces OPA828IDGN at the head. It dissipates 54 mW against 165 mW on ±15 V (calculated from datasheet I_Q 1.8 vs 5.5 mA), and an aluminium block moves about 230 nm/K over 10 mm. The OPA828 HVSSOP pad sits at V− next to the input pin, which defeats guarding. SOIC also accepts OPA828/OPA627/OPA124 as drop-ins. The board grows from 17 × 7 mm to 22 × 12 × 0.8 mm, 2-layer, mounted components-inward over a 2 mm pocket in the scanner block, with the TIP pad on the disc axis. It carries a 100 MΩ Vishay CRHV1206 resistor, an optional Cf and input clamp (both DNP), 49.9 Ω output isolation, and 47 Ω/10 µF rail filters. Calculated noise is 0.41 pA rms in 1 kHz with the tip retracted; tunnel shot noise dominates at 1 nA. Flagged for other boards: the readout receiver's unmatched 1 kΩ protection resistor (about 9% gain error and lost CMRR), a ≥10 kΩ series resistor needed in the bias output, electrode-to-tip pickup, the 12 mm vs 27 mm disc mismatch, and Mill-Max vs MMCX. BOM £1442 inc VAT. Supersedes the head preamp table in controller-boards.md. [TIA board](DESIGN/tia-board.md)

## 2026-12-03 | OpenSTM preamp pulled; TIA board envelope revised

Extracted from the OpenSTM repo, which has no schematic PDF: the PreAmp sheet inside the EasyEDA .epro, plus the BOM, Gerbers and STEP files. Their preamp is an OPA627AU with 100 MΩ (0603, 5%) **in parallel with 5 pF** (318 Hz), a 220 Ω output resistor and a 5-pin FPC, on a 24.5 × 8.5 mm board. It sits in a back-face pocket of a 10 × 24 × 36 mm scanner mount (the same as our CAD block), closed by a 36 × 10.5 × 2 mm metal cover. The tip sits in an MMCX socket on a Ø6 mm PCB. A Ø12.1 disc seat implies a ~12 mm disc (inference). Our TIA board now adopts their 24.5 × 8.5 envelope, pocket and cover. This supersedes the 22 × 12 mm on-axis board from the earlier entry today. OPA140 and the DNP Cf are kept, because their 318 Hz band suits per-pixel step-and-check Z search, not our continuous loop. Correction: their ADC is an ADS8685, not the ADS8689 recorded in readout-feedback.md. [Reference](DESIGN/references/OpenSTM-preamp.md) · [TIA board](DESIGN/tia-board.md)

## 2026-12-03 | 12 mm disc and MMCX tip socket (user decisions)

User chose a 12 mm segmented buzzer disc and an MMCX tip socket, both following OpenSTM v3. The MMCX is a PCB jack on a Ø6 mm round PCB glued to the disc, with its shell at head ground. This supersedes the 27 mm buzzers in the BOM and the Mill-Max 8210 receptacle in system-layout.html. The Pt tip wire changes from 0.25 mm to 0.30 mm to suit the MMCX centre contact (0.3–0.4 mm per OpenSTM v2 docs). The OpenSTM STEP files give the preamp pocket as 25 × 9 × 2 mm on the back face below the Ø9.2 bore, so the TIA board must be ≤ 1.0 mm thick. CAD now shows the TIA board, cover, tip PCB and MMCX jack. BOM unchanged at £1442 inc VAT. [TIA board](DESIGN/tia-board.md) · [OpenSTM reference](DESIGN/references/OpenSTM-preamp.md) · [3D](DESIGN/stm-3d.html)

## 2026-12-03 | Disc and tip holder follow the Alexander guide (user decision)

The user will build the buzzer and tip assembly from John Alexander's disk-scanner guide: a Panasonic EFB-RD24C411 buzzer (about 24 mm per a distributor listing, datasheet unchecked, possibly obsolete) with the electrode scribed into four quadrants. It is glued between 9/16" steel washers, and the tip sits in an IC-socket pin on an insulating Plastruct tube standoff, contacted with silver paint. This supersedes the 12 mm disc and MMCX socket recorded earlier today. Our drive keeps the disc metal at ground, with the quadrants on Z±X and Z±Y. The guide instead drives the metal as Z, which would couple Z into the tip lead. Consequence: the 36 × 24 mm OpenSTM-sized scanner block no longer fits the disc, so it needs redesigning in the scan-head plan. The TIA board itself is unchanged. The guide's 2.5 kHz resonance (stated) supports a crossover of 500 Hz or below. Its "0.16 mm/V" Z figure is probably a units error and must be measured. BOM £1449 inc VAT. [Guide summary](DESIGN/references/Alexander-disk-scanner.md) · [TIA board](DESIGN/tia-board.md)

## 2026-12-03 | Scanner block resized for the Alexander disc

The user allowed departures from OpenSTM. The scanner block becomes 12 × 40 × 38 mm with the disc axis 19 mm above its bottom. It has a Ø30.5 × 1 mm recess for the 30 mm OD washer–disc–washer stack, a Ø17 through-bore, and the 25 × 9 × 2 mm TIA pocket below the bore under a 40 × 10.5 × 2 mm cover. The common base grows to 50 × 50 mm, and the coarse stage and sample rise 5 mm to stay on the tip axis (6.0 mm retract gap kept). Head height goes from about 32 to 46 mm. This supersedes the OpenSTM 10 × 24 × 36 mm block, the 45 × 45 mm base and the 45 × 45 × 31.5 mm core target. Washer and disc sizes are assumed (24 mm disc, 30/17 mm washers) until measured. [Scan head](DESIGN/scan-head.md) · [3D](DESIGN/stm-3d.html)

## 2026-12-03 | TIA BOM mapped to KiCad 10 stock libraries

Each TIA board part is mapped to a KiCad 10.0 stock symbol and footprint (local install). There is no stock symbol for the OPA140, OPA828 or OPA627, so `OPA1641` (same pinout) stands in. For BAV199 (SOT-23), `BAV99` stands in. The M1.4 mounting hole needs a custom 1.6 mm footprint, because the smallest stock hole is 2.1 mm. The optional FPC moves from THD0510-05CL-GF (no stock footprint) to TE 1734839-5. A U.FL output is added as an option. Change: op-amp pin 1 is left unconnected instead of tied to the guard, because it is offset trim on the OPA627. [TIA board](DESIGN/tia-board.md)

## 2026-12-03 | TIA BOM sourced from JLCPCB/LCSC

Every TIA part has an LCSC number: U1 OPA140AIDR C180436, R1 CRHV1206AF100MFKE5 C2076408, R2 C23185, R3/R4 C23182, C2/C3 C14860, C4/C5 C14663, C1 C1633 (DNP), D1 BAV199-7-F C155248 (DNP), U.FL C88373. The optional FPC returns to THD0510-05CL-GF (C283117) with a custom footprint, because TE 1734839-5 is discontinued and not at LCSC. Symbols and nets are unchanged. Found by web search 2026-12-03; Basic/Extended status and stock must be re-checked at order time. [TIA board](DESIGN/tia-board.md)

## 2026-12-03 | TIA schematic completed and board placed (no routing); board 28 mm long

The schematic gained TP6 (GND input pad), H2 (second M1.4 hole), GND symbols on H1, H2 and TP6, and PWR_FLAGs on +15V, −15V and GND. Test points are excluded from the BOM. ERC: 0 errors. The custom footprint `stm_tia:MountingHole_1.6mm_M1.4_Pad` (1.6 mm plated, 2.6 mm pad) is in a project library. All 19 footprints are placed on a 2-layer, 1.0 mm board; DRC schematic parity is clean. **The board is 28.0 × 8.5 mm, superseding OpenSTM's 24.5 × 8.5 mm** (calculated: the courtyards total about 188 mm², against 208 mm² of board at 24.5 mm). The scan-head pocket grows from 25 × 9 to 29 × 9 mm and still fits the 40 mm block under the 40 mm cover. The C1 (DNP Cf) courtyard overlap with R1 and U1 is accepted. Routing, the guard ring and the GND pour are not done. [TIA board § Layout](DESIGN/tia-board.md) · [Scan head](DESIGN/scan-head.md)

## 2026-12-03 | TIA C1 to 0402, board 8.7 mm tall, design rules into the project file

The DNP Cf (C1, 0.5 pF) is now 0402 (FH 0402CG0R5C500NT, LCSC C1544 per the JLC listing) instead of 0603 C1633. The 0603 placed between R1 and U1 overlapped R1's pads, so the earlier acceptance was wrong. Even an 0402 cannot fit in 8.5 mm (calculated: R1 courtyard 2.35 + C1 1.01 + SOIC courtyard 5.49, less 0.54 of SOIC overhang plus 0.3 mm edge clearance, gives 8.61 mm). The board is therefore 28.0 × 8.7 mm, and still fits the 9 mm pocket with 0.15 mm per side. R1 moved to y 1.175 and U1 to y 6.15. Design rules were only held in memory by the placement script, so KiCad had reverted them to its 0.5 mm edge default. They are now written into stm_tia.kicad_pro: 0.3 mm edge, 0.25 mm default track, and a TIP_IN_guard netclass at 0.4 mm. DRC is clean apart from three silk-clip warnings. The user's first track (TP1–R1-1) is preserved. Supersedes the 28 × 8.5 mm outline and the accepted C1 courtyard overlap. [TIA board § Layout](DESIGN/tia-board.md)

## 2026-12-03 | TIA board moved onto the block's back face across the bore (user decision, option C)

The user chose to mount the TIA board flat on the back face, across the bore, sized 32 × 12 mm, with the tip lead wrapping round the block as in the Alexander guide, four mounting holes and stock hole footprints. Changes:
- Board 32 × 12 × 1 mm with 4 × stock M2 Pad holes (H3 and H4 added to the schematic; the custom M1.4 footprint is no longer used). C1 is back to 0603 C1633.
- Layout regenerated: everything routes on F.Cu with B.Cu solid GND, including −15 V, which now runs as a bottom-edge bus under U1. DRC and ERC are clean (unrouted only).
- Head: a grounded metal cap of about 36 × 20 × 4.5 mm over the board and bore. The common base becomes 52 × 50 mm.

This supersedes today's 28 × 8.7 mm board, the C1 0402 change, the 29 × 9 pocket with its 40 × 10.5 cover, and the user's first track on the old placement. Assumptions:
- The cap is required, because of the 0.3 nA calculated pickup from 1 pF at 1 V, 50 Hz.
- The wrapped tip lead is unshielded along the block side until it is grooved and covered or made coax.
- The op-amp's 54 mW now sits directly behind the bore (thermal drift to check).

[TIA board § Layout](DESIGN/tia-board.md) · [Scan head](DESIGN/scan-head.md) · [3D](DESIGN/stm-3d.html)

## 2026-12-03 | TIA input cluster compacted; mounting holes to stock M2 ISO 7380 pads

At the user's request, the mounting holes changed from MountingHole_2.2mm_M2_Pad (Ø4.4 pad, 2.5 mm courtyard radius) to MountingHole_2.2mm_M2_ISO7380_Pad (Ø3.5 pad, 2.04 mm). This is the smallest stock M2 footprint with a pad; KiCad has no stock hole below M2. The holes are now at (2.1/29.9, 2.1/9.9). The freed space moves U1, R1 and C1 1 mm left and puts TP1 level with pin 2, 0.9 mm from its pad; the TIP_IN copper estimate falls from about 16 to about 9 mm. D1 sits between H1 and R1. DRC and ERC are clean (unrouted only). Supersedes the first option-C placement. [TIA board § Layout](DESIGN/tia-board.md)

## 2026-12-12 | BOTS/ and Claude skills now tracked in the public repo

At the user's request (moving development to a new machine with a plain `git clone`), `BOTS/` is no longer Git-ignored and is committed to the public `brentius/moleman` repository. The user was told the repository is public and chose this over a private submodule. The sol-loop, full-stop and llm-council skills are copied into `.claude/skills/` as project skills. AGENTS.md, CLAUDE.md and README.md were updated to match. KiCad's local history (`pcb/stm_tia/.history/`, its own nested Git repository) stays ignored; Git history replaces it. Supersedes the "BOTS is local-only / Git-ignored" rule in AGENTS.md. Assumption: nothing in BOTS/ is confidential (checked for keys, credentials and personal paths before commit).
