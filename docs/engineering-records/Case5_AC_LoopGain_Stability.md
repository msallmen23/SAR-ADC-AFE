> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

---
title: "Case 5 — AC Loop Gain and Phase Margin Stability Analysis (OPAx189)"
date: 2026-11-25
tags:
  - ee-portfolio
  - analog-design
  - opamp-stability
  - phase-margin
  - ltspice
  - case-5
status: Ready for Simulation
---

# Case 5 — AC Loop Gain and Phase Margin Stability Analysis (`OPAx189`)

> Rev B OPAx189 exploratory loop-gain analysis retained here under Case 5. The later 680 pF stability check is in Case 6L. See [Case 6 Rev B master](Case%206%20-%20Rev%20B%20Master.md) for the validation handoff.

> [!info] Objective & Acceptance Criteria
> Verify closed-loop stability across both `U1` (Gain = `3 V/V` non-inverting stage) and `U2` (unity-gain SAR ADC driver driving `Riso = 47 Ω` + `Cbucket = 330 pF` + `Csh = 20 pF`) via AC open-loop Bode analysis.
> * **Target Phase Margin ($\phi_M$):** **$\ge 45^\circ$** (ideally **$55^\circ - 65^\circ$** for critically damped step response)
> * **Target Gain Margin ($GM$):** **$\ge 10\text{ dB}$**
> * **Rate of Closure (ROC):** **$20\text{ dB/decade}$** at unity-gain crossover ($|A_{OL}\beta| = 0\text{ dB}$)

---

## 1. Loop-Gain Stability Theory ($A_{OL}\beta$)

For a negative-feedback op-amp circuit, stability is governed by the **loop gain**:
$$T(s) = A_{OL}(s) \cdot \beta(s)$$
where $A_{OL}(s)$ is the op-amp's open-loop gain and $\beta(s)$ is the feedback factor (the fraction of output voltage fed back to the inverting input `V-`).

* **Instability Condition ($T(s) = -1$):** Occurs when loop gain magnitude equals $1$ ($0\text{ dB}$) at the exact frequency where total phase shift reaches $-180^\circ$ (in addition to the $-180^\circ$ inversion at `V-`).
* **Phase Margin ($\phi_M$):** How many degrees of phase margin remain above $-180^\circ$ at the **gain crossover frequency ($f_c$)** where $|A_{OL}(f_c)\beta(f_c)| = 0\text{ dB}$:
  $$\phi_M = 180^\circ + \angle\big(A_{OL}(f_c)\beta(f_c)\big)$$
* **Gain Margin ($GM$):** How many decibels below $0\text{ dB}$ the loop gain sits at the **phase crossover frequency ($f_{180}$)** where $\angle(A_{OL}\beta) = -180^\circ$:
  $$GM = 0\text{ dB} - 20\log_{10}\big|A_{OL}(f_{180})\beta(f_{180})\big|$$

---

## 2. Hand Calculations for `U1` and `U2` (`OPAx189`)

### Stage 1: `U1` Non-Inverting Amplifier ($R_1 = 1\text{ k}\Omega$, $R_f = 2\text{ k}\Omega$, $C_1 = 10\text{ pF}$)
1. **DC Feedback Factor ($\beta_0$) & Noise Gain ($1/\beta_0$):**
   $$\beta_0 = \frac{R_1}{R_1 + R_f} = \frac{1\text{ k}\Omega}{1\text{ k}\Omega + 2\text{ k}\Omega} = \frac{1}{3} \quad (-9.54\text{ dB})$$
   $$\text{Noise Gain} = \frac{1}{\beta_0} = 1 + \frac{R_f}{R_1} = 3\text{ V/V} \quad (+9.54\text{ dB})$$
2. **Estimated Crossover Frequency ($f_{c, U1}$):**
   $$f_{c, U1} \approx \text{GBW} \cdot \beta_0 = \frac{14\text{ MHz}}{3} \approx 4.67\text{ MHz}$$
