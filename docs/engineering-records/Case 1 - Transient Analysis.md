> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

---
tags: [EE, analog, op-amp, LTspice, sensor-amplifier, transient]
---
# Case 1 — Transient Analysis

> Rev A OPAx197 time-domain baseline. See [Case 6 Rev B master](Case%206%20-%20Rev%20B%20Master.md) for the validation handoff.

## Summary

Extend [Case 0 - DC Analysis](Case%200%20-%20DC%20Analysis.md) to a 1 Hz sinusoidal sensor signal spanning 0–1 V. The nominal amplifier gain of 5 produces a 0–5 V sinusoidal output. The archived transient screenshot shows the original simulation; exact amplitude, phase and distortion errors were not recorded.

## Circuit and design basis

schematic.png (source reference: `schematic.png`)

*Reconstructed functional schematic; the original LTspice schematics appear in the archived screenshots below. Vin and both supplies are referenced to ground.*

| Parameter | Value |
|---|---|
| Op amp | OPA2197 (TI SPICE model) |
| Configuration | Non-inverting |
| Supply rails | +12 V / −12 V |
| Ground resistor $R_1$ | 10 kΩ |
| Feedback resistor $R_f$ | 40 kΩ |
| Sensor range | 0–1 V |
| Target output | 0–5 V |

## Feedback equations

Assume linear operation, negative feedback and negligible input current. KCL at the inverting input gives:

$$
\frac{V_-}{R_1}+\frac{V_--V_o}{R_f}=0
$$

With $V_-\approx V_+=V_{in}$:

$$
A_{CL}=\frac{V_o}{V_{in}}=1+\frac{R_f}{R_1}=5
$$

$$
\beta=\frac{R_1}{R_1+R_f}=0.2
$$

For finite open-loop gain (neglecting offset):

$$
V_o=A_{OL}(V_{in}-\beta V_o),\qquad A_{CL}=\frac{A_{OL}}{1+A_{OL}\beta}
$$

The ideal result is approached when $|A_{OL}\beta|\gg1$.

## Time-domain derivation

For a sinusoid with offset $V_{DC}$, peak amplitude $V_p$ and frequency $f$:

$$
V_{in}(t)=V_{DC}+V_p\sin(2\pi ft)
$$

$$
V_{in}(t)=0.5+0.5\sin(2\pi t)\quad\mathrm V
$$

Assuming ideal constant closed-loop gain:

$$
\boxed{V_o(t)=2.5+2.5\sin(2\pi t)\quad\mathrm V}
$$

$$
T=\frac{1}{f}=1\,\mathrm s,\qquad \omega=2\pi\,\mathrm{rad/s}
$$

At t = 0, the ideal input is 0.5 V and output is 2.5 V. This is not a zero-to-full-scale step response.

## LTspice setup and evidence

Replace the DC input source with:

```spice
SINE(0.5 0.5 1)
.tran 0 3
```

Disable the DC sweep and operating-point directives when running transient analysis. Plot `V(vin)` and `V(vo)`; optionally plot the inverting input. Use cursors or waveform measurements to verify peak-to-peak amplitude, offset, period and phase difference. A ratio of peak-to-peak amplitudes avoids division by zero at the input minimum.

case1-transient.png (source reference: `case1-transient.png`)

*Original archived LTspice transient screenshot, showing the sinusoidal traces and schematic. No numerical cursor measurements are claimed.*

case1-theory.png (source reference: `case1-theory.png`)

*Reconstructed ideal time-domain plot; not an LTspice export.*

## KPIs

| KPI | Input | Output (ideal) |
|---|---:|---:|
| DC offset | 0.5 V | 2.5 V |
| Peak amplitude | 0.5 V | 2.5 V |
| Minimum | 0 V | 0 V |
| Maximum | 1 V | 5 V |
| Peak-to-peak | 1 V | 5 V |
| Frequency | 1 Hz | 1 Hz |
| Period | 1 s | 1 s |
| Phase difference | — | 0° ideal |

The nominal amplitude gain is 5 V/V. The archived notes describe approximate in-phase behavior at 1 Hz; actual phase, gain error, offset error and distortion remain unquantified.

## Engineering tradeoffs and takeaways

- **Slew-rate demand:** Differentiating the ideal output gives $dV_o/dt=5\pi\cos(2\pi t)$ V/s. The maximum required slope is 15.71 V/s (0.00001571 V/µs). This is a calculated requirement, not a measured op-amp slew rate.
- **Bandwidth and phase:** The resistive feedback network has no inherent reactive phase shift in the ideal model. Real op-amp dynamics and parasitics can introduce lag and gain error; the 1 Hz test does not establish bandwidth or stability.
- **Output headroom and load:** Verify swing and output current capability across the complete waveform with the intended load.
- **Offset and amplitude:** DC offset and AC amplitude are separate quantities; both scale by 5 in the ideal linear model.
- **Transient versus DC:** DC verifies static transfer; transient verifies the evolution of voltages with time. A sinusoidal test alone does not characterize step settling or distortion over all operating conditions.

## Conclusion

The derived waveform meets the nominal 0–5 V target for the specified 1 Hz input. The original transient simulation is documented by the archived screenshot. Quantitative nonideal errors would require additional measurements.

## Provenance

Original archive: `EE_Notebook_2.0.zip`, `08 - Projects/OPA2197 Sensor Amplifier/OPA2197 - Master Project Notes.md.md` and corresponding `Images/Transient Response.png`. The original screenshot is preserved; schematic and theoretical plot were reconstructed. The linked conversation was not available as a complete verbatim transcript.


## Remember — RMS and offset removal

- For the ideal output, the AC-only RMS is $2.5/\sqrt{2}=1.768\,\mathrm V$ and the total RMS is $\sqrt{2.5^2+2.5^2/2}=3.062\,\mathrm V$. Use AC-only RMS for the sinusoidal gain and total RMS for power in a resistive load. These are calculated reference values.
- Measure over a whole number of steady-state cycles. Removing the mean prevents a DC offset error from contaminating the AC gain estimate.
