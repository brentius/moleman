# Controller boards: partitioning, parts and interconnect

Drafted 2026-12-03. **Revised 2026-12-03 to three boards** (user decision): a PSU board stacked on one rectangular main board, which holds the readout, drive and MCU zones, plus the head TIA board. This supersedes the four-board split of the first draft and the side-by-side L-shaped layout that followed it. This expands [controller.md](controller.md), which holds the board envelopes. Converter choices are in [readout-feedback.md](readout-feedback.md), the coarse drive in [coarse-drive.md](coarse-drive.md) and power in [power.md](power.md). It changes one earlier allocation: the sample-bias chain moves from the readout board to the drive board, so the readout board holds only the current path.

## Partitioning and placement

Inside the 130 × 155 × 86 mm box (inner about 126 × 151 mm); +X faces the head. Boards sit 8 mm above the floor on spacers.

| Board | Size | Position |
|---|---|---|
| Main board (4-layer) | 120 × 144 mm rectangle | On 8 mm spacers. The head edge carries the TIA SMA (−Y end), the HD15 and the bias SMA (+Y end). USB-C sits on the outer edge |
| PSU board (4-layer) | 48 × 56 mm | Stacked 11 mm above the MCU zone at the outer +Y end, on four M3 × 11 mm standoffs. Power passes through a 2×8 2.54 mm header/socket pair. Barrel jack on the outer wall |
| Head TIA board | about 17 × 7 mm | On the scanner block, next to the tip |

Fab cost follows the bounding rectangle, so the rectangle costs the same as the earlier L-shape with the same 120 × 144 mm bounds. The PSU board's nearest corner is 40 mm from the readout zone (calculated in the CAD model: 30 mm in X, 24 mm in Y, 11 mm vertical).

### Why the PSU goes on top

Reasons, strongest first:
1. **Removable for access.** Unplugging the PSU from the header exposes the whole main board, which is the board that needs probing. A main board on top would need unplugging and lifting, with every head connector, to reach the PSU underneath.
2. **Mechanical simplicity.** The large board fixes to the floor, with the head-wall connectors (SMA, HD15) and USB at a low, fixed height. The small board hangs off it on four standoffs.
3. **Heat.** The PSU's roughly 1.2 W (estimate) rises away from the main board instead of heating its underside 11 mm above. This effect is modest: the readout sits 40 mm away and box-wide warming dominates.

Shielding and separation are the same either way.

Cost: the PSU hides part of the MCU zone. Put the SWD header, buttons, LEDs and expansion header in the uncovered −Y half. Add power-input test pads so the main board can run from a bench supply with the PSU removed.

### Main-board zones

| Zone | Location | Contents |
|---|---|---|
| Readout | Head edge, −Y end, diagonally opposite the PSU | SMA input, protection, difference receiver, anti-alias filter, ADS8699 and its reference capacitor |
| Drive | Head edge, +Y end | AD5761R, DAC8734 and REF5050, Z-sum and electrode amplifiers, bias divider and filter, OPA552 and relay, HD15, bias SMA |
| MCU and USB | Full outer strip, 48 mm wide; the PSU sits over its +Y half | STM32H723, crystal, USB-C, ADuM3160, SWD, LEDs, expansion header. Parts under the PSU must be under 8 mm tall |
| Boundary strip | Between MCU and the head-side zones | Converter digital pins face the MCU and analogue pins face the head. No digital trace crosses the readout or drive zones |

- **Ground:** one unbroken ground plane on layer 2 under everything. Partitioning comes from placement, not from splits.
- **Under the PSU:** a ground pour on the main board's top layer and on the PSU board's bottom layer puts two ground layers between the switchers and the main board. Use shielded inductors and keep the ADP5070 switch nodes on the PSU board's top side.
- **Heat:** the PSU dissipates about 1.2 W (estimate: 0.6 W in the LDOs plus switcher losses). Above the main board, that heat rises away from the analogue zones. The OPA552 and relay sit at the far +Y end of the drive zone, away from the REF5050 and ADC.

## Block diagram

