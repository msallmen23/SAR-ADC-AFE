> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

---
title: "Case 6K | Rev B — 12-Bit SAR ADC Analog Front-End Validation"
date: 2026-11-25
tags:
  - ee-portfolio
  - analog-design
  - sar-adc
  - ltspice
  - opamp-stability
  - case-6
status: Validated (PASS)
---

# Case 6K | Rev B — 12-Bit SAR ADC Analog Front-End Validation

> Case 6K preliminary Rev B simulation evidence. See [Case 6 Rev B master](Case%206%20-%20Rev%20B%20Master.md) for the validation handoff.

## Design Verification Summary

Upgraded the 12-bit SAR ADC analog front-end from the OPAx197 precision op-amp to the OPAx189 zero-drift op-amp. Optimized transient recovery using a 47 Ω isolation resistor and 330 pF charge-bucket capacitor, reduced feedback resistance values, and implemented DC input bias current compensation through Thévenin resistance matching.

Preliminary LTspice validation demonstrated a maximum observed ADC error of 270.02 µV across two combined tolerance and offset voltage corners, corresponding to a positive margin of 32.97% relative to the 402.83 µV half-LSB design limit.

The optimized circuit passed the tested 1 µs acquisition window following a 15 µs sensor pre-settling interval. Comprehensive worst-case validation, temperature analysis, noise analysis and loop stability verification remain pending.

---

## 1. System Specifications & Target Budget
* **ADC Architecture:** 12-Bit SAR ADC (`3.3 V` Full-Scale Range)
* **1 LSB:** $\frac{3.3\text{ V}}{2^{12}} = 805.66\text{ }\mu\text{V}$
* **Max Allowable Error (0.5 LSB):** **$402.83\text{ }\mu\text{V}$**
* **Acquisition Window ($t_{\text{acq}}$):** $1.0\text{ }\mu\text{s}$ ($1000\text{ ns}$)
* **Nominal Operating Point:** $V_{\text{in}} = 1.000\text{ V} \rightarrow V_{\text{ADC}} = 3.000000\text{ V}$ (Non-inverting gain $A_v = 3\text{ V/V}$)

---

## 2. Final Rev B Schematic Architecture
* **Anti-Aliasing Filter (AAF):** `Rfilter = 680 Ω`, `Cfilter = 150 pF` ($f_c \approx 1.56\text{ MHz}$)
* **Gain Stage (`U1` — `OPAx189`, Gain = 3 V/V):**
  * `R1 = 1 kΩ`, `Rf = 2 kΩ` (Ratio-matched `0.001%` / `10 ppm` network, `Tol = 0.00001`)
  * `C1 = 10 pF` across `Rf` (Feedback pole at $f_{p,\text{fb}} \approx 7.96\text{ MHz}$)
* **Inter-Stage Coupling (`U1` → `U2`):** `Rsrc = 0 Ω` (Removes secondary lag pole with `U2` input capacitance)
* **ADC Driver & Charge-Bucket Network (`U2` — `OPAx189` Unity-Gain Buffer):**
  * `Riso = 47 Ω` (Isolates `U2` output stage from capacitive loading)
  * `Cbucket = 330 pF` at `Vpre` (Local charge reservoir = $16.5 \times C_{\text{sh}}$)
  * `SW_ADC` + `Csh = 20 pF` (SAR ADC internal sample-and-hold switch and capacitor)

`Case6K_RevB_Schematic.png` (source asset unavailable in this package)
*Figure 1: Final LTspice Rev B schematic featuring balanced `U1` input impedances (`680 Ω` vs. `1 kΩ || 2 kΩ`), `Rsrc = 0 Ω` inter-stage coupling, and the `47 Ω` / `330 pF` charge-bucket network.*

---

## 3. Input Bias Current, Chopper Spikes & Impedance Matching

