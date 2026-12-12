# Suspension and damping layout

All dimensions are nominal millimetres. The four vertical extension springs isolate the moving assembly from the frame. The elastomer interfaces between the plates provide dissipation. The design follows the published OpenSTM test arrangement. The frame, cradle, working lengths and clearances below are our proposed packaging dimensions. [OpenSTM §5.1](https://arxiv.org/pdf/2310.05413#page=8)

| Part | Layout dimension |
|---|---|
| Fixed frame | 360 × 360 footprint, 340 high. Use 20 × 20 profile. Four 300 uprights between top and bottom perimeter rails; each perimeter uses two 360 and two 320 rails. Two additional 320 top crossbars carry the spring anchors. |
| Spring centres | 260 × 260 square, vertically aligned. Upper anchor datum 320 above frame bottom. Loaded lower eye datum 100. Adjust anchors to level the loaded cradle. |
| Cradle | 280 × 280 × 4 aluminium, bottom at 86, with lower spring eyes at its corners. Clear to the inner frame planes by 20 per side. |
| Ballast | 250 × 250 × 60 granite, centred on cradle, top at 150. Capture ballast laterally on the moving cradle. |
| Damping stack | Three 200 × 200 × 10 aluminium plates. Four FKM rings under each, on a 150 × 150 square. Proposed ring OD 18, section 3.5, working height 3. Ring squeeze of 0.5 is a target to check under each layer's actual load. Loaded stack height 39, top at 189. |
| Scan head | 45 × 45 reference core on upper plate. Core top near 221. With the cover removed the central service path opens between the top crossbars, which have 240 clear between inner faces. |
| Electronics | Stationary controller envelope 130 × 155 × 86 beside the frame. Model assembly spans 514 × 360 in plan, excluding connectors, fingers and cable bends. |

## Vertical suspension calculation

Using assumed densities of 2670 kg/m³ for granite and 2700 kg/m³ for aluminium gives 10.01 kg ballast, 3.24 kg plates and 0.85 kg cradle. Allow 0.50 kg for the head, cover, retainers, rings, leads and moving fittings. Nominal moving mass is 14.60 kg. At 9.81 m/s², four equally loaded vertical springs carry 35.8 N each. OpenSTM reports 408 N/m per spring. Four in parallel give 1632 N/m and a calculated vertical natural frequency of 1.68 Hz. This one-degree-of-freedom estimate omits cable stiffness, rocking modes and elastomer dynamics.

Specify the spring by its **working point**: 35.8 N at 220 mm eye-to-eye, tangent rate 0.408 N/mm. For illustrative initial tension of 5 N, the working extension is (35.8 − 5)/0.408 = 75.5 mm, implying about 144.5 mm free eye-to-eye. Match a supplier load–length curve and hook geometry before fixing anchors. Four springs gain about 6 mm extension per additional kilogram of payload. Allow ±10 mm vertical adjustment and at least ±10 mm unobstructed normal motion. Keep the fixed frame and taut leads clear of the cradle. The drawn coils and eyes represent envelopes.

The bottom, middle and top sets of four rings support approximately 9.2, 6.5 and 3.9 N per ring respectively if the full 0.50 kg allowance is assigned to the head. Measure loaded heights and settling at the three loads before choosing hardness. Damping ratio, lateral stability, anchor strength and transmissibility await verification. Include a non-contact catch under the suspended cradle for a failed hook and a rigid docking support for service before a physical build; neither is detailed in this model.

[Superseding compact design](compact-isolation.md) · [Head and tip exchange](system-layout.html)