```
 HEAD TIA BOARD                 │ MAIN BOARD                                          │ PSU BOARD (stacked)
                                │                                                     │
 tip ─ MMCX ─ OPA828 TIA ───────┼─ SMA ▶ readout zone: receiver → AAF → ADS8699 ═SPI1═╗ │
        100 MΩ ║ guard          │                                                    ║ │
 ±15 V ◀─ RC filter ────────────┼─ HD15 ◀ drive zone ◀───── power cable ◀────────────╫─┼─ ±15/+5A/+5D/+3.3D
 scanner E1..E4 ◀───────────────┼─ HD15 ◀ summing amps ◀ AD5761R ◀═SPI2═╗            ║ │    ▲ SYNC 2.4 MHz
 coarse stack ◀─────────────────┼─ HD15 ◀ NC relay ◀ OPA552 ◀ DAC1 ─────╫────────────╢ │    │
 sample bias ◀──────────────────┼─ SMA  ◀ ÷5 + filter ◀ DAC8734 ◀═SPI3═╣            ║ │    │
 TMP117 (optional) ◀────────────┼─ HD15 I²C ◀───────────────────────────╫────────────╢ │    │
                                │        MCU zone: STM32H723 ════════════╝════════════╝─┼────┘
                                │        USB-C ─ ADuM3160 ─ PC; expansion header      │
```

## Readout zone

Only the tunnelling current path lives in this zone, with no DAC or drive signals.

| Function | Part | Notes |
|---|---|---|
| Input connector | SMA edge jack through the head-facing wall | Coax carries the TIA output. Shield to analogue ground |
| Input protection | 1 kΩ series + BAV199 low-leakage clamps to ±15 V | Survives cable hot-plug and crash transients |
| Receiver | OPA828 difference amplifier with LT5400 matched 10 kΩ network | Rejects ground offset between head and controller. Unity gain, so ±10.24 V full scale is unchanged |
| Anti-alias filter | Pole 1 across the receiver feedback (~20 kHz); pole 2 RC at the ADC input | 2-pole at about 20 kHz: above the 5–8 kHz TIA band, below 50 kHz Nyquist |
| ADC | ADS8699 (18-bit, 100 kSPS, ±10.24 V range, internal 4.096 V reference) | AVDD +5 V A, DVDD +3.3 V D. CONVST from the MCU timer; RVS (busy) back |
| Decoupling | 10 µF reference capacitor, 0.1 µF + 10 µF on each supply pin | Per datasheet layout |

The ADS8699's integrated front end has a high-impedance input, so no separate ADC driver is needed. Confirm the RC values against the datasheet's input model.

## Drive zone

| Function | Part | Notes |
|---|---|---|
| Z fine | AD5761R, ±10 V range, internal 2.5 V reference | Dedicated SPI2. Written every 20 µs loop cycle |
| Z offset, X, Y, bias | DAC8734 configured ±10 V, REF5050 5 V reference | SPI3. LDAC from an MCU timer so X and Y update together on raster ticks |
| Z sum | OPA2227 channel: Z = Zoff + Zfine/8 | 0.1%, 25 ppm/K thin-film resistors. Gain ratio sets the 38 µV fine step |
| Electrodes E1–E4 | 4 OPA2227 channels, each a sum/difference stage: Z±X, Z±Y | Firmware limits \|Z\| + \|X\| ≤ 13 V. 100 Ω series output, 1 MΩ bleed, clamps to rails |
| Bias | DAC8734 ch D → ÷5 precision divider → 2-pole ~1 kHz filter (2 OPA2227 channels) → SMA | ±2 V, 61 µV step. A separate coax to the sample. One OPA2227 channel spare |
| Coarse amplifier | OPA552 (DDPAK-7, with enable pin), gain ×7.6 with offset: 0–3.3 V in → −12 to +13 V out | Input from STM32 DAC1 on a short guarded trace. 10 Ω series. Disabled whenever the relay shorts the stack |
| Stack short | Normally closed (form B) reed relay across the stack, coil driven by a 2N7002 + flyback diode | Shorted when unpowered and during imaging |
| Head connector | HD15 D-sub on the head-facing wall | Carries E1–E4 + scanner ground, coarse pair (twisted, adjacent grounds), ±15 V + GND for the head, I²C to the optional TMP117 |

The drive circuitry was the densest of the old boards. In the 64 × 64 mm leg plus the shared strip it now has room for single-sided placement.

## MCU and USB zone

