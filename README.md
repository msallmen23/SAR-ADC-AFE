[README.md](https://github.com/user-attachments/files/35585807/README.md)
# 12-bit SAR ADC analog front end

I designed this front end to scale a **0–1 V sensor signal to 0–3 V** for a modeled 12-bit SAR ADC with a **3.3 V reference**. The main design question was whether the sample capacitor would be close enough to 3 V when acquisition ended.

**Rev B passed 1,296 of 1,296 LTspice cases.** The worst sample error was **175.9 µV** against a **402.8 µV** half-LSB limit, leaving **56.34% margin**.

[One-page project brief with schematic (PDF)](docs/SAR-ADC-AFE-Interview.pdf)

![Rev B project overview with labeled circuit schematic, nominal timing, and LTspice results](figures/SAR-ADC-AFE-FinalNominalDesign.png)

## Circuit walkthrough

| Stage | Design choice |
|---|---|
| **Input filter and gain** | A 680 Ω / 150 pF input filter reduces high-frequency content. U1 uses 1 kΩ and 2 kΩ resistors for a gain of three, with 10 pF across the feedback resistor. |
| **Buffer and charge reservoir** | U2 drives the switched load. The 47 Ω resistor isolates the buffer from the capacitive load, and the 680 pF reservoir supplies charge when the switch closes. I moved from OPAx197 in Rev A to OPAx189 in Rev B to reduce the offset contribution. |
| **Sample and hold** | The ADC model uses a 10 Ω switch and a 20 pF sample capacitor. The proposed nominal timing is 8.5 µs of pre-settling and 1.0 µs of acquisition. |

## What changed after the first corner sweep

The resistor and offset sweeps passed individually. When I combined them, one case at **6 µs of pre-settling** missed the half-LSB limit. I then swept pre-settling, acquisition time and reservoir capacitance together across resistor, offset and temperature corners.

At the proposed nominal timing and 680 pF, the worst error was **63.4 µV across 48 simulated corners**. The **175.9 µV** headline result is the worst case across the entire final grid. For each case, I compared the voltage at the end of acquisition with the 3.000 V target.

## LTspice evidence

![Final Rev B LTspice setup showing the gain stage, driver, sample-and-hold circuit, and parameter sweep](figures/rev-b-final-grid-setup.png)

*Original setup capture. The archived schematic and log establish the executed sample timing.*

![Final timing heatmaps by temperature and reservoir capacitance with the worst-case cell outlined](figures/timing-heatmaps.png)

*Each cell shows the largest absolute sample error across 16 resistor and offset corners.*

<details>
<summary>More simulation images</summary>

![Rev A LTspice transient schematic and sample measurements](figures/rev-a-transient-schematic.png)

*Rev A used OPAx197 to establish the gain and driver baseline.*

![Final Rev B sample-error distribution, corner margins, and validation progression](figures/regression-distribution.png)

*Rev B results across the final sweep, alongside the earlier validation runs.*

</details>

## Validation and next step

The results are from LTspice. The separate zero-injection nominal simulation and bench validation are pending. My next hardware check would be to select the ADC, then measure settling at its input and check the output codes.

[Design tradeoffs and hand calculations](docs/design.md) · [LTspice schematics and screenshots](simulations/Rev-B/README.md) · [Validation logs and timing plots](validation/README.md) · [Calculator](calculators/README.md)
