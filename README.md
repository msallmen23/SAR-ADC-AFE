# 12-bit SAR ADC analog front end

I developed an analog front end to turn a 0–1 V sensor signal into a 0–3 V input for a modeled 12-bit SAR ADC with a 3.3 V reference. I used LTspice to check whether the voltage on the sample capacitor meets a half-LSB error budget at the end of acquisition.

**Rev B passed 1,296 of 1,296 simulated cases.** The largest absolute sample error was **175.88779204 µV** against a **402.83203125 µV** limit. That leaves **226.94423921 µV** of headroom, or **56.34%** of the half-LSB budget.

## Circuit and design decisions

```mermaid
flowchart LR
    A["0–1 V sensor"] --> B["Input filter<br/>680 Ω · 150 pF"]
    B --> C["U1 OPAx189<br/>Gain of 3 · 10 pF feedback capacitor"]
    C --> D["U2 OPAx189<br/>Unity-gain driver"]
    D --> E["47 Ω isolation<br/>680 pF nominal reservoir"]
    E --> F["Modeled ADC switch<br/>10 Ω on-resistance"]
    F --> G["20 pF sample capacitor<br/>Evaluate V_ADC here"]
```

I used OPAx197 in Rev A to establish gain, stability and acquisition behavior. In Rev B I moved both stages to OPAx189 to address the offset budget. I kept the gain at three, reduced the feedback resistor values by 10×, and increased the feedback capacitor by 10× to preserve the 20 ns feedback time constant. I checked the 47 Ω isolation resistor and reservoir with switched-load transients because their effect on recovery depends on the driver and acquisition timing.

The isolated offset and resistor sweeps passed, yet the first combined sweep failed one of 48 cases. That failure occurred at 6 µs of pre-settling and exceeded the half-LSB limit by 5.02 µV. I tightened the timing window and swept it jointly with acquisition time, reservoir capacitance, temperature and static corners.

## Rev B results

| Temperature | Simulated passes | Worst step | Peak absolute error |
|---|---:|---:|---:|
| 25 °C | 432 / 432 | 303 | 174.690396169 µV |
| 55 °C | 432 / 432 | 735 | 175.257931812 µV |
| 85 °C | 432 / 432 | 1167 | 175.887792040 µV |

![Heatmaps of peak simulated absolute sample error over 16 corners per cell. The 85 °C, 748 pF, 8 µs pre-settling, 0.9 µs acquisition cell is outlined.](figures/timing-heatmaps.png)

The heatmaps show where timing and capacitance interact. At 85 °C and 748 pF with 8 µs of pre-settling, the peak drops from 175.89 µV at 0.9 µs acquisition to 60.98 µV at 1.1 µs. Across the whole grid, neighboring settings can move the sample in either direction. I retained signed error to see that behavior and used absolute error for acceptance.

## Evidence

| Folder | Contents |
|---|---|
| [docs/](docs/design.md) | Design decisions, equations, worst-step hand check and engineering records |
| [simulations/Rev-A/](simulations/Rev-A/README.md) | OPAx197 LTspice evidence from Case 5 |
| [simulations/Rev-B/](simulations/Rev-B/README.md) | OPAx189 schematics, model setup and original screenshots |
| [validation/](validation/README.md) | LTspice logs, decoded CSV and a Python audit |
| [calculators/](calculators/README.md) | Original engineering workbook with document metadata removed |
| [figures/](figures/README.md) | Figure captions, source screenshots and derived plots |

The results are LTspice simulation outputs for an idealized ADC switch and sample capacitor. The separate zero-injection nominal run (Case 6N), selected-ADC behavior, full noise budget and bench validation remain open. See the [validation scope](validation/README.md#scope-and-provenance).
