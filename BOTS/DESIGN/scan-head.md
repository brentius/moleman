# Scan head envelope (Alexander disc)

Drafted 2026-12-03. The user allowed departures from OpenSTM, so the head is resized around the Alexander disc and tip holder ([guide summary](references/Alexander-disk-scanner.md)). This supersedes the OpenSTM-sized 10 × 24 × 36 mm scanner block and 45 × 45 mm common base in [rough-layout.html](rough-layout.html) and the earlier CAD. Envelope only: there is no drawing yet. Model: `cad/assembly.py` → [stm-3d.html](stm-3d.html).

## Disc stack (assumed until parts are measured)

| Item | Value | Basis |
|---|---|---|
| Buzzer | Panasonic EFB-RD24C411 or equivalent, ~24 mm metal plate, 4 scribed quadrants | Guide; diameter from a distributor listing |
| Washers | 2 × 30 mm OD / 17 mm ID / ~2.8 mm, steel (SAE 9/16" ≈ 29.4 × 15.1 × 2.4 or DIN 125 M16 = 30 × 17 × 3) | Guide says 9/16"; sizes recalled, check the actual parts |
| Constraint | Washer ID must exceed the ceramic diameter so the ceramic can flex | Guide. **Measure the ceramic before choosing washers** |
| Insulation | Plastic tape between the disc and both washers | Guide |
| Metal plate potential | Head ground (quadrants carry Z±X, Z±Y) | Our drive scheme; departs from the guide, see tia-board.md |
| Tip holder | IC-socket pin in an insulating Plastruct tube standoff, ~3 mm long, silver-painted contact | Guide; length set by our layout |

## Scanner block

- **12 (X) × 40 (Y) × 38 (Z) mm** aluminium, sitting on the common base. The disc axis is 19 mm above the block bottom (base + 27 mm).
- **Front:** a Ø30.5 × 1 mm locating recess for the washer–disc–washer stack, glued in. The stack sits proud of the face by ~5 mm.
- **Through-bore:** Ø17 mm behind the ceramic, giving flex clearance and the route for the tip lead and electrode wires.
- **Back (option C, 2026-12-03):** the 32 × 12 × 1 mm TIA board is screwed flat across the bore with 4 × M2 tapped holes at ±13.5 mm (Y) and ±3.5 mm (Z) from the disc axis. A grounded metal cap of about 36 × 20 × 4.5 mm covers the board and the bore, with notches for the tip lead (+Y side) and the harness. This supersedes the 29 × 9 × 2 pocket with its 40 × 10.5 × 2 cover.
- **Wire grooves:** a groove in the rear washer and the tip lead wraps round the block's +Y side to the board's end pad (no slot). Electrode leads exit at the top, away from the tip lead.

## Knock-on changes

- **Common base** grows from 45 × 45 to 50 × 50 mm, then to **52 (X) × 50 mm** on 2026-12-03 so the 4.5 mm TIA cap stays on the base.
- **Coarse stage, sled and sample cassette** are raised 5 mm to keep the sample on the new tip axis. The tip-to-sample retract gap stays 6.0 mm. The front washer clears the coarse stage base by 0.9 mm in X (CAD; tight, so check it).
- **Head height** goes from ~32 to ~46 mm above the common base top. The head is still inside the plate stack's footprint. The OpenSTM-derived 45 × 45 × 31.5 core target no longer applies; the shell size follows this envelope.
- **Loop:** the guide states a ~2.5 kHz disc resonance, so target a Z crossover of 500 Hz or below. Its "0.16 mm/V" Z sensitivity is probably a units error; measure it.

## Open

- Measure the actual buzzer (metal and ceramic diameter, thickness) and the washers, then fix the recess, bore and block height.
- Tip-wire fit in the IC-socket pin (0.30 mm Pt may be loose).
- Detailed drawing for machining, and the scanner-cover/shell design.
