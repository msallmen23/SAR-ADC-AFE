[README.md](https://github.com/user-attachments/files/35585807/README.md)
# 12-bit SAR ADC analog front end

I designed this front end to scale a **0–1 V sensor signal to 0–3 V** for a modeled 12-bit SAR ADC with a **3.3 V reference**. The main design question was whether the sample capacitor would be close enough to 3 V when acquisition ended.

**Rev B passed 1,296 of 1,296 LTspice cases.** The worst sample error was **175.9 µV** against a **402.8 µV** half-LSB limit, leaving **56.34% margin**.

[One-page project brief with schematic (PDF)](docs/SAR-ADC-AFE-Interview.pdf)

![Rev B project overview with labeled circuit schematic, nominal timing, and LTspice results](figures/SAR-ADC-AFE-FinalNominalDesign.png)

Project Overview

I designed and optimized an analog front end to condition a 0–1 V sensor signal for a 12-bit SAR ADC with a 3.3 V reference. My primary objective was to achieve an ADC input error within half an LSB while accounting for component tolerances, op-amp limitations, acquisition timing, and temperature variation.

Design Approach

I started with a non-inverting amplifier and developed the design to include input filtering, a unity-gain buffer, and an RC network to drive the ADC's sampling capacitor.

Throughout the project, I used hand calculations, datasheets, and LTspice simulations to identify sources of error and evaluate design tradeoffs. This led to a second design revision using the OPAx189, lower feedback resistor values, and an optimized isolation resistor and charge reservoir capacitor.

Key Engineering Decisions

Selected a precision op-amp to reduce input offset and improve the overall error budget.

Reduced feedback resistance to minimize sensitivity to input bias current.

Optimized the isolation resistor and reservoir capacitor to manage ADC charge kickback and settling.

Evaluated pre-settling and acquisition timing to balance accuracy against conversion throughput.

Performed combined worst-case simulations to evaluate design robustness rather than relying on nominal performance alone.

Final Results

1,296 out of 1,296 final simulation conditions passed.

Maximum ADC input error: 175.9 µV.

Maximum allowable error: 402.8 µV.

Worst-case design margin: 56.34%.

Worst-case error: 0.218 LSB.

Temperature conditions evaluated: 25°C, 55°C, and 85°C.

Key Takeaway

One of the most valuable parts of this project was seeing how a circuit that performs well under nominal conditions can fail when component tolerances and timing variations are introduced. I used those results to refine the design and establish a more robust operating point.

The simulation design phase is complete. The next step would be selecting a physical ADC, developing the PCB, and comparing measured performance on the bench against the simulation results.
