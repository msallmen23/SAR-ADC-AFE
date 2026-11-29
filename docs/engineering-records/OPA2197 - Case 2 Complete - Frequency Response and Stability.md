> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

# OPA2197 — Case 2 Complete: Frequency Response, Loop Gain & Transient Stability

> Rev A OPAx197 detailed frequency-response and stability evidence. See [Case 6 Rev B master](Case%206%20-%20Rev%20B%20Master.md) for the validation handoff.

> [!info] Scope and source
> This note consolidates the existing vault's OPA2197 project, its original LTspice plots and `.asc` schematics, and the screenshots and measurements supplied during the November 2026 Case 2 conversation. Numerical observations are from the user's simulation or recorded discussion; explanatory interpretation is labeled separately. This note supplements rather than replaces OPA2197 - Master Project Notes (source reference: `../OPA2197 - Master Project Notes.md`).

## 1. Circuit, goal, and simulation files

**Goal:** Non-inverting sensor conditioning amplifier, 0–1 V input to nominal 0–5 V output. **Model:** TI `OPAx197` subcircuit representing the OPA2197 family; ±12 V supplies. `R1 = 10 kΩ` from inverting input to ground; `Rf = 40 kΩ` from output to inverting input. `V+ = Vin`.

$$A_{CL,ideal}=1+\frac{R_f}{R_1}=5\ \mathrm{V/V}=13.9794\ \mathrm{dB}$$
$$\beta=\frac{R_1}{R_1+R_f}=0.2$$

**Actual circuit source files (preserved in vault):**
- `LTspice/SensorAmplifierAC_FrequencyResponse.asc`
- `LTspice/Loop Gain And Phase Margin Analysis.asc`
- `LTspice/SensorAmplifierAC_TransientResponse.asc`
- `LTspice/OPAx197.LIB`
- Other `.asc`, `.log`, `.raw` files in the same folder remain unchanged.

**Existing LTspice circuit/plot screenshots:**

Frequency Response V0-Vin.png (source reference: `../Images/Frequency Response V0-Vin.png`)
FreqResponse V0-Vin pic 2.png (source reference: `../Images/FreqResponse V0-Vin pic 2.png`)
LoopGainAndPM.png (source reference: `../Images/LoopGainAndPM.png`)
LoopGainAndPhaseMarginPlot.png (source reference: `../Images/LoopGainAndPhaseMarginPlot.png`)
LTspice Loop-Gain Measurement Guide.png (source reference: `../Images/LTspice Loop-Gain Measurement Guide.png`)

## 2. Case 2 KPIs — final record

| KPI | Recorded value | Evidence / caveat |
|---|---:|---|
| Nominal closed-loop gain | 5 V/V, 13.98 dB | Low-frequency AC sweep |
| Closed-loop gain peak | 16.36 dB | AC sweep |
| Peak frequency | ~1.82 MHz | AC sweep |
| Gain peaking | +2.38 dB | 16.36 − 13.98 dB |
| Descending −3 dB bandwidth | ~3.55 MHz | Relative to 13.98 dB low-frequency baseline |
| Closed-loop phase at bandwidth | ~−92.62° | **Not** loop phase |
| Loop-gain crossover | ~1.712 MHz | Earlier voltage-injection analysis, approximate |
| Loop phase at crossover | ~−128.2° | Earlier voltage-injection analysis, approximate |
| Phase margin | ~51.8° | **Approximate**: not validated with rigorous return-ratio method |
| Step input | 0 → 0.1 V | Pulse with 1 ns rise time |
| Nominal final step output | ~0.5 V | 5× gain |
| Measured peak output | 0.6137828 V | LTspice `.meas` output |
| Measured steady-state output | 0.500093451285 V | LTspice `.meas` output |
| Overshoot | 22.7336% | LTspice measurement log |
| ±2% settling time | ~538.21 ns | User's final cursor-based estimate; threshold-crossing precision not independently verified |
| Step-response character | Damped ringing | Waveform screenshots |

### Bandwidth and peaking

$$G_{-3\,dB}=13.98-3=10.98\ \mathrm{dB}$$
$$G_{peak}-G_{LF}=16.36-13.98=2.38\ \mathrm{dB}$$

Gain peaking means the closed-loop transfer magnitude is **not flat** near its high-frequency roll-off. It is consistent with a relatively underdamped response, but does not uniquely determine phase margin.

## 3. Original frequency-response plots

SensorAmplifierFrequencyResponse.png (source reference: `../Images/SensorAmplifierFrequencyResponse.png`)
Frequency Response V0-Vin.png (source reference: `../Images/Frequency Response V0-Vin.png`)
FreqResponse V0-Vin pic 2.png (source reference: `../Images/FreqResponse V0-Vin pic 2.png`)

**LTspice example:** `.ac dec 100 10 100Meg`; plot `dB(V(vo)/V(vin))` using your circuit's actual node labels. The archived frequency-response `.asc` is the primary reference for the exact sweep used earlier.

