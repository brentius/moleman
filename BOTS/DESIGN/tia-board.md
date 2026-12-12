# Head TIA board: function, parts, dimensions and interface

Drafted 2026-12-03. This is the first board in the board-by-board plan. It supersedes the head preamp table in [controller-boards.md](controller-boards.md), which listed OPA828IDGN on a 17 × 7 mm board with an MMCX input. Readout range and loop bandwidth are unchanged from [readout-feedback.md](readout-feedback.md).

Value labels: **DS** = datasheet value (TI SBOS498F for OPA140, SBOS671D for OPA828, found 2026-12-03 through search extracts, so check them against the PDFs), **C** = calculated, **E** = estimate, **A** = assumption.

## What it does

The tunnelling current is 50 pA to 10 nA at the setpoint and can reach about 100 nA during approach and crashes. The board converts it to a voltage at the head, so that the only high-impedance node is a few millimetres long. Everything downstream is low impedance and insensitive to cable motion, triboelectric charge and pickup.

```
 sample (biased, ±2 V via bias coax)
   │  tunnel gap, ~0.1–10 GΩ
 tip ─ Mill-Max receptacle ─ ~6 mm flexible lead through block bore
   │
   ├────────[ 100 MΩ ]──────┬───── (optional Cf, DNP)
   │                        │
   └── − ┐                  │
         OPA140 ────────────┴── 49.9 Ω ── thin coax ──▶ main-board readout SMA
   ┌── + ┘                                   (shield = head ground reference)
  GND (scanner block = guard = shield)
```

- Transfer: **V_out = −I_tip × 100 MΩ = −0.1 V/nA** (C). Current flowing from the sample into the tip gives a negative output. With positive sample bias, conventional current flows sample → tip, so the output is negative. Feedback runs on log|I|, but firmware must use this sign for crash detection.
- The tip sits at virtual ground, within V_os of 0 V. The sample bias alone sets the gap voltage.
- An 18-bit ADC with a ±10.24 V input spans ±102.4 nA (C). The OPA140 output is rail to rail, so the TIA saturates at roughly ±145 nA (E, about 0.5 V headroom on ±15 V).

## Op-amp choice: OPA140AID, not OPA828

Two reasons drive the choice. Heat dissipated next to the scanner turns into drift, and the input pin must be guardable.

| | OPA140 (DS) | OPA828 (DS) | Effect here |
|---|---|---|---|
| Quiescent current | 1.8 mA typ, 2.0 max | 5.5 mA typ, 6.2 max | **54 mW vs 165 mW** on ±15 V (C), dissipated in the scanner block |
| Input bias current, 25 °C | ±0.5 pA typ, ±10 max | SOIC ±1 typ, ±8 max; HVSSOP ±0.2 typ, ±5 max | A fixed offset, subtracted by a zero-current measurement with the tip retracted |
| Voltage noise, 1 kHz | 5.1 nV/√Hz | ~4 nV/√Hz (recalled) | Negligible at this impedance (see noise) |
| Current noise, 1 kHz | 0.8 fA/√Hz | low fA (recalled) | Negligible next to 12.8 fA/√Hz from the 100 MΩ resistor |
| GBW | 11 MHz | 45 MHz | Both far exceed the needs of a 5–16 kHz TIA |
| Supply | ±18 V max, rail-to-rail output | ±18 V max | Both reach ±10.24 V on ±15 V |

The aluminium scanner block expands about 23 ppm/K, which is 230 nm/K over 10 mm (C). Steady heat sets a fixed offset, but changes in airflow modulate the gradient. Dissipating one third as much power reduces that coupling.

**Package: SOIC-8 (D), standard single op-amp pinout.** The OPA828's HVSSOP PowerPAD is tied to V− and sits under the package, about a millimetre from the −IN pin. That puts a −15 V surface under the 100 MΩ node, and 15 V across a 10¹² Ω surface path is 15 pA (C), which is 30% of a 50 pA setpoint. On a SOIC, −IN (pin 2) sits between NC (pin 1) and +IN (pin 3), and both can be held at guard potential. The same footprint also accepts OPA828ID, OPA627, OPA124 and ADA4627-1 as drop-in alternatives for comparison.