| Function | Part | Notes |
|---|---|---|
| MCU | STM32H723VGT6 (LQFP-100) | About 80 I/O is enough, and it is smaller than the ZGT6 (LQFP-144) |
| Clock | 25 MHz crystal → PLL 25/5 × 96 = 480 MHz SYSCLK, 240 MHz timer clock | 480 MHz is chosen over 550 MHz: 240 MHz divides exactly to 100 kHz (÷2400) and 2.4 MHz (÷100); 275 MHz does not |
| USB | USB-C receptacle (USB 2.0 FS) → USBLC6-2SC6 ESD → ADuM3160 → MCU OTG FS | PC side powered from VBUS. Isolation breaks the PC ground loop |
| Debug | 10-pin 1.27 mm SWD header | Also the programming path. Flashing real hardware needs your go-ahead |
| UI | 3 LEDs (power, loop locked, fault), reset and boot buttons | |
| Expansion header | 2×20 2.54 mm: SPI1–3, CONVST, RVS, LDAC, resets, DAC1, enables, I²C, 3.3 V, GND | 0 Ω links isolate the on-board STM32, so an external FPGA or dev board can drive the converters without a respin |
| SYNC | Timer output to the PSU board over the power cable | Drives both switchers |

### Peripheral plan

| Resource | Use |
|---|---|
| SPI1 (≤50 MHz) + DMA | ADS8699 read |
| SPI2 + DMA | AD5761R Z-fine write |
| SPI3 + DMA | DAC8734 X, Y, Zoff, bias |
| TIM1 CH1 | ADC CONVST at 100 kHz (÷2400) |
| TIM1-slaved timer | Power SYNC at 2.4 MHz (÷100), phase-locked to CONVST |
| TIM, every second conversion | 50 kHz control-loop tick: read ADC, run PI on log\|I\|, write Z fine |
| TIM + DMA → DAC1 | Coarse sawtooth samples |
| TIM output | DAC8734 LDAC at the pixel rate |
| GPIO | ADC reset, DAC resets, OPA552 enable, relay coil, LEDs |
| I2C1 | TMP117 at the head (read between frames only) |
| USB OTG FS | Host link, CDC or custom bulk endpoint |

## PSU board

As in [power.md](power.md). Stacked over the MCU zone. The 2×8 header pair carries +15 V ×2, −15 V ×2, +5 V A, +5 V D ×2, +3.3 V D ×2, SYNC (main → PSU), PGOOD (PSU → main) and five ground pins. The head ±15 V leaves the main board through the HD15.

## Head preamp board

Superseded 2026-12-03 by [tia-board.md](tia-board.md): OPA140AID (SOIC-8, 54 mW) replaces OPA828IDGN, on a 22 × 12 mm two-layer board, mounted components-inward over a pocket in the scanner block. That file also flags the readout-receiver protection imbalance described in the readout zone above.

## Interconnect summary

| Link | Cable | Contents |
|---|---|---|
| PSU ↔ main | 2×8 2.54 mm stacking header and socket, 11 mm stack, four M3 standoffs | ±15 V, +5 V A, +5 V D, +3.3 V D, five grounds, SYNC, PGOOD |
| Main → head | SMA–thin coax | TIA output |
| Main → head | HD15 multicore with overall shield; SMA coax for bias | Electrodes, coarse pair, head ±15 V, I²C; bias |
| Main → PC | USB-C | |

The ribbon cables between controller boards are gone. SPI runs on short internal traces, with 33 Ω series resistors kept at the MCU.

## Firmware-facing constants

- Loop at 50 kHz; latency under 25 µs from CONVST to Z-fine settled.
- Full scale ±10.24 V = ±102.4 nA at 0.1 V/nA; 18-bit step 0.78 pA.
- Z fine: 16-bit, ±1.25 V at the electrodes, 38 µV step. Re-centre Z offset when Z fine passes ±80% of its range.
- Electrode commands clamped to |Z| + |X| ≤ 13 V and |Z| + |Y| ≤ 13 V.
- Coarse: 12-bit DAC1 → −12 to +13 V. Relay closed and OPA552 disabled outside approach.

## Open items

- Placement study for the main-board zones before routing.
- Electrode sum/difference scaling, after the buzzer disc sensitivity is measured.
- Measure switcher noise in the current readings on the first prototype. If it is too high, add a shield can over the switcher or move the PSU board to the far end of the box on a short cable.
- Datasheet check of every pin function named here before the schematics.
