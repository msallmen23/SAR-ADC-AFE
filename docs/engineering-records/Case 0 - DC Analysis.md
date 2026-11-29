> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

---
tags: [EE, analog, op-amp, LTspice, sensor-amplifier]
---
# Case 0 — DC Analysis

> Rev A OPAx197 DC baseline. The gain-5 design history starts here. See [Case 6 Rev B master](Case%206%20-%20Rev%20B%20Master.md) for the validation handoff.

## Summary

Design a non-inverting sensor amplifier to map 0–1 V to 0–5 V. The original project records an approximately 5 V output at 1 V input and a DC sweep slope of 5 V/V. This establishes the nominal DC transfer characteristic, not a complete accuracy qualification.

## Circuit and design basis

schematic.png (source reference: `../Case 1/schematic.png`)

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

## Hand calculations

At $V_{in}=1\,\mathrm V$:

$$
V_o=5V_{in}=5\,\mathrm V,\qquad V_+\approx V_-=1\,\mathrm V
$$

$$
I_f=\frac{5-1}{40\,\mathrm{k\Omega}}=\frac{1}{10\,\mathrm{k\Omega}}=100\,\mu\mathrm A
$$

| Input (V) | Ideal output (V) |
|---:|---:|
| 0 | 0 |
| 0.25 | 1.25 |
| 0.50 | 2.50 |
| 0.75 | 3.75 |
| 1.00 | 5.00 |

## LTspice setup and evidence

Set Vin to DC 1 V. Use the imported OPAx197 model with correct symbol pin mapping (IN+, IN−, VCC, VEE, OUT). Reference the actual local model filename using `.include` or `.lib` as appropriate. Run one analysis at a time:

```spice
.op
```

case0-operating-point.png (source reference: `case0-operating-point.png`)

*Original archived operating-point screenshot. Exact numerical readouts are not transcribed; the project notes report approximately 5 V.*

```spice
.dc Vin 0 1 .1
```

Plot `V(vo)` and use two cursor points to calculate $\Delta V_o/\Delta V_{in}$. Avoid dividing by zero at Vin = 0.

case0-dc-sweep.png (source reference: `case0-dc-sweep.png`)

*Original archived non-inverting DC sweep screenshot; the reported slope is 5 V/V.*

case0-theory.png (source reference: `case0-theory.png`)

*Reconstructed theoretical plot, not an LTspice export.*

## KPIs

| KPI | Result | Evidence |
|---|---|---|
| DC gain | 5 V/V | Ideal calculation; user-reported sweep slope |
| Output at 1 V | ≈5 V | Recorded simulation conclusion |
| Output range | 0–5 V | Nominal target / ideal prediction |
| Feedback factor | 0.2 | Calculated |
| Feedback current at full scale | 100 µA | Calculated |
| DC gain error, offset, linearity residual | Not quantified | Requires raw data or cursor readings |

## Engineering tradeoffs and takeaways

- **Resistor ratio:** Gain depends on Rf/R1; resistor tolerance and temperature tracking affect accuracy. With independent ±1% resistors, ideal worst-case gain spans approximately 4.921–5.081 V/V (illustrative, not measured).
- **Resistance scale:** Lower resistances increase output loading and power; higher resistances increase thermal noise and bias-current-induced error. The nominal feedback path draws 100 µA at 5 V.
- **Finite gain and offset:** Virtual short is an approximation. Input offset is amplified by the noise gain of 5; bias current can produce additional error.
- **Headroom:** The target input and output lie within the ±12 V rails, but verify actual common-mode and output swing limits at the intended load and temperature.
- **Loading:** A real load adds output current; the sensor source impedance can interact with input bias current. Neither effect was quantified here.
- **Verification:** A correct slope does not establish zero offset, worst-case accuracy, or production readiness.

## Conclusion

The nominal DC gain and full-scale output were verified in the original simulation. Record raw operating-point values and sweep residuals in a future accuracy study if needed.

Related: [Case 1 - Transient Analysis](Case%201%20-%20Transient%20Analysis.md)

## Provenance

Original archive: `EE_Notebook_2.0.zip`, `08 - Projects/OPA2197 Sensor Amplifier/OPA2197 - Master Project Notes.md.md` and the corresponding `Images` folder. The two screenshots are preserved from that archive; schematic and theoretical plot were reconstructed for this note. The linked conversation was not available as a complete verbatim transcript.


## Remember — measure DC gain and offset independently

- Use the DC sweep as an affine fit, $V_o=mV_{in}+b$. With readings at 0.25 V and 0.75 V, $m=(V_{o,0.75}-V_{o,0.25})/0.50\,\mathrm V$ and $b=V_{o,0.25}-0.25\,\mathrm V\,m$. The ideal hand calculation gives $m=5$ and $b=0$.
- With the same fit, quantify linearity as $\max_i|V_{o,i}-(mV_{in,i}+b)|$. A single full-scale operating point cannot distinguish gain error from offset.
