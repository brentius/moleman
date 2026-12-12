# Readout range, feedback bandwidth and controller processor

Status: proposed and selected 2026-12-03. Supersedes the open "readout range and bandwidth" item in [controller.md](controller.md).

## Reference designs (literature/source-derived)

| | OpenSTM (Ma) | Berard |
|---|---|---|
| TIA | OPA627, 100 MΩ ∥ 5 pF (0.1 V/nA, 318 Hz; [schematic](references/OpenSTM-preamp.md)) | OPA124, 100 MΩ, no added Cf; OPA828 in later builds |
| ADC | ADS8685 16-bit SAR (EasyEDA schematic; earlier recorded as ADS8689 from firmware), firmware sets ±2.56 V range → ±25.6 nA FS, LSB 0.78 pA (calculated) | LTC2326-16 16-bit, fed by LT1469; "up to 100 nA" |
| Scanner DAC | AD5761 16-bit; 12-bit AD5721 for coarse | DAC8814 16-bit + sigma-delta dithering (~20-bit effective), ±15 V direct drive, ~2 µm travel |
| Processor | ESP32 (ESP-IDF) | Teensy 3.1, later Teensy 4.1; says he would prefer an FPGA next time |
| Z control while imaging | Per pixel: step Z until \|I\| exceeds target, then retract (search, not continuous PI). PID exists only in the approach routine, paced by FreeRTOS delays | Timer-driven PI loop on log(I) via a 2^16-entry lookup table; rate not stated |
| Operating point | 50 × 50 px in 657 ms at 80 mV (≈263 µs/px, calculated) | 1 nA, 50 mV; 128 × 128 px; 0.5–2 Hz lines for >500 nm scans, ≥10 Hz for <10 nm |

