# Figures

| Figure | What to look for |
|---|---|
| [Rev A transient schematic](rev-a-transient-schematic.png) | Original Case 5 capture from the project folder. The log panel shows the four isolation-resistor settings in sweep order. |
| [Rev A Bode capture](rev-a-closed-switch-bode.png) | Original closed-switch 100 Ω AC capture. The near-unity and near-180° cursors support the margin estimates. |
| [Rev A switch closure](rev-a-switch-closure.png) | Original swept transient capture. The largest excursions occur around switch closure in the low-isolation stress case. |
| [Rev B final grid setup](rev-b-final-grid-setup.png) | Original LTspice capture of the circuit and final grid. Use the archived schematic and log for the executed sample-time expression. |
| [Rev B earlier setup](rev-b-earlier-setup.png) | Original earlier setup showing discrete timing and capacitor lists with fixed acquisition timing and temperature. |
| [Rev B resistor sweep margin](rev-b-resistor-margin.png) | Original 6M.1 log capture. Step 7 is the tightest case at about 2.71% remaining margin. |
| [Rev B resistor sweep samples](rev-b-resistor-samples.png) | Original 6M.1 log capture with sample voltages, timestamps and absolute errors. |
| [Timing heatmaps](timing-heatmaps.png) | Supplied log-derived plot. Each cell is the maximum of 16 corners. The outlined cell contains step 1167. |
| [Distribution and margins](regression-distribution.png) | Supplied log-derived plot. Corner 14 has the largest absolute error. The progression panel compares runs with different sweep domains. |

Screenshot redactions cover personal identifiers. The plots summarize LTspice tables.

## Rev B worst-case sampling waveform

![Worst-case ADC sample waveform showing switch closure and +175.9 µV error at the sample instant](rev-b-worst-case-sampling.svg)

I extracted this trace from the archived LTspice waveform for final sweep step 1167. The left panel shows the ADC sampling capacitor charging after the switch closes. The right panel shows the signed error against the 3.000 V target. At 8.8999 µs the ADC node was 175.9 µV above target, within the ±402.8 µV limit. [Worst-case calculation](../docs/design.md#worst-case-from-the-final-log)

## Rev A buffer loop gain and stability

I used AC injection in the OPAx197 buffer feedback loop to check how the ADC switch state affected stability with a 100 Ω isolation resistor. The near-0 dB cursor gives the unity-gain crossover and the phase used to estimate phase margin. The cursor near −180° gives the gain used to estimate gain margin.

| ADC switch | Unity-gain crossover | Phase margin | Gain margin |
|---|---:|---:|---:|
| Open | 8.90 MHz | 62.7° | 15.7 dB |
| Closed | 8.40 MHz | 63.6° | 16.3 dB |

Closing the switch lowered crossover by about 5.5% while phase margin stayed near 63°. These simulated margins apply to the Rev A OPAx197 buffer with 100 Ω isolation. The final Rev B design uses OPAx189 and 47 Ω.

<details>
<summary>Open-switch loop gain and phase-margin cursor</summary>

![LTspice Bode plot and Rev A AC test schematic with the ADC switch open and the cursor near unity gain](rev-a-open-switch-loop-gain.png)

</details>

<details>
<summary>Closed-switch phase and gain margins</summary>

![LTspice Bode plot and Rev A AC test schematic with the ADC switch closed and cursors near unity gain and minus 180 degrees](rev-a-closed-switch-phase-margin.png)

</details>

## Component references

- Rev A buffer — [TI OPAx197 datasheet](https://www.ti.com/lit/ds/symlink/opa197.pdf)
- Rev B precision amplifier and buffer — [TI OPAx189 datasheet and product information](https://www.ti.com/product/OPA189)
