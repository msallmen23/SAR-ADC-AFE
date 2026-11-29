> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

# Case 6 · Rev B design and validation

Rev B uses OPAx189 for the gain stage and ADC driver. Case 6M.6 passed all **1,296** simulated combinations. The largest absolute error was **175.88779204 µV** against a **402.83203125 µV** limit, leaving **226.94423921 µV** or **56.34%**.

| Phase | Evidence |
|---|---|
| Earlier tolerance, offset, static error and noise investigations | [Case 6 -- Worst Case Design](Case%206%20--%20Worst%20Case%20Design.md) |
| 6K · OPAx189 transition and preliminary corners | [Case6K_RevB_Validation](Case6K_RevB_Validation.md) |
| 6L · Nominal optimization, charge transfer and fixed-switch stability | [Case 6 -- Worst Case Design](Case%206%20--%20Worst%20Case%20Design.md) |
| 6M.1–6M.5 · Isolated checks through combined timing and component sweeps | [Case 6M - Validation Progression](Case%206M%20-%20Validation%20Progression.md) |
| 6M.6 · Final regression, plots and worst-step hand check | `Case 6M.6 - Final Regression` |
| 6N · Separate final nominal run | [Case 6N - Nominal Freeze](Case%206N%20-%20Nominal%20Freeze.md) |

[Engineering calculator for Numbers](../../calculators/SAR_ADC_AFE_Calculator_RevB_6M_Final.xlsx) · [00 - Project Overview and Roadmap](00%20-%20Project%20Overview%20and%20Roadmap.md)

## Revision history

Preserve OPAx197 as Rev A and OPAx189 as Rev B. Cases 0–2 capture the earlier gain-5 amplifier. Cases 3–5 capture the gain-3 ADC interface and stability investigations. The OPAx189 loop-gain note filed under Case 5 is a Rev B exploratory record.

| Design item | Rev A gain-3 reference | Rev B candidate |
|---|---:|---:|
| Amplifiers | OPAx197 | OPAx189 |
| $R_1/R_f$ | 10 kΩ / 20 kΩ | 1 kΩ / 2 kΩ |
| $C_f$ | 1 pF | 10 pF |
| Input filter | 1 kΩ / 100 pF | 680 Ω / 150 pF |
| Driver isolation | 100 Ω at the Case 5 checkpoint | 47 Ω |
| Charge reservoir | Experimental values across prior iterations | 680 pF nominal |
| Timing baseline | 3 µs pre, 1 µs acquisition | 8.5 µs pre, 1 µs acquisition proposed for 6N |

## Error budget and hand checks

For the 1 V input test, $V_{\mathrm{ideal}}=(1+R_f/R_1)V_{in}=3\ \mathrm V$.

$$
t_s=T_{\mathrm{pre}}+T_{\mathrm{acq}}-0.1\ \mathrm{ns},\qquad
E=10^6[V_{\mathrm{ADC}}(t_s)-3]\ \mu\mathrm V
$$

$$
L=\frac{3.3\times10^6}{2^{12+1}}=402.83203125\ \mu\mathrm V,\qquad
H=L-|E|,\qquad M=100\frac{H}{L}
$$

The spreadsheet evaluates the exact resistor ratio and adds input-offset contributions as a static estimate. The signed measurement minus that estimate includes settling, model effects and interactions. For nominal 680 pF and a discharged 20 pF sample capacitor, the ideal charge-sharing check is $3(20)/(680+20)=85.71\ \mathrm{mV}$ initial droop. Case 6L records the switched response and small-signal checks.

## Tradeoffs and lessons

- Pre-settling gives the amplifier and driver time to approach their targets. The combined sweep exposed a 6 µs failure that the separate tolerance and offset tests both passed.
- The reservoir reduces ideal charge-sharing droop while changing capacitive loading and recovery. Check timing, reservoir and amplifier behavior together. The fixed-switch measurements apply at the nominal bias and load.
- Smaller feedback resistors lower impedance while increasing loading. Preserving $R_fC_f=20\ \mathrm{ns}$ retains that feedback time constant across the gain-3 configurations.
- Sample error can change sign as the waveform approaches its endpoint. Keep signed results for cancellation analysis and apply the acceptance criterion to absolute error.
- The sweep uses external ±4 µV offset injection, independent ±0.001% resistor corners and an idealized ADC switch. Selected-part guarantees, ADC input behavior, integrated noise and hardware performance still require separate evidence.