## 4. Loop gain and phase margin — what was actually done

The user previously built `Loop Gain And Phase Margin Analysis.asc`, containing a 0 V DC, AC 1 V source named `Vtest` inserted between `fbdrive` and `Vo` in the feedback/output path. The archived schematic uses `.ac dec 100 10 10Meg`, `R1=10k`, `Rf=40k`, `Vin` AC 0, and ±12 V rails.

LoopGainAndPM.png (source reference: `../Images/LoopGainAndPM.png`)
LoopGainAndPhaseMarginPlot.png (source reference: `../Images/LoopGainAndPhaseMarginPlot.png`)
Phase Margin and Transient Response.png (source reference: `../Images/Phase Margin and Transient Response.png`)

The discussion recorded unity-loop-gain crossover around **1.712 MHz**, phase around **−128.2°**, and an estimated margin:

$$T(j\omega)=A_{OL}(j\omega)\beta(j\omega)$$
$$|T(j\omega_{gc})|=1,\quad PM=180^\circ+\angle T(j\omega_{gc})$$
$$PM\approx180^\circ-128.2^\circ=51.8^\circ$$

**Measurement limitation:** A simple voltage injection into the feedback path can be affected by loading, return-ratio definition, and sign convention. The reported 51.8° is the **previously obtained approximate result**, not a newly verified rigorous phase-margin measurement. Do not use the −92.62° *closed-loop* phase at 3.55 MHz as phase margin.

## 5. Step-response test — source and LTspice settings

The first test used a repeated pulse:

```text
PULSE(0 0.1 0 1n 1n 2u 4u)
.tran 0 8u 0 1n
```

To isolate the first rising edge and avoid measurements on subsequent pulses:

```text
PULSE(0 0.1 0 1n 1n 10u 20u)
.tran 0 3u 0 1n
```

The ideal final output for the 100 mV step is 500 mV. The waveform overshoots, rings, and converges toward the final output.

### Actual screenshots from this conversation

**Initial repeated pulse and visible overshoot/undershoot:**

Step Response - Initial Pulse.png (source reference: `../Images/Step Response - Initial Pulse.png`)

**LTspice SPICE log measuring peak, final value and overshoot:**

Step Response - Overshoot Measurements.png (source reference: `../Images/Step Response - Overshoot Measurements.png`)

**Why a `LAST` measurement on the repeated pulse captured later transitions:**

Step Response - Repeated Pulse Measurements.png (source reference: `../Images/Step Response - Repeated Pulse Measurements.png`)

**Single isolated step and zoomed transient:**

Step Response - Isolated Step.png (source reference: `../Images/Step Response - Isolated Step.png`)
Step Response - Zoomed.png (source reference: `../Images/Step Response - Zoomed.png`)

**Tolerance-band exploration and correction:**

Step Response - Tolerance Band.png (source reference: `../Images/Step Response - Tolerance Band.png`)

**Final cursor at the last observed return to the ±2% band:**

Step Response - Final Settling Cursor.png (source reference: `../Images/Step Response - Final Settling Cursor.png`)

### Overshoot calculation

Measured LTspice results were `Vpeak = 0.6137828 V`, `Vfinal = 0.500093451285 V`, `Overshoot = 22.7336%`.

$$M_p=100\frac{V_{peak}-V_{final}}{V_{final}-V_{initial}}\approx22.73\%$$

For an initial output near zero, the denominator is approximately the final value. The final voltage is **500.093 mV**, not 500.93 mV (a transcription error corrected during the discussion).

Example measurement commands:

```text
.meas tran Vpeak MAX V(vo) FROM 0 TO 1u
.meas tran Vfinal AVG V(vo) FROM 1u TO 1.9u
.meas tran Overshoot PARAM 100*(Vpeak-Vfinal)/Vfinal
```

Replace `vo` with the actual output net name. The measurement window should lie on the first settled high plateau.

### Settling time — important correction

The ±2% criterion is **stay** within the band, not merely touch the final value or enter the band once:

$$V_{final}(1-0.02)\le V_o(t)\le V_{final}(1+0.02)$$

With `Vfinal = 0.50009345 V`, the bounds are approximately **490.0916 mV** and **510.0953 mV**. Rounded working values: 490.1 and 510.1 mV.

An earlier cursor at **~391 ns** was incorrectly called settling time; the user correctly noticed the waveform **subsequently dipped below 490 mV**. The later screenshot positioned the cursor near **538.21 ns**, at approximately **490.009 mV**, near the final upward crossing of the lower bound. The visually estimated ±2% settling time is **~0.538 µs**, conditional on the waveform remaining within the band afterward. Because the cursor voltage is slightly below the exact threshold, an exact interpolated crossing may be a little later.

For a single step, you can check final crossings separately:

```text
.meas tran LastAbove WHEN V(vo)=0.5101 FALL=LAST
.meas tran LastBelow WHEN V(vo)=0.4901 RISE=LAST
```

