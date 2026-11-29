> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

# Case 3 — Sensor Amplifier to ADC Interface

> Rev A OPAx197 ADC interface experiments at gain 3. See [Case 6 Rev B master](Case%206%20-%20Rev%20B%20Master.md) for the validation handoff.

> [!info] Engineering notebook — November 17, 2026
> Sensor 0–1 V → U1 non-inverting gain 3 → 3 kΩ → unity buffer → 100 Ω → ADC sampling switch → 20 pF. OPAx197 macro models with ±12 V rails.

## Objective and architecture

```text
Vin 0–1 V ── Rfilter 1k ──┬── U1 (+)
                          │
                      Cfilter 100pF
                          │
                         GND

U1: non-inverting, R1=10k to GND, Rf=20k from Vo to (−), Cf=2pF across Rf
Vo ── Rsrc 3k ── U2 unity buffer ── Rs 100Ω ── S1 ── V_ADC
                                                        │
                                                     Csh 20pF
                                                        │
                                                       GND
```

## Key equations and KPIs

| Metric                      | Equation or value                           |     |     |
| --------------------------- | ------------------------------------------- | --- | --- |
| Non-inverting gain          | $A_{CL}=1+R_f/R_1=3$                        |     |     |
| Nominal amplifier output    | $V_o=3V_{in}$, 0–3 V                        |     |     |
| Alternate full-scale design | $R_f=(3.3-1)10k=23k\Omega$ (not selected)   |     |     |
| ADC resolution              | 12 bits, $V_{ref}=3.3\text{ V}$             |     |     |
| LSB                         | $3.3/4096=0.805664\text{ mV}$               |     |     |
| ½ LSB settling target       | $3.3/8192=0.402832\text{ mV}$               |     |     |
| Capacitor charge            | $Q=CV$; 20 pF at 3 V stores 60 pC           |     |     |
| Capacitor current           | $i_C=C\,dV_C/dt$                            |     |     |
| RC step response            | $V_C(t)=V_f+(V_i-V_f)e^{-t/RC}$             |     |     |
| Remaining step error        | $E(t)=V_f-V_ie^{-t/RC}$                     |     |     |
| Ideal settling time         | $t=RC\ln(V_f-V_i/E_{max})$                  |     |     |
| Unbuffered source RC        | $3k\Omega\times20pF=60ns$                   |     |     |
| Buffered ADC RC estimate    | $(100+10)\Omega\times20pF=2.2ns$            |     |     |
| Input filter cutoff         | $1/(2\pi\cdot1k\Omega\cdot100pF)=1.592MHz$  |     |     |
| Feedback impedance          | $Z_f=R_f/(1+sR_fC_f)$                       |     |     |
| Feedback factor             | $\beta(s)=R_1/(R_1+Z_f(s))$                 |     |     |
| Closed-loop gain            | $A_{CL}(s)=A_{OL}(s)/(1+A_{OL}(s)\beta(s))$ |     |     |
| Loop gain                   | $T(s)=A_{OL}(s)\beta(s)$                    |     |     |
| Phase margin                | $PM=180^\circ+\angle T(j\omega_c)$ at $T=1$ |     |     |
| Compensation pole, 2 pF     | $1/(2\pi R_fC_f)=3.979MHz$                  |     |     |
| Compensation zero, 2 pF     | $(1+R_f/R_1)/(2\pi R_fC_f)=11.94MHz$        |     |     |

## Main findings

1. The unity-gain buffer reduces the loading effect of the 3 kΩ source resistance but introduces its own dynamic behavior.
2. A controlled switch with `.model SW_ADC SW(Ron=10 Roff=1G Vt=1.65 Vh=0)` and control `PULSE(0 3.3 0 1n 1n 500n 1u)` models acquisition/hold. The sample capacitor need not reset to 0 V each cycle.
3. The original transient showed overshoot and ringing. Adding a 1 kΩ/100 pF input low-pass and experimenting with feedback capacitance (including 10 pF and 2 pF) improved damping, with a settling-time tradeoff.
4. Closed-loop Bode peaking is evidence of underdamped behavior, **not** a direct phase-margin measurement. Simple test-source voltage ratios may not yield the exact loop return ratio without proper loading treatment.
5. For $R_f=20k\Omega$ and $C_f=2pF$, the ideal feedback network has a pole at 3.979 MHz and a zero at 11.94 MHz. The real amplifier has additional internal poles and zeros.

## Latest measured settling result

At **498.575 ns**, measured in LTspice:

| Node/error                          |      Result |
| ----------------------------------- | ----------: |
| $V_o$                               | 2.9739683 V |
| $V_{ADC}$                           | 2.9669058 V |
| U1 error $3-V_o$                    |  26.0317 mV |
| Downstream difference $V_o-V_{ADC}$ |   7.0625 mV |
| Total error $3-V_{ADC}$             |  33.0942 mV |
| Fraction from U1                    |       78.7% |
| Fraction downstream                 |       21.3% |
| Reduction needed to reach ½ LSB     |     ~82.16× |

**Conclusion:** The ADC voltage has not settled to ½ LSB accuracy by 499 ns. The majority of the error at this instant originates at U1. The downstream difference includes buffer and sampling effects, not solely the capacitor.

## Next session

- Change sensor stimulus to `PULSE(0 1 0 1n 1n 2u 4u)`.
- **Also lengthen the sampling switch ON interval** if measuring ADC acquisition at 1 µs; extending the sensor pulse alone does not extend acquisition.
- Measure $V_o$ and $V_{ADC}$ at the intended sampling instant, calculate $|3-V_{ADC}|$, and compare to 0.402832 mV.
- Determine earliest time within the half-LSB band; verify op-amp datasheet constraints and rigorous loop stability separately.

