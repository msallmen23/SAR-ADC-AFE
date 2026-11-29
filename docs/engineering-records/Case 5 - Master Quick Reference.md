> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

---
aliases: [Case 5 Master]
tags: [sar-adc, ltspice, stability]
---

# Case 5 — Master quick reference

> Rev A OPAx197 isolation and stability benchmark. See [Case 6 Rev B master](Case%206%20-%20Rev%20B%20Master.md) for the validation handoff.

**Carry 100 Ω and 1 µs into Case 6 as the provisional baseline.** With the switch closed, U2 clears the nominal stability targets. The tested acquisition ends within half an LSB. Keep 220 Ω as a candidate if peak output current drives the design.

| 100 Ω nominal KPI | Result | Criterion or context |
|---|---:|---|
| Unity crossover | 8.401808 MHz | AC log, closed switch |
| Phase / gain margin | 63.63° / 16.38 dB | ≥60° / ≥10 dB, cursor-derived |
| ADC voltage at 3.9999 µs | 3.000090361 V | Ideal target 3 V |
| Signed sample error | +90.361 µV | Absolute limit 402.832 µV |
| Half-LSB budget remaining | 77.57% | 312.47 µV available |
| Peak ADC voltage | 3.03129 V | 31.29 mV above target, within nominal 0–3.3 V |
| Peak absolute current through Rs | 26.03 mA | Check against selected devices |
| Ideal RC settling to half-LSB | 19.61 ns | Driver and switch dynamics excluded |

## Circuit

U1 is a noninverting gain-of-three stage ($1+20\,\text{kΩ}/10\,\text{kΩ}$) with 1 pF across its feedback resistor and a 1 kΩ / 100 pF input filter. U1 drives the unity-gain U2 buffer through 3 kΩ. Both OPA2197 sections run on ±12 V. U2 senses **Vbo before Rs**. The load path is **Vbo → Rs → Vpre → S1 (10 Ω on, 1 GΩ off) → V_ADC**, with 20 pF from V_ADC to ground.

![Original LTspice transient schematic and sample measurements](../../figures/rev-a-transient-schematic.png)

## 5A–C · Loop gain and stability

With the signal input AC-grounded, the small-signal error at U2 is $v_+-v_-=-v_x$. Let $A_L(s)$ be the incremental gain from this error to Vbo under the selected load and $\beta$ the feedback factor. Reconnecting the follower gives $v_-=\beta v_{bo}$ and the characteristic factor $1+A_L\beta$. Here $\beta=1$, so a series test source between Vbo and Vx gives the voltage-injection estimate $T\approx-v_{bo}/v_x$. DC 0 V maintains the operating point. The estimate assumes a low driving impedance relative to the impedance looking into the feedback input at the break.

$$
PM=180^\circ+\angle T(f_c),\quad |T(f_c)|=1
\qquad
GM_{\mathrm{dB}}=-20\log_{10}|T(f_{180})|,\quad \angle T(f_{180})=-180^\circ
$$

| 100 Ω A/B test | Cursor near 0 dB | PM estimate | Cursor near −180° | GM estimate |
|---|---:|---:|---:|---:|
| 5A · Open | 8.89667 MHz | 62.72° | 35.57223 MHz | 15.69 dB |
| 5B · Closed | 8.40320 MHz | 63.61° | 35.99888 MHz | 16.35 dB |

Closing S1 lowered crossover by about 5.55% with little change in margins. The 5A phase-crossing row uses the preserved A/B summary. Another open-switch screenshot uses a cursor at 35.892 MHz and −180.83°.

![Original 5C 100 Ω LTspice Bode trace, cursors and injection schematic](../../figures/rev-a-closed-switch-bode.png)

*5C original capture.* The near-unity cursor is about 8.395 MHz at +0.0086 dB and −116.374°. The separate AC log gives 8.401808 MHz at unity. The phase-crossing cursor is about 36.075 MHz at −179.995° and −16.377 dB.

Illustrative Bode and pole-zero plots for a generic three-pole loop (source reference: `Case 5 Evidence/assets/conceptual-loop.svg`)

*Conceptual only.* The example uses three arbitrary real poles and no finite zeros. Their phase lags add and the dashed lines show where to read the margins. Crossover cursors alone cannot identify the poles or zeros of the OPA2197 macromodel. The ideal load-path pole $s=-1/[(R_s+R_{on})C_{sh}]$ describes V_ADC/Vbo for a stiff Vbo and a closed switch. It does not locate a pole of the actual U2 return ratio.

## 5C–D · Resistor comparison

AC crossover values are logged. PM and GM are calculated from nearby screenshot cursors. Transient values come from the 5D measurement log.

