# Power supply plan

Drafted 2026-12-03. This expands the "Power" line in [bom.md](bom.md) and the outer −Y board in [controller.md](controller.md). It supersedes the 24 V 60 W adapter assumption.

## Load budget

The quiescent currents are typical datasheet figures recalled from memory, not yet checked against current datasheets. The DAC8734 figure is an assumption. Design currents are about 1.5× the sum.

| Rail | Loads (typical) | Sum | Design |
|---|---|---|---|
| +15 V analogue | 4 × OPA2227 30.4 mA (8 channels: four electrodes, Z sum, bias buffer, spares); 2 × OPA828 11 mA; OPA552 7 mA + 0.65 mA average sawtooth (25 nF × 26 V × 1 kHz); DAC8734 10 mA (assumed); AD5761R 2 mA; REF5050 1 mA | 62 mA | 100 mA |
| −15 V analogue | Same, without the reference | 61 mA | 100 mA |
| +5 V analogue | ADS8699 AVDD about 5 mA | 5 mA | 30 mA |
| +3.3 V digital | STM32H723 at 550 MHz about 150 mA (estimate); ADuM3160 downstream side 15 mA; converter digital I/O and LEDs 10 mA | 175 mA | 300 mA |
| +5 V digital | 3.3 V LDO input; normally closed reed relay coil 10 mA (approach only) | 185 mA | 400 mA |

- **OPA552 flyback peaks:** 200 mA for about 3 µs. A local 100 µF reservoir supplies them, so the rail drops about 6.5 mV (calculated) and the LDO never sees the peak.
- **Electrode loads:** charging the buzzer segments at raster rates draws only microamps.
- **Input power (calculated):** 2.6 W analogue at 85% switcher efficiency plus 1.1 W digital at 88% gives 3.7 W, about 0.31 A at 12 V.
- **Dissipation:** about 0.6 W in LDOs (0.16 W per ±15 V LDO, 0.30 W in the 3.3 V LDO). The enclosure takes about 4 W in total.
- **Head heat:** the TIA dissipates 165 mW (5.5 mA × 30 V) on the scan head. Couple the op-amp thermally to the head base. The 30–60 min warm-up is an unquantified guess, not from OpenSTM, which reports no warm-up or drift figures. Measure drift against time after power-on.

## Architecture

```
12 V 25 W adapter (Mean Well GST25A12, Class II, floating output)
 └─ barrel jack → 1 A fuse → reverse-polarity P-FET → SMBJ15A TVS → common-mode choke + LC
     ├─ ADP5070 (SYNC = 2.4 MHz from STM32 timer)
     │   ├─ boost    → +17.5 V → LC → LT3045 → +15 V A ─┬→ analogue boards
     │   │                              └→ LT3045 → +5 V A (ADS8699)
     │   └─ inverter → −17.5 V → LC → LT3094 → −15 V A ─┘   ±15 V also to the head via harness, RC filtered there
     └─ sync buck (LMR33630 class, synced) → +5 V D → LDO → +3.3 V D (MCU, logic, ADuM3160 downstream)
PC USB VBUS → ADuM3160 upstream side only (the PC ground stays isolated)
```

Choices:
- **Proven regulator:** ADP5070 is the dual boost/inverting switcher OpenSTM uses with LDOs after it, per its readme. Its input is limited to 15 V, which is why the adapter is now 12 V instead of 24 V.
- **LDO headroom:** 2.5 V on the ±15 V LDOs keeps the LT3045/LT3094 rejection high. Their output noise is under 1 µV rms (datasheet class), far below the DAC and reference noise.
- **Switching frequency:** both switchers run at 2.4 MHz from the STM32 timer that also triggers the ADC. That is 24 × 100 kSPS, so switching ripple aliases to a constant offset rather than a moving tone. Spread-spectrum is off.
- **No high-voltage rail:** the coarse drive uses ±15 V (see [coarse-drive.md](coarse-drive.md)).

## Sequencing and safe states

- **Rail start-up:** ADP5070 enable and power-good hold the MCU in reset until both ±15 V rails are up. Schottky clamps from each rail to ground stop one rail pulling the other past ground.
- **DAC outputs at power-up:** DAC8734 resets to 0 V and AD5761R powers up with its output clamped. Confirm both in the datasheets. Firmware ramps the electrodes from 0 V and never steps them.
- **Coarse stack when unpowered:** a normally closed (form B) reed relay shorts the stack whenever it is unpowered or imaging. Energising the coil releases it for approach. This updates the plain reed relay in coarse-drive.md.
- **Power-down:** 1 MΩ bleed resistors on each electrode and the bias output discharge them.

## Grounding

- **Ground planes:** one solid ground plane per controller board, with analogue and digital parts placed in separate areas. Board-to-board connectors carry multiple ground pins.
- **Return point:** the power board's 0 V is the single return point for the adapter.
- **Chassis:** bonded to 0 V once, at the connector panel.
- **Harness to the head:** the shield ties to analogue ground at the controller end. At the head, the ±15 V feed passes a 10 Ω + 22 µF RC filter.
- **USB:** the ADuM3160 isolator breaks the loop through the PC's ground.

## Power board parts

| Part | Qty | £ ex VAT | Basis |
|---|---|---|---|
| ADP5070 boost/inverter | 1 | 4.50 | E |
| LT3045 (+15 V A, +5 V A) | 2 | 6.79 | Q, DigiKey UK LT3045EDD |
| LT3094 (−15 V A) | 1 | 7.00 | E |
| Sync buck, LMR33630 class | 1 | 2.50 | E |
| 3.3 V LDO, 500 mA | 1 | 0.80 | E |
| Inductors, Schottky diodes, clamps | 1 lot | 6.00 | E |
| Input protection: fuse, P-FET, TVS, CM choke, barrel jack | 1 lot | 6.50 | E |
| Bulk and polymer capacitors, ferrites | 1 lot | 8.00 | E |
| Mean Well GST25A12 12 V 25 W adapter | 1 | 21.03 | Q, Farnell UK |

## Open items

- Check every quiescent current against the current datasheets, especially DAC8734.
- Confirm ADP5070 sync range covers 2.4 MHz and the boost can reach 17.5 V at 100 mA from 12 V.
- Check the PSU board fits its 48 × 56 mm envelope, stacked over the MCU zone ([controller-boards.md](controller-boards.md)). If it does not, move the LDOs onto the main board.
- Measure ripple and noise on each rail with a 20 MHz bandwidth limit, and record the bandwidth.