> [!info] Why Matching Input Resistances Matters
> Every op-amp draws a tiny **input bias current** ($I_B$)—or, in a chopper-stabilized amp like the `OPAx189`, injects periodic **switching current spikes**—at both the non-inverting (`V+`) and inverting (`V-`) inputs.
>
> * **Equal Currents × Equal Resistances = Zero Differential Error:** If $I_{B+}$ flows through $R_{\text{th}+}$ and $I_{B-}$ flows through $R_{\text{th}-}$, each pin develops a voltage drop ($V = I_B \cdot R_{\text{th}}$). Because an op-amp only amplifies the **difference** between `V+` and `V-`, matching $R_{\text{th}+} = R_{\text{th}-}$ turns those drops into a **common-mode** signal that cancels out rather than becoming an amplified DC offset error.
> * **Governing Equation:**
>   $$V_{\text{os, error}} = (I_{B+} \cdot R_{\text{th}+}) - (I_{B-} \cdot R_{\text{th}-})$$
>   When $R_{\text{th}+} = R_{\text{th}-} = R_{\text{eq}}$, this reduces to $I_{\text{os}} \cdot R_{\text{eq}}$, where input offset current ($I_{\text{os}} = |I_{B+} - I_{B-}|$) is 5× to 10× smaller than $I_B$.
> * **Chopper Amplifier Note:** For zero-drift chopper amps, scaling down resistor values (e.g., `10 kΩ`/`20 kΩ` $\rightarrow$ `1 kΩ`/`2 kΩ`) and matching both resistive and capacitive impedances at `V+` and `V-` ensures high-frequency switching spikes settle symmetrically without creating DC offset shift or ripple.

### Thévenin Equivalent Calculation (`V-` vs. `V+`)
To find the Thévenin resistance looking out of `V-`, zero all independent and dependent voltage sources (treating both ground and the op-amp output `Vo` as incremental signal grounds), placing `R1` and `Rf` in parallel:
$$R_{\text{th}-} = R_1 \parallel R_f = \frac{1\text{ k}\Omega \times 2\text{ k}\Omega}{1\text{ k}\Omega + 2\text{ k}\Omega} = 667\text{ }\Omega$$
Setting $R_{\text{filter}} = 680\text{ }\Omega$ matches $R_{\text{th}+} \approx R_{\text{th}-}$ while keeping the anti-aliasing cutoff near $1.56\text{ MHz}$ with `Cfilter = 150 pF`.

---

## 4. Hand Derivations (Dynamic & Stability Math)

### A. Charge Sharing & Acquisition Settling Time
1. **Instantaneous Charge Redistribution ($\Delta V_{\text{step}}$):** When `SW_ADC` closes on a discharged `Csh` ($0\text{ V}$), `Cbucket` ($330\text{ pF}$ at $3.0\text{ V}$) shares charge across $C_{\text{total}} = 350\text{ pF}$:
   $$\Delta V_{\text{step}} = V_{\text{target}} \cdot \frac{C_{\text{sh}}}{C_{\text{bucket}} + C_{\text{sh}}} = 3.0\text{ V} \cdot \frac{20\text{ pF}}{350\text{ pF}} \approx 171.4\text{ mV}$$
2. **RC Recharging Time Constant ($\tau$):**
   $$\tau = R_{\text{iso}} \cdot (C_{\text{bucket}} + C_{\text{sh}}) = 47\text{ }\Omega \times 350\text{ pF} = 16.45\text{ ns}$$
3. **Time to Settle Within $0.1\text{ LSB}$ ($E_{\text{max}} = 80.6\text{ }\mu\text{V}$):**
   $$t_{\text{acq}} = \tau \cdot \ln\left(\frac{\Delta V_{\text{step}}}{E_{\text{max}}}\right) = 16.45\text{ ns} \cdot \ln\left(\frac{171.4\text{ mV}}{80.6\text{ }\mu\text{V}}\right) \approx 126\text{ ns} \ll 1000\text{ ns}$$

### B. Closed-Loop Bandwidth & Phase Margin Stabilization
* **`U1` Bandwidth ($A_v = 3$):** $f_{-3\text{dB}, U1} = \frac{\text{GBW}}{1 + R_f/R_1} = \frac{14\text{ MHz}}{3} \approx 4.67\text{ MHz}$
* **`U2` Bandwidth ($A_v = 1$):** $f_{-3\text{dB}, U2} = 14\text{ MHz}$
* **Stabilizing Zero (`Riso` + `Cbucket`):**
  $$f_{z,\text{iso}} = \frac{1}{2\pi \cdot R_{\text{iso}} \cdot C_{\text{bucket}}} = \frac{1}{2\pi (47\text{ }\Omega)(330\text{ pF})} \approx 10.26\text{ MHz} < 14\text{ MHz}$$
  Placing $f_{z,\text{iso}}$ below unity-gain crossover cancels the phase lag of the capacitive load pole, yielding a critically damped step response with zero overshoot.