| Rs (Ω) | 5C crossover (MHz) | PM / GM (° / dB) | 5D signed error (µV) | Peak ADC (V) | Peak abs. current (mA) |
|---:|---:|---:|---:|---:|---:|
| 0.001 | 8.404039 | 63.228 / 16.264 | −2.904 | 9.91896 | 164.235 |
| 47 | 8.401760 | 63.426 / 16.371 | +90.361 | 3.03186 | 48.197 |
| **100** | **8.401808** | **63.626 / 16.377** | **+90.361** | **3.03129** | **26.030** |
| 220 | 8.411672 | 64.022 / 16.295 | +90.599 | 3.02927 | 12.751 |

- **0.001 Ω** had the smallest final error and the largest transient stress. The 9.919 V peak is a model result. The simulator relaxed convergence tolerance near switch closure, and the ideal switch/capacitor ADC model omits input clamps.
- **100 Ω** cuts peak current by 46% versus 47 Ω at the same measured sample error, and by 84.15% versus the near-short. The small-signal margins alone would miss the near-short excursion.
- **220 Ω** roughly halves current again and raises the nominal error by just 0.238 µV. Its ideal RC settling time rises from 19.61 ns to 41.01 ns.

[Original switch-closure waveform](../../figures/rev-a-switch-closure.png) · Comparison charts from the logged results (source reference: `Case 5 Evidence/assets/case5-comparison.svg`)

$$
E=V_{sample}-3\,\mathrm{V},\quad E_{max}=\frac{3.3\,\mathrm{V}}{2^{13}}=402.832\,\mu\mathrm V,
\quad \text{budget left}=100\left(1-\frac{|E|}{E_{max}}\right)\%
$$

Ideal acquisition settling for a 3 V step is $t=\tau\ln(3\,\mathrm{V}/E_{max})\approx8.916\tau$, with $\tau=(R_s+10\,\Omega)20\,\mathrm{pF}$. The actual sample error is relative to ideal 3 V and can include static deviation.

## LTspice rerun

**5A/B.** Set Vin to DC 1 V / AC 0, Vtest to DC 0 V / AC 1 V, and switch control to DC 0 V (open) or 3.3 V (closed). Use Rs = 100 Ω and `.ac dec 225 0.001 100Meg`. Add trace `-V(vbo)/V(vx)` and read the two crossings.

**5C.** Keep S1 closed, set Rs to `{Riso}` and use:

```spice
.ac dec 1000 0.001 100Meg
.step param Riso list 0.001 47 100 220
.meas AC Fcross WHEN mag(V(vbo)/V(vx))=1 CROSS=1
```

**5D.** Remove Vtest and restore direct U2 feedback. Set Vin to `PULSE(0 1 0 1n 1n 5u 10u)` and switch control to `PULSE(0 3.3 3u 1n 1n 1u 6u)`. Use `.model SW_ADC SW(Ron=10 Roff=1G Vt=1.65 Vh=0)`, the same Rs sweep, and:

```spice
.tran 0 4.5u 0 1n
.meas TRAN Vsample FIND V(v_adc) AT=3.9999u
.meas TRAN Eadc_uV PARAM abs(Vsample-3)*1e6
.meas TRAN Vadc_max MAX V(v_adc) FROM=3u TO=4u
.meas TRAN Vadc_min MIN V(v_adc) FROM=3u TO=4u
.meas TRAN Ipeak MAX abs(I(Rs)) FROM=3u TO=4u
```

The `.net` is the archived 5D run and requires the project’s OPAx197 model. The 3–4 µs window includes switch turn-on and the initial, nearly discharged capacitor voltage.

## Case 6 handoff

Check resistor tolerances, Csh, switch resistance, rising and falling transitions, and combined corners. Verify peak voltage and current against the physical ADC’s input and clamp limits and the amplifier’s output behavior. The 3.3 V reference is the nominal ADC full scale. Recheck the near-short excursion with the physical load model and tighter transient settings if revisiting that option.

Original screenshots, logs and netlist (source reference: `Case 5 Evidence/Case 5 - Evidence Gallery.md`) · Detailed Case 5A–D results (source reference: `Case 5 Evidence/Case 5A-D - Stability and Isolation Resistor Results.md`) · Source conversation (private source reference)


## Remember — quantify nominal margin surplus

- Against the Case 5 criteria, the 100 Ω stepped point has $63.626^\circ-60^\circ=3.626^\circ$ phase-margin surplus and $16.377-10=6.377\,\mathrm{dB}$ gain-margin surplus. Report these relative to the project thresholds when comparing nominal configurations.
- Keep the cursor-derived precision in the evidence table and round to about 3.6° and 6.4 dB when summarizing the design margin.
