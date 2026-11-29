> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

# Case 6M.6 · Final combined regression

[Case 6 - Rev B Master](Case%206%20-%20Rev%20B%20Master.md) · [Case 6M - Validation Progression](Case%206M%20-%20Validation%20Progression.md) · [Case 6N - Nominal Freeze](Case%206N%20-%20Nominal%20Freeze.md)

## Validation grid

The final netlist sweeps 16 resistor/offset corners × 27 timing/capacitance configurations × 3 temperatures. Each timing/capacitance combination has 16 measured corners per temperature.

| Temperature | Passes | Worst step | Worst absolute error (µV) | Minimum margin |
|---|---:|---:|---:|---:|
| 25 °C | 432/432 | 303 | 174.690396169 | 56.63% |
| 55 °C | 432/432 | 735 | 175.257931812 | 56.49% |
| 85 °C | 432/432 | 1167 | 175.887792040 | 56.34% |

Signed error ranged from −157.302078822 µV at step 130 to +175.887792040 µV at step 1167. Median absolute error was 48.999 µV. The difference between the 25 °C and 85 °C maxima was 1.197395871 µV for this sweep.

![Maximum absolute ADC sample error at each timing, reservoir and temperature combination](../../figures/timing-heatmaps.png)

![Signed histogram, corner comparison, margin, and validation progression](../../figures/regression-distribution.png)

## Decode step 1167

$$
s=1+c+16k+432j,\quad c=14,\quad k=18,\quad j=2
$$

Here $j$ indexes [25, 55, 85] °C. The timing and capacitor indices for $k=18$ are $k\bmod 3=0$, $\lfloor k/3\rfloor\bmod3=0$ and $\lfloor k/9\rfloor=2$.

$$
T_{\mathrm{pre}}=8\ \mu\mathrm s,\quad
T_{\mathrm{acq}}=0.9\ \mu\mathrm s,\quad C_b=612+68(2)=748\ \mathrm{pF}
$$

The sample timestamp is 8.8999 µs. Corner 14 sets $R_1$ low, $R_f$ high and both offsets to +4 µV. With $\tau_R=10^{-5}$,

$$
\Delta V_R=2\left[\frac{1+\tau_R}{1-\tau_R}-1\right]\,\mathrm V
=40.0004\ \mu\mathrm V,\qquad
\Delta V_{OS}\approx 3(4)+4=16\ \mu\mathrm V.
$$

The static estimate is about +56.0006 µV with the perturbed noise gain. The signed simulation exceeds it by about +119.8872 µV. That remainder contains the dynamics and model effects at the logged sample time.

## Source and provenance

- [Original local LTspice log](../../validation/logs/Case6M_6_RevB_FinalValidation.log) and [uploaded pasted log](../../validation/logs/Case6M_6_pasted_log.txt). Their parsed step metadata and all four measurement tables agree.
- One-based headers and data lines follow. Vsample header 3905, rows 3907–5202. Eadc_uv header 5204, rows 5206–6501. Margin_pct header 6503, rows 6505–7800. Eadc_signed_uv header 7802, rows 7804–9099. The absolute and signed logs agree row by row after taking the absolute value.
- The generated netlist inspected during review and the [archived schematic copy](../../simulations/Rev-B/Case6M_6_RevB_FinalValidation.asc) contain the final sweep directives. The [earlier setup screenshot](../../figures/rev-b-earlier-setup.png) shows the preceding timing grid.
- The later capture below shows the final parameter grid. The generated netlist and log establish the executed transient and measurement directives.
- A dedicated final waveform screenshot was unavailable. Both regression plots use the measurement log. The original waveform file and vendor model stay in the existing project.

![Original LTspice capture of the final grid setup](../../figures/rev-b-final-grid-setup.png)
