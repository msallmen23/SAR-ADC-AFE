# Design decisions and hand checks

## From Rev A to Rev B

| Design item | Rev A · Case 5 reference | Rev B · final regression |
|---|---|---|
| Gain and buffer | OPAx197, gain 3 followed by unity | OPAx189, gain 3 followed by unity |
| Gain resistors and feedback capacitance | 10 kΩ / 20 kΩ / 1 pF | 1 kΩ / 2 kΩ / 10 pF |
| Input filter | 1 kΩ / 100 pF | 680 Ω / 150 pF |
| Output isolation and reservoir | 100 Ω reference, no discrete reservoir in the Case 5 transient | 47 Ω and 612 / 680 / 748 pF |
| Pre-settling / acquisition | 3 µs / 1 µs | 8 / 8.5 / 9 µs and 0.9 / 1 / 1.1 µs |

Both stages use ±12 V in the testbench. The 3.3 V figure sets the modeled ADC error budget.

- **Gain network.** Lower feedback resistor values reduce impedance and increase the load on U1. Holding $R_f C_f=20\,\mathrm{ns}$ preserves the feedback time constant. The input RC remains close to 100 ns in both revisions.
- **Offset.** U1 input offset is multiplied by its noise gain of about three. U2 input offset is passed at unity. I injected ±4 µV at each stage as a defined sweep assumption. The resulting error includes the behavior of the macromodels.
- **Stability and charge transfer.** U2 senses its output before the isolation resistor. The resistor isolates the capacitive load while adding impedance to the recovery path. A larger reservoir can reduce the initial voltage step and change the recharge dynamics. Fixed-switch loop gain and switched acquisition address different operating conditions.
- **Timing.** More time before sampling reduces one source of error and consumes cycle time. My isolated sweeps missed the 6 µs combined-corner failure. I used a joint sweep to see the effect of timing and capacitance on the sampled value.

## Hand calculations

A 1 V input gives $V_{\rm ideal}=(1+R_f/R_1)V_{\rm in}=3\,\mathrm{V}$. The final schematic measures at $t_s=T_{\rm pre}+T_{\rm acq}-0.1\,\mathrm{ns}$.

$$
\begin{aligned}
L &= \frac{3.3\,\mathrm{V}}{2^{12+1}}=402.83203125\,\mu\mathrm{V} \\
E &= [V_{\rm ADC}(t_s)-3\,\mathrm{V}]\cdot 10^6\quad(\mu\mathrm{V}) \\
H &= L-|E|\qquad M = 100H/L
\end{aligned}
$$

For an initially discharged 20 pF sample capacitor and a 680 pF reservoir initially at 3 V, instantaneous ideal charge sharing predicts a droop of $3(20)/(680+20)=85.71\,\mathrm{mV}$. This is a starting estimate for the switching event. The driver and resistive path determine how much error remains at $t_s$.

### Worst case from the final log

Step **1167** maps to corner **14**, configuration **18** and **85 °C**. That sets $T_{\rm pre}=8\,\mu\mathrm{s}$, $T_{\rm acq}=0.9\,\mu\mathrm{s}$ and $C_b=748\,\mathrm{pF}$. The log samples at **8.8999 µs** and gives **+175.88779204 µV**.

Corner 14 has $R_1$ low, $R_f$ high and both input offsets at +4 µV. With $\tau_R=10^{-5}$, the resistor-only shift is

$$
\Delta V_R=2\left[\frac{1+\tau_R}{1-\tau_R}-1\right]\,\mathrm{V}
\approx +40.0004\,\mu\mathrm{V}.
$$

The injected offsets add approximately $3(4)+4=16\,\mu\mathrm{V}$. Using the perturbed noise gain gives a combined static estimate of **+56.0006 µV**. The approximately **+119.8872 µV** residual includes settling, model effects and interactions at the sample time. Isolating the settling contribution would require a fully settled reference with the same corner and loading.

See the [final regression audit](../validation/README.md), [calculator](../calculators/README.md) and [engineering archive](engineering-records/README.md).
