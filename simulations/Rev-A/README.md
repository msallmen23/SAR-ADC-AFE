# Rev A · OPAx197

I used Rev A to establish the gain stage and ADC driver behavior. These Case 5 files came from the supplementary project folder. The 100 Ω case is a provisional reference with a specific bias, switch state and sample timing.

![Original Rev A LTspice schematic and transient measurement table](../../figures/rev-a-transient-schematic.png)

| Check at 100 Ω | Simulated result | Evidence |
|---|---:|---|
| Closed-switch unity crossover | 8.401808 MHz | [AC sweep log](Case5_U2_Iso_Resistor_Optimization.log), step 3 |
| Nominal phase / gain margin | About 63.63° / 16.38 dB | [Bode capture](../../figures/rev-a-closed-switch-bode.png), cursor-derived |
| Sample at 3.9999 µs | 3.00009036064 V | [Transient log](Case5_U2_Iso_Resistor_Transient.log), step 3 |
| Sample error / peak isolation current | +90.3606414795 µV / 26.03 mA | Same step. At 220 Ω peak current was 12.75 mA with +90.60 µV sample error. |

The [switch-closure capture](../../figures/rev-a-switch-closure.png) shows the isolation-resistor sweep transient near 3 µs, including the low-isolation stress case.

Open the [transient](Case5_U2_Iso_Resistor_Transient.asc) or [AC isolation-resistor sweep](Case5_U2_Iso_Resistor_Optimization.asc) in LTspice. Get the OPAx197 PSpice model (SBOMA34D) from [Texas Instruments](https://www.ti.com/product/OPA197) and place it beside the schematics as `OPAx197.lib`, matching the include's capitalization. See the [model notice](../THIRD-PARTY.md).