Sources: OpenSTM firmware `HardwareCode/MainControl_ESP_IDF/src/hardware/adda.c` (range code 4) and `ScanHandle.c` (`scan_cc_extend`), fetched 2026-12-03 from main; [OpenSTM paper](https://arxiv.org/pdf/2310.05413); [Berard electronics](https://dberard.com/home-built-stm/electronics/), [software](https://dberard.com/2015/10/15/stm-software/), [scans](https://dberard.com/home-built-stm/stm-scans/). Berard loop rate and ADC sample rate are not stated.

## Decision: readout range

- TIA: 100 MΩ, 0.1 V/nA, at the head (unchanged). Precision JFET/CMOS op-amp, OPA828 class.
- Operating setpoint range 0.05–10 nA, nominal 1 nA.
- ADC: 18-bit SAR with integrated ±10.24 V input range (ADS8699 class, 100 kSPS). Full scale ±102 nA (calculated) catches approach and crash transients without clipping, like Berard; LSB 0.78 pA matches OpenSTM's resolution with 4× its headroom. A 16-bit ADC on the same range would give a 3.1 pA LSB, 6% of a 50 pA setpoint — rejected.
- Linearise in firmware: feedback acts on log|I| (Berard's approach), so loop gain is uniform across setpoints.
- Noise floor (calculated, 295 K): 100 MΩ Johnson noise is 12.8 fA/√Hz, 0.40 pA rms in 1 kHz and 0.70 pA in 3 kHz. The 18-bit LSB sits at that floor. Op-amp current noise, input capacitance and pickup will add; measure with the tip retracted and record bandwidth.

## Decision: feedback bandwidth

The loop is limited by the TIA and the scanner mechanics, not by the processor.

- TIA bandwidth target ~5 kHz. 100 MΩ with 0.2–0.3 pF stray feedback capacitance gives 5.3–8.0 kHz (calculated, stray assumed). No deliberate Cf unless the measured response peaks.
- Scanner resonance: piezo buzzer disc and tip carrier unmeasured; assumed low kHz. Measure before tuning.
- Z-loop unity-gain crossover target: 300 Hz–1 kHz, below both of the above with phase margin.
- Loop update rate: 50 kHz fixed, timer-triggered (50–150× crossover). Latency budget (ADC conversion + SPI + compute + DAC write and settling) < 25 µs, costing < 9° phase at 1 kHz. Revised 2026-12-03 from < 10 µs: ADS8699 cycle (10 µs at 100 kSPS) plus AD5761R settling (several µs, datasheet to confirm) cannot meet 10 µs.
- Imaging check: 128 px lines at 10 Hz bidirectional need 2.6 kpx/s, i.e. ~385 µs/px; a 1 kHz loop settles within that. 128 × 128 at 2 Hz lines takes ~64 s.

## Decision: STM32 instead of FPGA

Selected by the user 2026-12-03: STM32H7 (H723/H743 class, 480–550 MHz Cortex-M7 with FPU, DMA, high-speed SPI, USB). A 50 kHz PI loop with SPI ADC and DAC transfers uses a small fraction of its time budget; both reference builds image atoms on slower MCUs.

UK prices found 2026-12-03 (single unit, ex VAT, indicative; check live before ordering):

| Option | Price | Note |
|---|---|---|
| NUCLEO-H723ZG | £24.14 (RS UK) | Dev board; a bare H7 on our own PCB is cheaper still |
| Digilent Cmod A7-35T (Artix-7) | £74.04 (DigiKey UK) | Still needs USB/host bridge and HDL work |
| Red Pitaya STEMlab 125-14 | £351.60 starter kit (DigiKey UK) | 14-bit ±1 V converters fit poorly; extra 16/18-bit ADC/DAC still needed |

Saving versus a minimal FPGA board is ~£50 (~3% of the £1500 budget); versus Red Pitaya ~£330. The FPGA would mainly buy deterministic sub-µs latency, parallel lock-in for dI/dV spectroscopy and MHz-rate loops, none of which the ~1 kHz mechanically limited loop needs. Low-kHz lock-in for spectroscopy is feasible on the H7.

Reversibility: keep all converter and drive interfaces on SPI with a defined connector on the MCU/USB board, so a later FPGA module can replace that board without changing the analogue boards.

## Open items

- ADS8699 priced £7.71 (DigiKey UK, 2026-12-03). DACs chosen below.
- Measure TIA step response and scanner resonance on the prototype; then set crossover.
- BOM: [bom.md](bom.md).

## Decision: drive DACs (2026-12-03)

Low-voltage scanner drive, as both references: OpenSTM drives the scanner from AD5761 + OPA2227 on ±12 V rails; Berard drives ±15 V with no HV amplifier. No high-voltage scanner amplifier.

| Channel | Part | Range and resolution (calculated) | Why |
|---|---|---|---|
| Z fine (feedback output) | AD5761R, own SPI chip-select | ±10 V, summed at 1/8 → ±1.25 V window, 38 µV LSB | Only channel written every loop cycle; window gives ~19-bit effective Z resolution |
| Z offset | DAC8734 ch A | ±10 V, 305 µV LSB | Firmware re-centres when Z fine nears its rails (classic coarse+fine Z) |
| X, Y raster | DAC8734 ch B, C | ±10 V, 305 µV LSB | Sigma-delta dithering (Berard) available for small scans |
| Sample bias | DAC8734 ch D, ÷5 divider + buffer | ±2 V, 61 µV LSB | Covers 10 mV–2 V operating bias |
| Coarse stick-slip | STM32H7 internal 12-bit DAC → OPA552 on ±15 V | −12 to +13 V sawtooth into a PI PL022.31 stack | Superseded 2026-12-03: see [coarse-drive.md](coarse-drive.md) |

Four OPA2227-class summing amplifiers form the electrode voltages Z±X, Z±Y. Scale so the worst-case sum stays inside about ±13 V on ±15 V rails; firmware clamps the commands.

Z resolution with an assumed 10–50 nm/V disc sensitivity (unmeasured): 0.4–1.9 pm per Z-fine LSB. HOPG corrugation is tens of pm.

Rejected: AD5781 18-bit for Z (£48.40 vs £11.12, DigiKey UK 2026-12-03), because the summed window gives similar resolution at the loop's working point. Four separate AD5761R (£44.48) vs one DAC8734 (£36.56): the quad saves board area and chip selects.

Open: buzzer disc Z/XY sensitivity, DAC glitch energy at the summing node.
