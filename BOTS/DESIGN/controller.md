# Fixed controller enclosure

Three boards (revised 2026-12-03): a 120 × 144 mm rectangular main board with readout, drive and MCU zones; a 48 × 56 mm PSU board stacked 11 mm above the MCU zone; and the head TIA board. Walls, floor and lid are 2 mm thick. The main board sits 8 mm above the inner floor on spacers. The head-facing wall is +X; the opposite wall carries USB and the DC input. Details, parts and interconnect: [controller-boards.md](controller-boards.md). [Controller cutaway](stm-3d.html)

The signal loop runs from tip through the on-head TIA, then through the controller ADC, digital feedback, drive DAC and Z actuator. The USB host sets scan parameters and receives images. The MCU owns feedback timing. Route coarse drive and its return as a pair. Keep the measurement return adjacent to its signal. Plan chassis bonds at the connector panel and verify the complete return paths with the USB host attached.

The cutaway establishes placement and stacks the PSU 11 mm above the MCU zone, 40 mm from the readout zone, and leaves 3 mm to the walls. Final connectors, bend radii, shielding, dissipated power and required board heights remain open. Readout range, loop bandwidth and the STM32H7 processor choice are settled in [readout-feedback.md](readout-feedback.md).