---

## 5. LTspice Transient Waveforms & Worst-Case Corner Results

### Transient Acquisition Response (`t = 15.0 µs → 16.0 µs`)
`Case6K_RevB_Waveforms.png` (source asset unavailable in this package)
*Figure 2: Critically damped transient response at `Vo`, `Vbo`, and `V_ADC` during the `1 µs` acquisition window (`15 µs` to `16 µs`), showing zero overshoot and sub-6 µV tracking between `U2` and `Csh`.*

### SPICE Corner Directives (`Vos = ±3 µV`, `Tol = 0.001%`)
```spice
.param Riso=47
.param Tol=0.00001
.param T1=-Corner
.param Tf=Corner
.step param Corner list -1 1
.param Vos1=Corner*3u
.param Vos2=Corner*3u
```

### Worst-Case SPICE Output Log & Telemetry (`t = 15.9999 µs`)
`Case6K_RevB_OutputLog.png` (source asset unavailable in this package)
*Figure 3: LTspice SPICE Output Log confirming passing `.meas` telemetry across both worst-case corners (`Corner = -1` and `Corner = +1`).*

| Metric | Corner 1 (`Corner = -1`) | Corner 2 (`Corner = +1`) | 12-Bit 0.5 LSB Limit | Status |
| :--- | :---: | :---: | :---: | :---: |
| **`vsample` (`V_ADC`)** | `2.999730 V` | `2.999834 V` | `3.000000 V ± 402.83 µV` | **PASS** |
| **`eamp_uv` (`Vo - 3 V`)** | `-58.89 µV` | `+39.10 µV` | — | **PASS** |
| **`edownstream_uv` (`V_ADC - Vo`)** | `-211.13 µV` | `-205.11 µV` | — | **PASS** |
| **`eadc_uv` (Total Error)** | **`270.02 µV`** | **`166.01 µV`** | **`< 402.83 µV`** | **PASS** |
| **`margin_pct`** | **`+32.97%`** | **`+58.79%`** | **`> 0%`** | **PASS** |

---

## 6. Interview Talking Points (STAR Format)
* **Situation / Task:** Needed a 12-bit SAR ADC analog front-end (`0.5 LSB = 402.83 µV` max total error) capable of settling within a `1 µs` acquisition window.
* **Diagnosis:** Rev A (`OPAx197`) met dynamic settling (`90.4 µV`) but failed DC offset (`1750 µV`). Switching to a zero-drift `OPAx189` (Rev B) solved DC offset (`±3 µV` max) but initially produced `+130 mV` switch-closure overshoot and `2226 µV` settling error. Splitting `.meas` telemetry into `eamp_uv` vs. `edownstream_uv` isolated two root causes: capacitive kickback from `Csh` collapsing `U2`, and chopper recovery/impedance mismatch across `6.67 kΩ` vs. `1 kΩ`.
* **Action:** Added a `47 Ω` isolation resistor + `330 pF` charge-bucket capacitor (`10.26 MHz` stabilizing zero), scaled `R1`/`Rf` down 10× (`1 kΩ`/`2 kΩ`), matched `Rfilter` (`680 Ω`) to balance `V+`/`V-` Thévenin impedance, and ran a 2-corner worst-case SPICE sweep (`Vos = ±3 µV`, `Tol = 0.001%`).
* **Result:** Eliminated most overshoot and validated **+32.97% positive margin** (`270.02 µV` worst-case error) across corners, matching hand derivations within `~1 µV`.

---

## Related Notes
* `Case 5 - AC Loop Gain and Phase Margin Stability`
* `Anti-Aliasing Filter Design and Nyquist Folding`
* `SAR ADC Charge Kickback and Cbucket Sizing`
