# OpenSTM v3 design review

Weilin Ma's OpenSTM puts the sample on the coarse stage and the tip on the fine scanner. Both mount to a common base. This distinction matters in a layout drawing because only the scanner has to generate the imaging raster. The reported core measures 45 × 45 × 31.5 mm, expanding to 65 × 65 × 55 mm with the housing. [Build paper, Fig. 2](https://arxiv.org/pdf/2310.05413#page=4)

| Choice | Reason and evidence |
| --- | --- |
| Piezo stack advances a sample carriage by stick-slip | The earlier stepper heated the structure and shifted the gap. OpenSTM's development log reports that thermally isolating the motor had already improved stability. The v3 stage removes that heat source. [Development record](https://github.com/Dimsmary/OpenSTM/blob/main/readme_eng.md#development-record) |
| A segmented buzzer carries the tip | Driving four electrodes together bends the disc in Z. Driving opposing electrodes differentially moves the tip laterally. One inexpensive disc provides all three fine axes. [Fig. 7](https://arxiv.org/pdf/2310.05413#page=11) |
| The approach changes speed using the current readout | A transient after each slider step becomes more pronounced near the surface. The controller uses it to slow down before the final Z search. Ma reports roughly one minute to establish tunneling. Friction-driven motion coupling through capacitance is the proposed explanation. [§6.4](https://arxiv.org/pdf/2310.05413#page=17) |
| The current amplifier sits behind the scanner | The OPA627 and 100 MΩ feedback resistor convert 1 nA to 100 mV in magnitude (calculated nominal gain). Metal shielding reduces pickup. A short tip-to-input connection also limits input capacitance (layout inference). [Figs. 6 and 8](https://arxiv.org/pdf/2310.05413#page=10) |
| Electronics use different resolutions for different jobs | Scanner commands, sample bias and current readout use 16-bit converters. Coarse motion uses a 12-bit DAC. The paper identifies cost versus resolution as the trade-off. An ESP32 handles instrument control and a Python host handles operation and recording. [§§3 and 5.2.3](https://arxiv.org/pdf/2310.05413#page=10) |
| A spring suspension supports a mass and a damped plate stack | The test setup used a 10 kg stone on four springs, then aluminium plates separated by fluororubber rings. The suspension isolates the head from floor motion and the rings add damping. The isolation footprint therefore extends beyond the microscope enclosure. [§5.1](https://arxiv.org/pdf/2310.05413#page=8) |
| Replaceable platinum tip and magnetic sample carrier | Cutting pure platinum simplifies tip preparation and platinum resists oxidation. The MMCX socket accepts the tip. Conductive silver paste connects the specimen to its removable carrier for biasing. [§5.5](https://arxiv.org/pdf/2310.05413#page=15) |

## Demonstrated performance

The repository records a progression from a two-plate prototype in v1, to current–distance and spectroscopy measurements in v2, to HOPG lattice imaging in v3. Figure 15 of the paper shows a raw 50 × 50 pixel image at 80 mV bias acquired in 657 ms, alongside its Fourier transform. Pixel count and drive voltage are given. A physical field width and current setpoint are unspecified in that caption. [Release history](https://github.com/Dimsmary/OpenSTM/blob/main/readme_eng.md#releases) · [Fig. 15](https://arxiv.org/pdf/2310.05413#page=20)

## Implication for the first STM layout

Draw the force path from the tip mount through the scanner block and common base back to the sample carriage. On the same section, draw the electrical path from the tip to the first amplifier and the clearance needed to exchange a tip or sample. This lets us evaluate stiffness, pickup and service access together before choosing the scanner dimensions. These are layout considerations for our project. Its component choices and performance targets remain open.