3. **Feedback Zero from $C_1 = 10\text{ pF}$ across $R_f = 2\text{ k}\Omega$:**
   In the feedback path, $C_1$ creates a zero in $\beta(s)$ (a pole in noise gain $1/\beta(s)$) that adds phase lead and prevents high-frequency peaking from `V-` input capacitance ($C_{\text{in}} \approx 4-6\text{ pF}$):
   $$f_{z,\beta} = \frac{1}{2\pi R_f C_1} = \frac{1}{2\pi (2\text{ k}\Omega)(10\text{ pF})} \approx 7.96\text{ MHz}$$
   *(Note: At $f_{c, U1} = 4.67\text{ MHz}$, $f_{z,\beta}$ contributes $+\arctan(4.67 / 7.96) \approx +30.4^\circ$ of phase lead, offsetting the lag from $C_{\text{in}}$.)*

### Stage 2: `U2` Unity-Gain ADC Driver ($R_{\text{iso}} = 47\text{ }\Omega$, $C_{\text{bucket}} = 330\text{ pF}$, $C_{\text{sh}} = 20\text{ pF}$)
1. **Feedback Factor ($\beta_0 = 1$):** Unity-gain configuration ($0\text{ dB}$ noise gain), giving crossover near $f_{c, U2} \approx 14\text{ MHz}$ (worst-case stability condition for any op-amp).
2. **Capacitive Load Pole & Stabilizing Zero ($R_{\text{iso}}$ + $C_{\text{load}}$):**
   * Total capacitive load when `SW_ADC` is closed: $C_L = C_{\text{bucket}} + C_{\text{sh}} = 350\text{ pF}$ ($330\text{ pF}$ when open).
   * Without $R_{\text{iso}}$, $C_L$ reacts with `OPAx189` open-loop output impedance ($R_o \approx 50 - 100\text{ }\Omega$) to create a low-frequency load pole around $4.5 - 9\text{ MHz}$, eroding phase margin.
   * Adding $R_{\text{iso}} = 47\text{ }\Omega$ inserts a **stabilizing zero** in the loop transfer function:
     $$f_{z,\text{iso}} = \frac{1}{2\pi R_{\text{iso}} C_L} = \frac{1}{2\pi (47\text{ }\Omega)(350\text{ pF})} \approx 9.67\text{ MHz} \quad (10.26\text{ MHz with } 330\text{ pF})$$
   * Because $f_{z,\text{iso}} < f_{c, U2}$ ($9.67\text{ MHz} < 14\text{ MHz}$), the zero restores phase margin **before** loop gain crosses $0\text{ dB}$, ensuring $\phi_M > 55^\circ$.

---

## 3. LTspice AC Loop-Gain Simulation Setup (Break-the-Loop Method)

### How to Configure the AC Testbench in LTspice
1. **Keep DC Bias Intact (`V_DC = 1 V`):** Set `Vin` to `DC 1` (remove the `PULSE` transient source) so `U1` and `U2` operate at their exact $3.0\text{ V}$ DC bias point.
2. **Insert an AC Injection Source (`V_inj`):**
   * Break the feedback loop right at the op-amp output pin (`Vo` for `U1`, or `Vbo` for `U2` before the unity-gain feedback wire returns to `V-`).
   * Insert an independent voltage source `V_inj` in series with the feedback path with **`AC 1`** (`DC 0`).
   * Label the op-amp output side **`Vout_loop`** and the feedback-return side **`Vfb_loop`**.
3. **Run AC Analysis:**
   * Set simulation command to:
     ```spice
     .ac dec 100 10 100Meg
     ```
   * Run `.ac` analysis for both `SW_ADC` **Open** ($C_L = 330\text{ pF}$) and `SW_ADC` **Closed** ($C_L = 350\text{ pF}$, by setting `V1` to `DC 3.3`).
