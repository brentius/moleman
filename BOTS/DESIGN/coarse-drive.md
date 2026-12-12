# Coarse approach actuator and drive

Selected 2026-12-03. This supersedes the provisional coarse row in [readout-feedback.md](readout-feedback.md), which had an OPA454 on a +48 V boost rail.

## Reference: OpenSTM (literature)

From the OpenSTM paper ([arXiv 2310.05413](https://arxiv.org/pdf/2310.05413), §§1, 4, 5.3, 6.3; text extracted 2026-12-03):
- It uses Liao et al.'s magnet-preloaded stick-slip slider ([HardwareX 2022](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9133644/)). The piezo stack is glued to the base and a magnet loads the slide.
- Its BOM lists the stack as "AL1.65 × 1.65 × 5D-4F" (Taobao, 32.26 CNY) and the slide as "BSP715" (Taobao, 204 CNY).
- The coarse DAC is a 12-bit AD5721. The paper says "the control voltage does not exceed 15V".
- It runs a sawtooth only (low-resolution mode). The sample moves with the slow rise (ΔS1) and slips back on the fast fall. The software's Slider Amplitude parameter sets ΔS1.
- Approach runs fast, then slow, then a Z scan. It uses the current oscillation after each step as a distance cue, and reaches tunnelling in about 1 minute.

OpenSTM's Fig. 13 approach-transient traces were taken at |Vbias| = 10 V, which suggests a raised bias during approach (inference; the paper does not state the imaging-to-approach switch). The paper gives no thermal drift rate or warm-up time. It attributes stability to all-piezo motion with no heat source, after an earlier stepper heated the structure.

The AL1.65 part has no datasheet or Western distributor that I could find.

## Decision

| Item | Choice | Basis |
|---|---|---|
| Stack | PI PICMA PL022.31, 2 × 2 × 2 mm, stranded wires | PI US list price $55. UK price needs a PI quote |
| Rating | −20 to +120 V, 2.2 µm nominal travel, 25 nF ±20%, blocking force >120 N | PI PL0xx family table (literature). Confirm against the PL022.31 datasheet |
| Drive span | −12 V to +13 V bipolar, within the −20 V reverse limit | Uses the existing ±15 V rails; no high-voltage supply |
| ΔS1 | ≈0.4 µm at 26 V, about 16 nm/V | Calculated from the full-range figure, assuming linearity |
| Amplifier | OPA552FA (60 V, 200 mA, 24 V/µs), £6.07 at DigiKey UK | Quoted. A 10 Ω series resistor isolates the capacitive load |
| Fall time | ≈3.3 µs, limited by current (25 nF × 26 V / 0.2 A); 1.1 µs if slew-limited | Calculated. Confirm stick-slip on the bench |
| Waveform source | STM32H7 internal 12-bit DAC, timer and DMA | Same 12-bit resolution as OpenSTM |
| Travel time | 6 mm service stroke ≈ 20,000 steps at ~0.3 µm per net step, ≈20 s at 1 kHz | Estimated; net step is unmeasured |
| Imaging state | A normally closed (form B) reed relay, closed when unpowered, shorts the stack to ground after approach | At 16 nm/V, 1 mV of drive noise would move the sample about 16 pm, so the stack must sit shorted, not driven at 0 V |

Why the PL022 over the OpenSTM part: it has a datasheet, a co-fired ceramic-insulated design that tolerates humidity, a rated negative voltage range, and wired leads. Its 2 × 2 mm cross-section is close to the 1.65 mm proven in the same mechanism. It is 2 mm long against 5 mm, so it gives less travel per volt; the bipolar drive compensates. Fallback: buy the AL1.65 × 1.65 × 5D-4F through a Taobao agent for a like-for-like OpenSTM reproduction.

Why not larger stacks: PL033 is 75 nF and PL055 is 250 nF (same family table). They triple the flyback current for the same travel. Stroke scales with length, not cross-section.

## Open items

- PI UK quote and lead time.
- Slide: our MGN5/MGN7-class guide against OpenSTM's BSP715. Magnet preload and friction set the net step. Prototype the slide with a dummy sled and measure step size against amplitude and fall time.
- Short-circuit protection and stack discharge on power-down.
