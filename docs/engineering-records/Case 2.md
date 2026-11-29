> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

# OPA2197 — Case 2: 

> Rev A OPAx197 frequency-response navigation. See [Case 6 Rev B master](Case%206%20-%20Rev%20B%20Master.md) for the validation handoff.

> [!success] Case 2 completed for the refresher
> The uploaded vault was used as the **base**. Existing notes and LTspice source files were preserved; the following materials were added.

## Navigate

- Original master project notes (source reference: `../OPA2197 - Master Project Notes.md`) (original filename has an extra `.md` extension)
- [Complete Case 2 report](OPA2197%20-%20Case%202%20Complete%20-%20Frequency%20Response%20and%20Stability.md)
- Your questions, answers and corrections (source reference: `Supplementary/Case 2 - Theory Questions Extended.md`)
- Schematic and visual gallery (source reference: `Case 2 - Visual Schematics and Interactive Explorer.md`)
- Original screenshots (source reference: `Case 2 - Original LTspice Screenshots.md`)
- Next design stage (source reference: `../Case 3/Supplementary/Case 3 - Practical Sensor Conditioning - Next Steps.md`)

## Final KPIs

| Metric | Value | Qualification |
|---|---:|---|
| Closed-loop gain | 5 V/V, 13.98 dB | Low frequency |
| Peak closed-loop gain | 16.36 dB at ~1.82 MHz | Prior AC sweep |
| Gain peaking | +2.38 dB | Relative to 13.98 dB |
| −3 dB bandwidth | ~3.55 MHz | Relative to low-frequency gain |
| Loop crossover | ~1.712 MHz | Earlier voltage-injection test |
| Phase margin | ~51.8° | Approximate; return-ratio loading not independently validated |
| Output peak for 100 mV step | 613.78 mV | LTspice measurement |
| Percent overshoot | 22.73% | LTspice measurement |
| ±2% settling time | ~538.21 ns | Cursor-based final re-entry into band |

## Source versus illustration

Images under `Images/` are the original LTspice screenshots supplied or present in the uploaded vault. SVG plots in `_assets/case2/` are **illustrations**, not data reconstructed from SPICE raw waveforms. The offline HTML visualizer explores a generic second-order model; it does not simulate the OPA2197 device model.


## Remember — estimate damping from the step

- As a second-order approximation, $M_p=0.2273$ gives $\zeta=-\ln(M_p)/\sqrt{\pi^2+\ln^2(M_p)}\approx0.427$. This estimate assumes a dominant pole pair and negligible zero effects.
- Use the archived injection plot for the loop margin. The damping estimate summarizes the step shape and depends on the assumed model order.