## LTspice screenshot gallery

The following are **actual screenshots from this session**, stored in `Assets/Case 3/` and embedded with Obsidian wiki links.

### ADC driver and initial response

**Figure 1.** LTspice capture — adc driver and initial response (`image(20261117-165534).png`).

Case3-01.png (source reference: `Assets/Case 3/Case3-01.png`)

**Figure 2.** LTspice capture — adc driver and initial response (`image(20261117-170648).png`).

Case3-02.png (source reference: `Assets/Case 3/Case3-02.png`)


### Sampling switch implementation

**Figure 3.** LTspice capture — sampling switch implementation (`image(20261117-175632).png`).

Case3-03.png (source reference: `Assets/Case 3/Case3-03.png`)

**Figure 4.** LTspice capture — sampling switch implementation (`image(20261117-181211).png`).

Case3-04.png (source reference: `Assets/Case 3/Case3-04.png`)

**Figure 5.** LTspice capture — sampling switch implementation (`image(20261117-182238).png`).

Case3-05.png (source reference: `Assets/Case 3/Case3-05.png`)


### Overshoot and input RC filtering

**Figure 6.** LTspice capture — overshoot and input rc filtering (`image(20261117-185318).png`).

Case3-06.png (source reference: `Assets/Case 3/Case3-06.png`)

**Figure 7.** LTspice capture — overshoot and input rc filtering (`image(20261117-190523).png`).

Case3-07.png (source reference: `Assets/Case 3/Case3-07.png`)

**Figure 8.** LTspice capture — overshoot and input rc filtering (`image(20261117-190915).png`).

Case3-08.png (source reference: `Assets/Case 3/Case3-08.png`)

**Figure 9.** LTspice capture — overshoot and input rc filtering (`image(20261117-192434).png`).

Case3-09.png (source reference: `Assets/Case 3/Case3-09.png`)

**Figure 10.** LTspice capture — overshoot and input rc filtering (`image(20261117-201458).png`).

Case3-10.png (source reference: `Assets/Case 3/Case3-10.png`)


### Closed-loop Bode and peaking

**Figure 11.** LTspice capture — closed-loop bode and peaking (`image(20261117-213135).png`).

Case3-11.png (source reference: `Assets/Case 3/Case3-11.png`)

**Figure 12.** LTspice capture — closed-loop bode and peaking (`image(20261117-214048).png`).

Case3-12.png (source reference: `Assets/Case 3/Case3-12.png`)

**Figure 13.** LTspice capture — closed-loop bode and peaking (`image(20261117-214632).png`).

Case3-13.png (source reference: `Assets/Case 3/Case3-13.png`)


### Loop injection and return ratio investigation

**Figure 14.** LTspice capture — loop injection and return ratio investigation (`image(20261117-215039).png`).

Case3-14.png (source reference: `Assets/Case 3/Case3-14.png`)

**Figure 15.** LTspice capture — loop injection and return ratio investigation (`image(20261117-215540).png`).

Case3-15.png (source reference: `Assets/Case 3/Case3-15.png`)

**Figure 16.** LTspice capture — loop injection and return ratio investigation (`image(20261117-215805).png`).

Case3-16.png (source reference: `Assets/Case 3/Case3-16.png`)

**Figure 17.** LTspice capture — loop injection and return ratio investigation (`image(20261117-220102).png`).

Case3-17.png (source reference: `Assets/Case 3/Case3-17.png`)

**Figure 18.** LTspice capture — loop injection and return ratio investigation (`image(20261117-220155).png`).

Case3-18.png (source reference: `Assets/Case 3/Case3-18.png`)

**Figure 19.** LTspice capture — loop injection and return ratio investigation (`image(20261117-220301).png`).

Case3-19.png (source reference: `Assets/Case 3/Case3-19.png`)

**Figure 20.** LTspice capture — loop injection and return ratio investigation (`image(20261117-220428).png`).

Case3-20.png (source reference: `Assets/Case 3/Case3-20.png`)


### Feedback capacitor compensation

**Figure 21.** LTspice capture — feedback capacitor compensation (`image(20261117-224354).png`).

Case3-21.png (source reference: `Assets/Case 3/Case3-21.png`)


### Latest ADC settling measurements

**Figure 22.** LTspice capture — latest adc settling measurements (`image(20261117-230239).png`).

Case3-22.png (source reference: `Assets/Case 3/Case3-22.png`)

**Figure 23.** LTspice capture — latest adc settling measurements (`image(20261117-230423).png`).

Case3-23.png (source reference: `Assets/Case 3/Case3-23.png`)



## Remember — apply the RC limit to the actual sample history

- The first-order remaining error is $|E(t)|=|V_f-V_i|e^{-t/\tau}$. The bound is $t\ge\tau\ln(|V_f-V_i|/E_{max})$ when $|V_f-V_i|>E_{max}$, otherwise the capacitor starts within tolerance. These forms clarify the abbreviated equations in the KPI table.
- For a 1.5 V previous sample and a 3 V target, the ideal 2.2 ns load-path time constant gives $2.2\,\mathrm{ns}\ln(1.5\,\mathrm V/402.832\,\mu\mathrm V)=18.1\,\mathrm{ns}$. Include both rising and falling transitions when comparing with the full driver transient.