## Parts

Cross-checked 2026-12-03 against the KiCad 10.0 stock libraries installed on this machine (`%LOCALAPPDATA%/Programs/KiCad/10.0/share/kicad`). **Stock** = symbol and footprint exist as named. **Stand-in** = a stock symbol with an identical pinout; set Value/MPN to the real part. **Custom** = no stock footprint; make it in a project library under `pcb/`.

| Ref | Qty | Value | MPN | KiCad symbol | KiCad footprint | Status |
|---|---|---|---|---|---|---|
| U1 | 1 | OPA140AID | TI OPA140AID (alt. OPA828ID, OPA627AU) | `Amplifier_Operational:OPA1641` | `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` | Stand-in: no OPA140/OPA828/OPA627 symbol. OPA1641 has the same pinout (2 −, 3 +, 4 V−, 6 out, 7 V+, 1/5/8 NC) |
| R1 | 1 | 100M 1% | Vishay CRHV1206AF100MFKET (alt. Stackpole HVCB1206FKC100M) | `Device:R` | `Resistor_SMD:R_1206_3216Metric` | Stock |
| R2 | 1 | 49.9R 1% | generic 0603 | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | Stock |
| R3, R4 | 2 | 47R 1% | generic 0603 | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | Stock |
| C2, C3 | 2 | 10u 25V X7R | generic 1206 | `Device:C` | `Capacitor_SMD:C_1206_3216Metric` | Stock |
| C4, C5 | 2 | 100n 50V X7R | generic 0603 | `Device:C` | `Capacitor_SMD:C_0603_1608Metric` | Stock |
| C1 | (1) DNP | 0.5p C0G | generic 0603 | `Device:C` | `Capacitor_SMD:C_0603_1608Metric` | Stock |
| D1 | (1) DNP | BAV199 | Nexperia/Diodes BAV199 (SOT-23) | `Diode:BAV99` | `Package_TO_SOT_SMD:SOT-23` | Stand-in: same series-pair SOT-23 pinout. Join pins 1+2 to GND, pin 3 to INPUT (antiparallel clamp). Stock `BAV199DW` is the SOT-363 quad, which is not used |
| TP1–TP6 | 6 | TIP, OUT, SHIELD, +15V, −15V, GND | — | `Connector:TestPoint` | `TestPoint:TestPoint_Pad_1.5x1.5mm` (TIP: `TestPoint_Pad_1.0x1.0mm`) | Stock |
| H1–H4 | 4 | M2 | — | `Mechanical:MountingHole_Pad` | `MountingHole:MountingHole_2.2mm_M2_ISO7380_Pad` (stock, Ø3.5 pad to GND; the smallest stock M2 pad, for an ISO 7380 button head) | Stock. Was 2 × custom M1.4 until the back-face mount (2026-12-03) |
| J1 | (1) opt. | 5-pin FPC 0.5 mm | THD THD0510-05CL-GF (LCSC C283117) | `Connector_Generic:Conn_01x05` | custom, from the THD datasheet | **Custom footprint.** TE 1734839-5 (stock footprint) is discontinued |
| J2 | (1) opt. | U.FL output | Hirose U.FL-R-SMT-1 | `Connector:Conn_Coaxial_Small` | `Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical` | Stock. Alternative to soldering the coax to TP2/TP3, as OpenSTM's head connector board does |