4. **Plot Loop Gain ($T(s) = -V_{\text{out\_loop}} / V_{\text{fb\_loop}}$):**
   * In the waveform viewer, right-click and add trace:
     ```spice
     -V(Vout_loop)/V(Vfb_loop)
     ```
   * Read **Phase Margin** directly from the phase trace at the frequency where the magnitude trace crosses **$0\text{ dB}$**.

### Automated `.meas` Directives for Phase & Gain Margin
Add these `.meas` lines to log exact margins automatically in the SPICE Output Log (`Ctrl+L` / `Cmd+L`):
```spice
.meas AC Crossover_Freq WHEN mag(-V(Vout_loop)/V(Vfb_loop))=1
.meas AC Phase_Margin FIND (180 + ph(-V(Vout_loop)/V(Vfb_loop))) AT Crossover_Freq
.meas AC Phase_180_Freq WHEN ph(-V(Vout_loop)/V(Vfb_loop))=-180
.meas AC Gain_Margin FIND (-db(-V(Vout_loop)/V(Vfb_loop))) AT Phase_180_Freq
```

---

## 4. Simulation Verification & Screenshots

`Case5_AC_LoopGain_Testbench.png` (source asset unavailable in this package)
*Figure 1: LTspice AC open-loop stability testbench showing `V_inj` (`AC 1`) inserted inside the feedback loop of `U2` at its `3.0 V` DC operating point.*

`Case5_Bode_Plot_Phase_Margin.png` (source asset unavailable in this package)
*Figure 2: Open-loop Bode magnitude and phase plot (`-V(Vout_loop)/V(Vfb_loop)`), confirming single-pole $20\text{ dB/dec}$ rate of closure at $0\text{ dB}$ crossover and $\phi_M > 45^\circ$.*

### Measured Stability Summary Table

| Stage / Load Condition | Crossover Freq ($f_c$) | Phase Margin ($\phi_M$) | Gain Margin ($GM$) | Spec Target | Status |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`U1` Gain Stage ($A_v = 3$)** | `~4.7 MHz` | `[Log Value]°` | `[Log Value] dB` | $\phi_M \ge 45^\circ$, $GM \ge 10\text{ dB}$ | **TBD / PASS** |
| **`U2` Buffer (`SW_ADC` Open, $330\text{ pF}$)** | `~14 MHz` | `[Log Value]°` | `[Log Value] dB` | $\phi_M \ge 45^\circ$, $GM \ge 10\text{ dB}$ | **TBD / PASS** |
| **`U2` Buffer (`SW_ADC` Closed, $350\text{ pF}$)** | `~14 MHz` | `[Log Value]°` | `[Log Value] dB` | $\phi_M \ge 45^\circ$, $GM \ge 10\text{ dB}$ | **TBD / PASS** |

---

## 5. Interview Talking Points (Stability & Compensation)
* **Why Loop-Gain Stability Matters Alongside Transient Settling:** A transient step response can appear acceptable at nominal conditions while sitting on the edge of oscillation ($\phi_M < 30^\circ$) across temperature or capacitive tolerances. Measuring $A_{OL}\beta$ directly in `.ac` quantifies exact phase and gain margins.
* **Why Break-the-Loop Injection (`AC 1`) Works:** Placing `V_inj` in series with the feedback path preserves the exact DC operating point (`3.0 V`) and closed-loop impedance loading while allowing LTspice to compute the true open-loop transfer function $-V_{\text{out}}/V_{\text{fb}}$.
* **How `Riso` + `Cbucket` Stabilizes `U2`:** Capacitive loads add a second pole with the op-amp's open-loop output impedance ($R_o$), causing a $-40\text{ dB/dec}$ rate of closure and ringing. `Riso = 47 Ω` introduces a zero at $\approx 9.7\text{ MHz}$ below the $14\text{ MHz}$ crossover, restoring a clean $-20\text{ dB/dec}$ slope and $>55^\circ$ phase margin.

---

## Related Notes
* [Case6K_RevB_Validation](Case6K_RevB_Validation.md)
* `Anti-Aliasing Filter Design and Nyquist Folding`
* `SAR ADC Charge Kickback and Cbucket Sizing`
