> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

# Case 6N · Final nominal freeze

**Pending.** No Case 6N run or dedicated output log was available. `Case 6M.6 - Final Regression` validates the combined corners. Its center timing/capacitance setting still applies resistor and offset corners.

| Proposed setting | Value |
|---|---:|
| U1 and U2 | OPAx189 |
| $R_1$, $R_f$, $C_f$ | 1 kΩ, 2 kΩ, 10 pF |
| Input filter | 680 Ω, 150 pF |
| $R_{\mathrm{iso}}$, $C_b$, $C_{\mathrm{sh}}$ | 47 Ω, 680 pF, 20 pF |
| $T_\mathrm{pre}$, $T_\mathrm{acq}$, temperature | 8.5 µs, 1 µs, 25 °C |
| External offset injection and resistor perturbation | Zero |

Archive the separate nominal schematic, sampling log and waveform after the run. The proposed sample time is 9.4999 µs and the limit comes from [Case 6 - Rev B Master](Case%206%20-%20Rev%20B%20Master.md). Record the measured signed error, absolute error and margin before closing this checkpoint.