Layout items with no BOM line: the guard ring (GND copper around pin 2, R1's input end and TP1, no solder mask) and the board outline. **Pin 1 stays unconnected** inside the guard ring rather than tied to it, because it is offset trim on the OPA627 and some alternatives. Pin 8 may be tied to the guard.

The board has 8 placed parts, 2 DNP footprints and 2 optional connectors. Parts cost about £6 plus a share of the PCB panel (E).

## JLCPCB / LCSC sourcing

Checked 2026-12-03 through web search of lcsc.com and jlcpcb.com listings (not a logged-in JLC parts-library check). Stock and Basic/Extended status change, so re-check them when ordering. Symbols, nets and footprints are unchanged except J1 (see below).

| Ref | MPN | LCSC # | JLC class | KiCad footprint | Note |
|---|---|---|---|---|---|
| U1 | TI OPA140AIDR | C180436 | Extended | SOIC-8_3.9x4.9mm_P1.27mm | |
| R1 | Vishay CRHV1206AF100MFKE5 (100 MΩ 1%, ±100 ppm/K, 1.5 kV) | C2076408 | Extended | R_1206_3216Metric | Alt. CRHV1206AF100MFKFT C5334329, CRHV1206AF100MFKET C5334351 |
| R2 | UNI-ROYAL 0603WAF49R9T5E class (49.9 Ω 1%) | C23185 | Basic | R_0603_1608Metric | Listing MPN shown as "0603WAF499JT5E"; confirm the value is 49.9 Ω |
| R3, R4 | UNI-ROYAL 0603WAF470JT5E (47 Ω 1%) | C23182 | Basic | R_0603_1608Metric | |
| C2, C3 | Samsung CL31B106KAHNNNE (10 µF 25 V X7R) | C14860 | not confirmed | C_1206_3216Metric | JLC lists the FNE variant as C307567 |
| C4, C5 | YAGEO CC0603KRX7R9BB104 (100 nF 50 V X7R) | C14663 | Basic | C_0603_1608Metric | |
| C1 (DNP) | FH 0603CG0R5C500NT (0.5 pF 50 V C0G) | C1633 | not confirmed | C_0603_1608Metric | Excluded from assembly; order loose for tuning. Briefly 0402 C1544 on 2026-12-03, reverted once the board grew |
| D1 (DNP) | Diodes Inc. BAV199-7-F | C155248 | Extended | SOT-23 | 5 nA at 75 V listed. Excluded from assembly |
| J2 (opt.) | Hirose U.FL-R-SMT-1(10) | C88373 | Extended | U.FL_Hirose_U.FL-R-SMT-1_Vertical | Listed "not recommended for new designs". C88374 is the (80) variant |
| J1 (opt.) | THD THD0510-05CL-GF | C283117 | Extended | **custom** (from datasheet) | Replaces TE 1734839-5, which TE lists as discontinued and LCSC does not carry. Same 5-pin 0.5 mm bottom-contact flip-lock; OpenSTM uses it |

TP1–TP6, H1/H2 and the guard ring are copper only, with no part to order. Every Extended part adds a JLC per-part loading fee (a few dollars each, recalled; check the current fee). Fitted Extended parts: U1 and R1, plus J1/J2 if used.

## Netlist

Defined 2026-12-03. Refs and pins as in the Parts table. KiCad pin numbers match the part pins (OPA1641 stand-in = OPA140; BAV99 stand-in = BAV199).

| Net | Connections | Notes |
|---|---|---|
| INPUT | TP1 (TIP), U1-2 (−IN), R1-1, C1-1 (DNP), D1-3 (DNP) | Shortest possible, no vias, no solder mask, inside the guard ring |
| VO | U1-6 (OUT), R1-2, C1-2 (DNP), R2-1 | Feedback is taken here, before R2 |
| OUT | R2-2, TP2, J2-1 (U.FL centre, opt.), J1-5 (opt.) | To the coax centre |
| GND | U1-3 (+IN), C2-2, C3-2, C4-2, C5-2, D1-1, D1-2 (DNP), TP3 (SHIELD), TP6 (GND), H1–H4, J2-2 (U.FL shell, opt.), J1-2, J1-4 (opt.), guard ring, back-side pour | Single ground; the coax shield is the head's reference to the controller receiver |
| +15V_IN | TP4, R3-1, J1-1 (opt.) | From the HD15 harness |
| +15V | R3-2, C2-1, C4-1, U1-7 (V+) | C4 at pin 7 |
| −15V_IN | TP5, R4-1, J1-3 (opt.) | From the HD15 harness |
| −15V | R4-2, C3-1, C5-1, U1-4 (V−) | C5 at pin 4 |
| (no connect) | U1-1, U1-5, U1-8 | Pin 1 inside the guard ring, unconnected (OPA627 offset trim) |

Off-board: tip lead (from the IC-socket pin) → TP1. Coax centre → TP2, braid → TP3. Harness +15 V → TP4, −15 V → TP5, GND → TP6. The optional J1 pin order (+15, GND, −15, GND, OUT) copies OpenSTM.

Layout: put TP1, R1's input end and U1 pin 2 together at the pin-1 end of U1. Route VO from pin 6 around that same end to R1-2, so no other trace passes near INPUT. U1-3 (GND) next to pin 2 forms part of the guard.

## Mechanics and dimensions

Revised 2026-12-03 to follow OpenSTM v3's board and pocket ([OpenSTM-preamp.md](references/OpenSTM-preamp.md)), now in the resized scanner block of [scan-head.md](scan-head.md) (12 × 40 × 38 mm). This supersedes the 22 × 12 mm on-axis board proposed earlier the same day.

- **Board: 32 × 12 mm, ≤ 1.0 mm FR4, 2 layers, ENIG** (option C, user decision 2026-12-03). It is screwed flat on the scanner block's back face, centred on the bore axis and spanning the Ø17 bore. This supersedes the pocket designs: 28 × 8.7 / 28 × 8.5 mm in a 29 × 9 pocket, and OpenSTM's 24.5 × 8.5.
- **Mounting:** 4 × M2 through stock Ø2.2 plated holes (Ø3.5 ISO 7380 GND pads, so use M2 button-head screws) at the board corners, at (2.1, 2.1), (2.1, 9.9), (29.9, 2.1) and (29.9, 9.9) mm. That is 27.8 × 7.8 mm centres, ±13.9 mm from the bore axis, so the tapped holes clear the Ø17 bore by about 4.5 mm of metal. The screws bond board GND to the block. The B.Cu GND pour faces the block and closes the back of the bore. The component side faces outward under a grounded metal cap, about 36 × 20 × 4.5 mm and fixed to the block. The cap is required: 1 pF of stray coupling to 1 V at 50 Hz injects about 0.3 nA (calculated). The stack sits about 4.5 mm proud of the back face (1 mm board, 1.75 mm SOIC, cap), so the common base grows 2 mm at the back to 52 × 50 mm.
- **Tip lead:** Alexander-style. It leaves through a groove in the rear washer, wraps round the block's side (+Y in the CAD; the left end as seen from behind) and crosses the left edge and lands on TP1, 5 mm in from the edge and level with U1 pin 2. Use fine flexible wire (38–40 AWG stranded or 0.1 mm enamelled Cu) with a slack loop at the disc. The run along the block side is outside the cap and unshielded, so keep it in a shallow groove covered by a cap flange, or use thin coax with its braid on GND. Keep it away from the electrode leads, which exit on the opposite side or the top.
- **Guard:** the input node (pin 2, R1 end, TIP pad) sits inside a bare-copper ground ring with no solder mask. Wash out the flux.
- **Wiring out:** solder pads (OUT, shield, ±15 V, GND) at the far end. An optional 5-pin 0.5 mm FPC footprint (OpenSTM uses THD0510-05CL-GF) allows a plug-in harness. Strain-relieve on the head base.
- Fab: panelise with the main board order. Order 5 or more.

## Interface (TIA ↔ main board, TIA ↔ head)

| Item | Value | Basis |
|---|---|---|
| Gain | −0.1 V/nA ±1% (R1 tolerance; calibrate once) | C |
| Output range | Linear to about ±14.5 V; the ADC clips at ±10.24 V (±102.4 nA) | E/C |
| Output impedance | 49.9 Ω | — |
| Bandwidth (−3 dB) | 5.3 kHz at 0.3 pF stray, 8 kHz at 0.2 pF, 16 kHz at 0.1 pF | C, stray capacitance assumed |
| Stability | Minimum Cf √(C_in / 2πR·GBW) = 0.05 pF for C_in = 15 pF (A). Stray capacitance alone exceeds it | C |
| Noise, tip retracted | 12.8 fA/√Hz from R1 (295 K), op-amp terms < 2.5 fA/√Hz below 5 kHz → **0.41 pA rms in 1 kHz**, 0.72 pA in 3 kHz | C |
| Noise at 1 nA | Tunnel shot noise √(2qI) = 17.9 fA/√Hz dominates → about 0.70 pA rms in 1 kHz, SNR about 1400 | C |
| Zero-current offset | I_B ±0.5 pA typ, ±10 max at 25 °C; it doubles about every 10 K | DS / literature rule |
| Supply | ±15 V from the HD15, 1.8 mA per rail (2.0 max) | DS |
| Dissipation | 54 mW typ | C |
| Cable | Thin coax (RG178 class, about 95 pF/m recalled), 0.3–0.5 m through the compliant harness | E |
| Head ground | Scanner block = TIA ground = coax shield = HD15 scanner ground, bonded at the board. The sample seat is insulated and biased | — |

## Issues this raises for other boards

1. **Readout receiver gain and CMRR (main board, readout zone).** controller-boards.md puts a 1 kΩ protection resistor in series with the signal ahead of a 10 kΩ LT5400 difference amplifier. That adds about 9% gain error (C). Worse, it unbalances the bridge, because the shield leg has no matching 1 kΩ, and that wrecks the CMRR the receiver exists for. Fix it in the main-board plan: put matched protection resistors in both legs, or buffer both legs (OPA2140) before the difference stage. The receiver must also treat the coax shield as its reference input, not tie it to local ground.
2. **Crash current (drive zone, bias output).** Add at least 10 kΩ in series with the bias output (C: 200 µA maximum into a crashed tip from ±2 V; ≤ 0.1% error with a ≥ 10 MΩ junction). With that resistor the TIA input needs no clamp.
3. **Electrode-to-tip capacitive pickup (scan head).** The tip lead sits next to electrodes swinging up to ±13 V. If 0.05 pF couples a 20 Vpp, 10 Hz triangle (400 V/s), it injects a ±20 pA square wave in step with the raster (C, coupling capacitance assumed). The disc's brass layer must be at head ground and face the tip side. Route electrode wires away from the bore. Then measure with the tip retracted while rastering.
4. **Disc and tip holder: decided 2026-12-03, John Alexander's guide** ([reference](references/Alexander-disk-scanner.md)). A ~24 mm buzzer (Panasonic EFB-RD24C411, possibly obsolete) sits between 9/16" steel washers, with the tip in an IC-socket pin on an insulating Plastruct tube standoff. This supersedes the 12 mm disc and MMCX choices made earlier the same day. The scanner block was resized for it ([scan-head.md](scan-head.md)); the board (then 24.5 × 8.5 mm, ≤ 1.0 mm) was unchanged; it became 28.0 mm at layout.
5. **Grounding the disc.** The guide calls the stainless disc the Z electrode. Our drive (controller-boards.md) instead grounds the disc metal and puts Z±X, Z±Y on the quadrants, as OpenSTM does. Keep ours: a grounded plate between the electrodes and the tip lead acts as a shield. A driven plate next to the tip standoff would couple the Z feedback signal straight into the TIA input. The tip-to-preamp lead runs in a washer groove; keep it short and away from the electrode wires. Check that the tip wire fits the IC-socket contact (machined contacts typically grip about 0.4–0.5 mm leads; recalled, not verified), because 0.30 mm Pt may be loose.
6. **Bandwidth versus OpenSTM.** OpenSTM fits 5 pF across 100 MΩ (318 Hz). That suits its per-pixel step-and-check Z search, but not our continuous 300 Hz–1 kHz crossover loop. Keep C1 as DNP and decide from the measured step response. If noise pickup forces a narrow band, the loop crossover must come down with it.

## Verification plan (first prototype)

1. Bench, before fitting to the head: inject current through a 1 GΩ resistor from a DAC step. Check the gain sign, gain and step response (ring → fit C1). Measure noise with the input open, inside a closed metal box, and record the bandwidth.
2. On the head, tip retracted: zero-current offset and drift over 1 h with the head temperature logged. Raster X/Y at full amplitude and measure capacitive pickup.
3. Only then close the loop.

## Open

- Confirm every DS value and the OPA140 input capacitance against the PDFs. Confirm the CRHV1206 price.
- Scan-head CAD: drawn in cad/assembly.py with the resized block. Final pocket and bore dimensions wait on measuring the actual buzzer and washers.
- Choose an exact coax part and whether it is bundled inside the HD15 shield or run separately.

## Layout (placement only, 2026-12-03, option C 32 × 12, compact input)

KiCad project `pcb/stm_tia/`, generated by a placement script (session scratchpad `pcb_place.py`; positions below are the record). It has no tracks or pours. Coordinates are in mm from the top-left corner, component side up as seen from behind the block; the board centre (16, 6) sits on the bore axis. Revised the same day at the user's request: the TIP_IN run was too long, and the M2 Pad holes too big. Smaller ISO 7380 pads let the input cluster move left, and TP1 now sits 0.9 mm from pin 2's pad (it was about 6 mm). The estimated TIP_IN copper total drops from about 16 mm to about 9 mm. This supersedes the earlier option-C, 28 × 8.7 and 28 × 8.5 placements.

| Zone | Parts (x, y, rotation) |
|---|---|
| Corners | H1 (2.1, 2.1), H2 (2.1, 9.9), H3 (29.9, 2.1), H4 (29.9, 9.9): stock M2 ISO7380 pads, GND |
| Input (left) | TP1 TIP (5.2, 6.315), level with pin 2; D1 DNP (5.95, 2.2, 270°), pin 3 at (5.95, 3.14); R1 100M (10.05, 1.48): pad1 (8.59, 1.48); C1 DNP 0603 (10.05, 3.43): pad1 (9.28, 3.43); U1 (10.05, 6.95): pin 2 (7.58, 6.32), pin 3 (7.58, 7.59), pin 4 (7.58, 8.86), pin 6 (12.53, 7.59), pin 7 (12.53, 6.32); C5 100n (5.2, 9.0, 90°), −15V pad (5.2, 9.78) |
| +15 V (top row) | C2 10u (15.0, 1.7, 180°), +15V pad right; R3 47R (18.9, 1.7, 180°); TP4 +15V_IN (21.8, 1.7); TP6 GND (24.4, 1.7) |
| Middle | C4 100n (15.45, 5.3) at pin 7; R2 49.9R (15.45, 7.6) from pin 6; TP2 OUT (18.3, 7.6); TP3 SHIELD (20.9, 7.6); TP5 −15V_IN (23.5, 7.6) |
| −15 V (bottom row) | C3 10u (18.2, 10.2, 180°), −15V pad right; R4 47R (22.4, 10.2, 180°) |

DRC with schematic parity: 0 errors and 0 warnings, except unconnected items (not routed). ERC: 0. Rules in stm_tia.kicad_pro: 0.3 mm copper-to-edge; Default netclass 0.2 mm clearance, 0.25 mm track; TIP_IN_guard netclass 0.4 mm.

Routing plan (everything on F.Cu; B.Cu is solid GND):
- **TIP_IN:** TP1 → pin 2's outer end, a 0.9 mm straight. R1-1 → C1-1 → left to D1-3 → down x ≈ 6.0 to TP1, staying left of NC pin 1 (pad x 6.6–8.55). No vias; the F.Cu GND fill at 0.4 mm is the guard.
- **VO:** C1-2 and R1-2 → down under the SOIC body (x ≈ 10.8) → pin 6's inner end. Pin 6's outer end → R2-1.
- **+15V:** pin 7 → C4-1 → up between C2 and C4 to C2-1 → R3-2. R3-1 → TP4.
- **−15V:** R4-2 → C3-1 → a bus along the bottom edge at y ≈ 11.5 (under C3-2 and U1, whose pads end at 9.16) → C5-1 and pin 4. R4-1 → TP5.
- **OUT:** R2-2 → TP2.
- **GND:** one via at each of C2-2, C3-2, C4-2, C5-2, D1-1/2, U1-3, TP3 and TP6. H1–H4 join both layers.
- **Free space** for an optional U.FL: about x 25–27.5 between H3/H4, and the lower right.