If both events exist, the settling time is the **later final entry**, and verify that no later excursions occur outside either bound. Note that `LAST` across a *repeated* pulse gives misleading results. The screenshot is the documented result; an exact LTspice `.meas` settling-time log was not supplied.

## 6. Theory: questions asked and answers

### Q1. Why phase margin from loop gain, not closed-loop gain?
**Your question:** Does phase margin consider forward-path and feedback-path phase rather than just closed-loop response?

**Answer:** Yes. A disturbance travels through the amplifier `AOL`, returns through the feedback factor `β`, and reaches the summing node. Stability depends on whether the returned disturbance opposes or reinforces the original. The round-trip transfer is `T=AOL β`; the closed-loop transfer `AOL/(1+T)` describes externally applied input-to-output behavior. The characteristic denominator `1+T` links loop behavior to stability. Closed-loop output phase is not the phase margin.

### Q2. What happens as loop gain decreases?
For `|T| >> 1`, the closed-loop gain is close to `1/β = 5`; as loop gain decreases, finite-gain error becomes more significant. The phase of complex `T` also matters because `|1+T|` can shrink near the critical negative-real-axis condition.

### Q3. Why is `T=-j` different from `T=-1`?
At unity magnitude and −90° phase, `T=-j`, so `|1+T|=sqrt(2)`; it does not cancel the denominator. At unity magnitude and −180° phase, `T=-1`, so `1+T=0`, the critical oscillation condition in the conventional linear model.

### Q4. What does gain peaking predict about a step response?
It suggests a potentially underdamped closed-loop response. The observed ~22.73% overshoot and decaying ringing are consistent with the +2.38 dB AC gain peak. Neither one alone yields a unique phase margin for a higher-order op-amp model.

### Q5. Is overshoot/ringing automatically instability?
No. The observed oscillation decays in the simulation, indicating a stable response for the tested conditions. Excessive overshoot may still be unacceptable for fast sensor measurements or ADC sampling soon after a step.

### Q6. Is the first time the waveform reaches 500 mV the settling time?
No. Settling time begins only after the **last** exit from the specified tolerance band. A crossing of 500 mV, or an earlier crossing into 490–510 mV, is insufficient if the output leaves the band again.

### Q7. The output goes below 490 mV after ~391 ns. Is that bad?
It invalidates the earlier ~391 ns **settling-time measurement**, but does not by itself indicate an unstable amplifier. The correct settling time is at the final return into the band, near ~538 ns in the supplied cursor screenshot.

### Q8. Does the cursor's `Freq` readout give ringing frequency?
No. LTspice cursor frequency can be the reciprocal of cursor time separation; it does not automatically identify damped ringing frequency. To estimate ringing frequency, measure the interval between successive same-polarity peaks.

### Q9. How does transient analysis differ from frequency response?
AC analysis probes sinusoidal small-signal gain and phase across frequency; transient analysis shows time evolution after a pulse or step. Poles and zeros influence both; high-frequency gain peaking can correspond to overshoot/ringing in the time domain.

### Q10. How does the virtual short depend on finite open-loop gain?
$$V_o=A_{OL}(V_{in}-\beta V_o)\Rightarrow A_{CL}=\frac{A_{OL}}{1+A_{OL}\beta}$$
$$V_d=V_+-V_-=\frac{V_o}{A_{OL}}$$
Large loop gain makes `Vd` small in linear negative-feedback operation. Saturation invalidates the linear virtual-short approximation.

### Q11. What did we previously do for phase margin, and why isn't this repetition?
We already created a dedicated LTspice injection schematic and obtained an approximate **51.8°** result. Rebuilding the same simple injection setup is unnecessary for this refresher. More rigorous return-ratio verification is optional advanced work, not an unfinished requirement for Case 2.

## 7. Interpretation and sign-off

**Completed for this EE refresher:** DC gain; sinusoidal transient; AC closed-loop sweep; gain peaking; approximate voltage-injection loop analysis; step overshoot; visual settling time; connection between loop phase, closed-loop peaking and ringing.

**Caveats:** The 51.8° margin remains approximate; the ~538 ns settling time is cursor-derived; the precise ringing frequency was not separately measured. Stability and transient performance may change with load, parasitics, layout, supply conditions and model accuracy.

**Next project:** Case 3 next steps (source reference: `../Case 3/Supplementary/Case 3 - Practical Sensor Conditioning - Next Steps.md`) — input common-mode and output swing, realistic supplies, noise, ADC input loading, filtering, and PCB constraints.


## Additional visual material

See Case 2 - Visual Schematics and Interactive Explorer (source reference: `Case 2 - Visual Schematics and Interactive Explorer.md`) and Case 2 - Theory Questions Extended (source reference: `Supplementary/Case 2 - Theory Questions Extended.md`) for original explanatory schematics, conceptual plots, an offline interactive damping explorer, and expanded answers to your questions.
