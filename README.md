# 12-Bit SAR ADC Analog Front End

**Independent electrical hardware design project · Rev B · LTspice simulation**

I designed and optimized an analog front end to scale a **0–1 V sensor signal to 0–3 V** for a 12-bit SAR ADC with a **3.3 V reference**. My objective was to keep the ADC sample within half an LSB while accounting for component tolerances, op-amp limitations, acquisition timing, and temperature.

## Final validation

| Metric | Rev B result |
| :--- | ---: |
| **Final LTspice cases passed** | **1,296 / 1,296** |
| Largest absolute sample error | **175.9 µV (0.218 LSB)** |
| Half-LSB error limit | **402.8 µV** |
| Remaining margin at the worst case | **56.34%** |
| Temperatures simulated | 25 °C, 55 °C, 85 °C |

[Design calculations](docs/design.md) · [Validation logs and sweep data](validation/README.md) · [LTspice figures](figures/README.md) · [Worst-case waveform](figures/README.md#rev-b-worst-case-sampling-waveform)

## Signal path

![Rev B signal path from the 0–1 V sensor through the 680 Ω / 150 pF input filter, OPAx189 gain-of-three stage, unity buffer, and 47 Ω / 680 pF driver network to the ADC switch and 20 pF sampling capacitor](figures/SAR-ADC-AFE-Block-Diagram.svg)

## Design tradeoffs

I started with a non-inverting amplifier, then added input filtering, a unity-gain buffer, and an RC network to drive the ADC’s sampling capacitor. I used hand calculations, datasheets, and LTspice to decide what to change in Rev B.

- I selected the OPAx189 to reduce input offset and lowered the feedback resistor values to reduce sensitivity to input bias current.
- I used 47 Ω to isolate the buffer from the capacitive load and a 680 pF reservoir to supply charge when the ADC switch closes. I evaluated both values for their effect on kickback and settling.
- I evaluated pre-settling and acquisition time together because a longer sampling cycle reduces the available conversion throughput.

## What the corner sweeps changed

In an early combined resistor-and-offset sweep, one case with **6 µs of pre-settling** reached **407.9 µV** of sample error, about **5.0 µV over** the half-LSB limit. That result pushed me to test component and timing variation together. I swept **8–9 µs of pre-settling**, **0.9–1.1 µs of acquisition**, and **612–748 pF of reservoir capacitance** across 16 resistor and offset combinations at three temperatures. The chosen nominal settings are **8.5 µs**, **1.0 µs**, and **680 pF**.

**Status:** The results are from LTspice simulations. My next steps are to select a physical ADC, develop the PCB, and compare bench measurements with the simulated settling results.

## One-page project brief

[Open the project brief (PDF)](docs/SAR-ADC-AFE-Interview.pdf)

[![Rev B project brief with the circuit schematic, nominal timing, and LTspice results](figures/SAR-ADC-AFE-Interview.png)](docs/SAR-ADC-AFE-Interview.pdf)

[View the Rev B final nominal LTspice schematic](figures/SAR-ADC-AFE-FinalNominalDesign.png)
