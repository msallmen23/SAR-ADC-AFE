> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

---

tags:

- electrical-engineering
    
- analog-design
    
- sensor-amplifier
    
- SAR-ADC
    
- LTspice
    
- worst-case-analysis
    
- sensitivity-analysis
    
- error-budget
    
- precision-analog  
    status: In Progress
    

---

# Case 6 — Worst-Case Design Validation

> Historical Case 6 research record. Pending items in the research text describe the state at the time of writing. See [Case 6 Rev B master](Case%206%20-%20Rev%20B%20Master.md) for the validation handoff.

## 1. Executive Summary

The objective of Case 6 is to evaluate the robustness and accuracy of the 12-bit SAR ADC analog front-end (AFE) under non-ideal component conditions.

Previous cases established the nominal circuit functionality, closed-loop gain, frequency response, ADC acquisition performance, and feedback stability.

Case 6 expands the analysis beyond nominal component values to determine whether the circuit can maintain its half-LSB analog error requirement under worst-case conditions.

### Primary objectives

- Quantify the effect of feedback resistor tolerances.
    
- Determine the required resistor ratio accuracy.
    
- Evaluate precision matched resistor networks.
    
- Derive op-amp input offset voltage sensitivity.
    
- Verify analytical sensitivity coefficients using LTspice.
    
- Develop a combined worst-case error budget.
    
- Identify dominant sources of error.
    
- Implement appropriate error mitigation strategies.
    
- Validate the final circuit before hardware prototyping.
    

### Major findings to date

1. Standard ±1% resistors are insufficient for the uncalibrated half-LSB accuracy target.
    
2. Resistor ratio accuracy is more important than absolute resistance accuracy for DC gain.
    
3. Independent ±0.001% resistor tolerances passed the simulated resistor-only acquisition corners.
    
4. U1 input offset voltage is amplified by a factor of three.
    
5. U2 input offset voltage is amplified by a factor of one.
    
6. Assuming ±100 µV input offset per op-amp, the combined theoretical worst-case offset error is 400 µV.
    
7. Offset voltage alone consumes approximately 99.3% of the half-LSB error budget.
    
8. Further component selection or calibration is necessary to achieve robust worst-case accuracy.
    

---

## 2. Case 6 Quick Reference Map

```
flowchart TD
    A[Case 6: Worst-Case Design Validation]
    A --> B[6A: Resistor Tolerance Analysis]
    B --> C[6B: Matched Resistor Network]
    C --> D[6C: Op-Amp Offset Analysis]
    D --> E[6D: LTspice Sensitivity Verification]
    E --> F[6E: Combined Error Budget]
    F --> G[6F: Error Mitigation]
    G --> H[6G: Temperature and Noise]
    H --> I[Final Design Validation]
    I --> J[Hardware Prototyping]
    classDef done fill:#184e3a,color:#fff,stroke:#22c55e
    classDef active fill:#1e3a5f,color:#fff,stroke:#60a5fa
    class B,C,D,E done
    class F active
```

### Progress

- Resistor tolerance hand calculations
    
- Resistor sensitivity derivation
    
- DC resistor tolerance simulation
    
- Transient resistor tolerance simulation
    
- Matched resistor network design requirements
    
- U1 offset voltage derivation
    
- U2 offset voltage derivation
    
- Partial derivative sensitivity analysis
    
- Worst-case offset voltage calculation
    
- LTspice DC offset sensitivity verification
    
- Combined worst-case hand calculations
    
- Combined transient corner simulation
    
- Final matched resistor network part selection
    
- Offset error mitigation
    
- Temperature drift analysis
    
- Noise analysis
    
- Final error budget verification
    

---

## 3. Circuit Architecture and Design Basis

### System signal path

```
flowchart LR
    A["Sensor<br>0–1 V"] --> B["RC Filter<br>1 kΩ / 100 pF"]
    B --> C["U1: OPA2197<br>Gain = 3"]
    C --> D["Rsrc<br>3 kΩ"]
    D --> E["U2: OPA2197<br>Unity Buffer"]
    E --> F["Riso<br>100 Ω"]
    F --> G["ADC Switch<br>Ron = 10 Ω"]
    G --> H["Csh<br>20 pF"]
```

### Baseline circuit parameters

|Parameter|Symbol|Value|
|---|---|---|
|Sensor input range|$V_{in}$|0–1 V|
|Nominal amplifier output range|$V_o$|0–3 V|
|Amplifier closed-loop gain|$A_{CL1}$|3 V/V|
|Buffer closed-loop gain|$A_{CL2}$|1 V/V|
|Ground feedback resistor|$R_1$|10 kΩ|
|Feedback resistor|$R_f$|20 kΩ|
|Feedback capacitor|$C_1$|1 pF|
|Input filter resistor|$R_{filter}$|1 kΩ|
|Input filter capacitor|$C_{filter}$|100 pF|
|Interstage source resistor|$R_{src}$|3 kΩ|
|Isolation resistor|$R_{iso}$|100 Ω|
|ADC switch on-resistance|$R_{on}$|10 Ω|
|ADC sampling capacitor|$C_{SH}$|20 pF|
|Acquisition time|$t_{acq}$|1 µs|
|ADC resolution|$N$|12 bits|
|ADC reference voltage|$V_{ref}$|3.3 V|
|Positive supply|$V_{CC}$|+12 V|
|Negative supply|$V_{EE}$|−12 V|
|Operational amplifier|U1, U2|OPA2197|

### LTspice schematic — resistor tolerance analysis

`assets/Case6/Case6_ResistorTolerance_Schematic.png` (source asset unavailable in this package)

_Figure 6.1 — Original LTspice circuit with parameterized feedback resistors._

### Nominal feedback equations

$$  
A_{CL1}=1+\frac{R_f}{R_1}  
$$

$$  
A_{CL1}=1+\frac{20k}{10k}=3  
$$

$$  
\beta_1=\frac{R_1}{R_1+R_f}=\frac{1}{3}  
$$

$$  
\beta_2=1  
$$

For a finite open-loop gain:

$$  
A_{CL}=\frac{A_{OL}}{1+A_{OL}\beta}  
$$

For sufficiently large loop gain:

$$  
A_{CL}\approx\frac{1}{\beta}  
$$

---

## 4. ADC Accuracy Requirements

### ADC resolution

$$  
2^N=2^{12}=4096  
$$

### Least significant bit

$$  
V_{LSB}=\frac{V_{ref}}{2^N}  
$$

$$  
V_{LSB}=\frac{3.3}{4096}  
$$

$$  
\boxed{V_{LSB}=805.664\ \mu V}  
$$

### Maximum allowable analog error

The project adopts a half-LSB analog error target:

$$  
E_{limit}=\frac{V_{ref}}{2^{N+1}}  
$$

$$  
E_{limit}=\frac{3.3}{8192}  
$$

$$  
\boxed{E_{limit}=402.832\ \mu V}  
$$

### Error at the ADC sampling instant

For the 1 V sensor input test:

$$  
V_{target}=3V_{in}=3V  
$$

$$  
e_{ADC}(t)=V_{ADC}(t)-V_{target}  
$$

$$  
E_{ADC}=|e_{ADC}(t_{sample})|  
$$

### Remaining error budget

$$  
E_{remaining}=E_{limit}-E_{ADC}  
$$

### Percentage margin

$$  
M_{}=100\left(1-\frac{E_{ADC}}{E_{limit}}\right)  
$$

### Pass/fail criteria

$$  
E_{ADC}\leq E_{limit}\Rightarrow PASS  
$$

$$  
E_{ADC}>E_{limit}\Rightarrow FAIL  
$$

The half-LSB target is an allocated analog design requirement. It does not by itself guarantee total ADC system accuracy, because reference error, ADC INL, DNL, quantization, noise, and other non-idealities must also be considered.

### Nominal performance entering Case 6

| KPI                       | Value      |
| ------------------------- | ---------- |
| Acquisition time          | 1 µs       |
| Nominal ADC error         | 90.361 µV  |
| Maximum allowable error   | 402.832 µV |
| Remaining margin          | 312.471 µV |
| Percentage margin         | 77.57%     |
| Nominal simulation result | PASS       |

---

# Case 6A — Feedback Resistor Tolerance Analysis

## 5. Resistor Tolerance Theory

The amplifier output is dependent on the ratio of the feedback resistors:

$$  
V_o=V_{in}\left(1+\frac{R_f}{R_1}\right)  
$$

A deviation in either resistor changes the closed-loop gain.

Define the fractional resistor tolerance as:

$$  
T=\frac{\text{Tolerance in percent}}{100}  
$$

The actual resistor values can be expressed as:

$$  
R_{1,actual}=R_1(1+T_1T)  
$$

$$  
R_{f,actual}=R_f(1+T_fT)  
$$

Where:

$$  
T_1,T_f\in{-1,+1}  
$$

### Tolerance conversions

|Resistor tolerance|Fractional tolerance|ppm|
|---|---|---|
|±1%|0.01|10,000|
|±0.1%|0.001|1,000|
|±0.01%|0.0001|100|
|±0.001%|0.00001|10|

Tolerance is dimensionless. A fractional tolerance of 10 ppm is not itself a voltage error.

---

## 6. Exact Worst-Case Gain Equations

### Maximum gain

Maximum gain occurs when the feedback resistor increases and the ground feedback resistor decreases.

$$  
R_{f,max}=R_f(1+T)  
$$

$$  
R_{1,min}=R_1(1-T)  
$$

$$  
A_{CL,max}=1+\frac{R_f(1+T)}{R_1(1-T)}  
$$

### Minimum gain

$$  
A_{CL,min}=1+\frac{R_f(1-T)}{R_1(1+T)}  
$$

For the nominal resistor ratio of two:

$$  
\boxed{A_{CL,max}=1+2\frac{1+T}{1-T}}  
$$

$$  
\boxed{A_{CL,min}=1+2\frac{1-T}{1+T}}  
$$

### Exact output error

$$  
e_{R,max}=V_{in}(A_{CL,max}-3)  
$$

$$  
e_{R,min}=V_{in}(A_{CL,min}-3)  
$$

For a 1 V sensor input:

$$  
e_{R,max}=\frac{4T}{1-T}  
$$

$$  
e_{R,min}=-\frac{4T}{1+T}  
$$

The positive and negative worst-case errors are slightly asymmetric because the resistor ratio is nonlinear.

### Resistor tolerance corners

|R1 deviation|Rf deviation|Gain effect|
|---|---|---|
|−T|−T|Ratio unchanged|
|−T|+T|Maximum gain|
|+T|−T|Minimum gain|
|+T|+T|Ratio unchanged|

When both resistors change by the same percentage:

$$  
\frac{R_f(1+T)}{R_1(1+T)}=\frac{R_f}{R_1}  
$$

Therefore, the nominal gain is preserved.

This is the fundamental motivation for using a matched resistor network.

---

## 7. Partial Derivative Sensitivity Analysis

The output voltage is a multivariable function:

$$  
V_o=f(V_{in},R_1,R_f)  
$$

A partial derivative quantifies the sensitivity of the output to one variable while holding the other independent variables constant.

### Sensitivity to feedback resistance

$$  
\frac{\partial V_o}{\partial R_f}  
=\frac{V_{in}}{R_1}  
$$

At the nominal operating point:

$$  
\frac{\partial V_o}{\partial R_f}  
=\frac{1}{10000}  
$$

$$  
\boxed{  
\frac{\partial V_o}{\partial R_f}  
=100\ \mu V/\Omega  
}  
$$

### Sensitivity to ground feedback resistance

$$  
\frac{\partial V_o}{\partial R_1}  
=-\frac{V_{in}R_f}{R_1^2}  
$$

$$  
\frac{\partial V_o}{\partial R_1}  
=-\frac{20000}{10000^2}  
$$

$$  
\boxed{  
\frac{\partial V_o}{\partial R_1}  
=-200\ \mu V/\Omega  
}  
$$

### First-order total differential

$$  
dV_o=  
\frac{\partial V_o}{\partial R_f}dR_f+  
\frac{\partial V_o}{\partial R_1}dR_1  
$$

### Worst-case absolute error

$$  
|\Delta V_o|_{WC}\approx  
\left|\frac{\partial V_o}{\partial R_f}\Delta R_f\right|  
+  
\left|\frac{\partial V_o}{\partial R_1}\Delta R_1\right|  
$$

Since:

$$  
|\Delta R_f|=R_fT  
$$

$$  
|\Delta R_1|=R_1T  
$$

The first-order worst-case error becomes:

$$  
|\Delta V_o|_{WC}\approx  
2V_{in}\frac{R_f}{R_1}T  
$$

For the present circuit:

$$  
\boxed{|\Delta V_o|_{WC}\approx4V_{in}T}  
$$

At $V_{in}=1V$:

$$  
\boxed{E_R\approx4T\ V}  
$$

### Example: ±0.001% resistors

$$  
T=0.00001  
$$

$$  
\Delta R_1=10000(0.00001)=0.1\Omega  
$$

$$  
\Delta R_f=20000(0.00001)=0.2\Omega  
$$

$$  
E_R\approx  
|(100\ \mu V/\Omega)(0.2\Omega)|  
+  
|(-200\ \mu V/\Omega)(0.1\Omega)|  
$$

$$  
\boxed{E_R\approx40\ \mu V}  
$$

---

## 8. Theoretical Resistor Tolerance Results

|Individual tolerance|Minimum gain|Maximum gain|Maximum absolute output error|
|---|---|---|---|
|±1%|2.960396|3.040404|40,404.04 µV|
|±0.1%|2.996004|3.004004|4,004.00 µV|
|±0.01%|2.999600|3.000400|400.04 µV|
|±0.001%|2.999960|3.000040|40.00 µV|

These results assume ideal closed-loop gain behavior and exclude additional op-amp and ADC errors.

### Maximum permissible individual resistor tolerance

Using the nominal ADC error from previous cases:

$$  
E_{available}=402.832-90.361  
$$

$$  
E_{available}=312.471\ \mu V  
$$

Using the first-order resistor sensitivity:

$$  
4T\leq312.471\times10^{-6}  
$$

$$  
T_{max}\approx78.118\times10^{-6}  
$$

$$  
\boxed{T_{max}\approx0.007812}  
$$

This is a preliminary tolerance requirement based on the nominal simulation error. It must be tightened or reconsidered once the full offset, temperature, and noise budgets are included.

---

## 9. LTspice DC Resistor Tolerance Simulation

### Simulation setup

Set the input source to 1 V DC.

Set the ADC switch control to 3.3 V DC.

Parameterize the feedback resistors:

**R1**

```
{10k*(1+T1*Tol)}
```

**Rf**

```
{20k*(1+Tf*Tol)}
```

### Simulation directives

```
.include "OPAx197.lib"

.step param Tol list 0.01 0.001 0.0001 0.00001
.step param T1 list -1 1
.step param Tf list -1 1

.op
```

### Number of simulation corners

$$  
N_{corners}=4\times2\times2=16  
$$

### Plot expressions

```
V(vo)
V(vo)/V(vin)
V(vo)-3
```

### Original simulation plots

`assets/Case6/Case6_ResistorTolerance_DC_Sweep.png` (source asset unavailable in this package)

_Figure 6.2 — Output voltage and apparent DC gain versus fractional resistor tolerance._

`assets/Case6/Case6_ResistorTolerance_DC_WorstCorners.png` (source asset unavailable in this package)

_Figure 6.3 — Maximum and minimum output voltage at ±1% resistor tolerance._

### DC simulation results

|Parameter|LTspice result|
|---|---|
|Nominal amplifier output|3.000066 V|
|Minimum output at ±1%|2.9604611 V|
|Maximum output at ±1%|3.0404711 V|
|Peak-to-peak output spread|80.009937 mV|
|Minimum error relative to 3 V|−39.539 mV|
|Maximum error relative to 3 V|+40.471 mV|

The simulated results closely follow the theoretical resistor ratio calculations.

The nominal output is not exactly 3 V because the OPA2197 macromodel includes non-ideal behavior.

The expression $V_o/V_{in}$ represents an apparent DC gain at the specified operating point. When additive offset is present, it is not strictly equivalent to the incremental signal gain.

---

## 10. LTspice Transient Resistor Tolerance Analysis

The next objective was to determine how resistor tolerances affect the ADC voltage at the end of the acquisition interval.

### Sensor input

```
PULSE(0 1 0 1n 1n 5u 10u)
```

### ADC switch control

```
PULSE(0 3.3 3u 1n 1n 1u 6u)
```

### Switch model

```
.model SW_ADC SW(Ron=10 Roff=1G Vt=1.65 Vh=0)
```

### Transient analysis

```
.tran 0 4.5u 0 1n
```

### Acquisition timing

|Event|Time|
|---|---|
|Sensor step|0 µs|
|ADC acquisition begins|Approximately 3 µs|
|ADC sample measurement|3.9999 µs|
|ADC acquisition ends|Approximately 4 µs|
|Simulation ends|4.5 µs|

### Automated measurement directives

```
.meas TRAN Vsample FIND V(v_adc) AT=3.9999u

.meas TRAN Eadc PARAM abs(Vsample-3)

.meas TRAN Eadc_uV PARAM Eadc*1e6

.meas TRAN Margin_pct PARAM 100*(1-Eadc/(3.3/8192))

.meas TRAN Vo_sample FIND V(vo) AT=3.9999u

.meas TRAN Eamp_uV PARAM (Vo_sample-3)*1e6

.meas TRAN Edownstream_uV PARAM (Vsample-Vo_sample)*1e6
```

### Plot expressions

```
V(v_adc)
V(vo)-3
V(v_adc)-3
V(v_adc)-V(vo)
3.3/8192
-3.3/8192
```

### Original LTspice plots

`assets/Case6/Case6_ResistorTolerance_Transient_Schematic.png` (source asset unavailable in this package)

_Figure 6.4 — Transient resistor tolerance simulation configuration._

`assets/Case6/Case6_ResistorTolerance_Transient_Response.png` (source asset unavailable in this package)

_Figure 6.5 — ADC acquisition response and amplifier error across resistor tolerance corners._

`assets/Case6/Case6_ResistorTolerance_Error_Cursors.png` (source asset unavailable in this package)

_Figure 6.6 — Amplifier and ADC error measurements near the end of acquisition._

`assets/Case6/Case6_ResistorTolerance_Downstream_Error.png` (source asset unavailable in this package)

_Figure 6.7 — Downstream voltage error relative to the amplifier output._

---

## 11. Transient Error Decomposition

The signed ADC error can be separated into amplifier and downstream contributions.

$$  
e_{ADC}=V_{ADC}-3  
$$

Add and subtract the amplifier output voltage:

$$  
e_{ADC}=V_{ADC}-V_o+V_o-3  
$$

Therefore:

$$  
\boxed{e_{ADC}=e_{amp}+e_{downstream}}  
$$

Where:

$$  
e_{amp}=V_o-3  
$$

$$  
e_{downstream}=V_{ADC}-V_o  
$$

### Nominal simulation measurements

$$  
e_{amp}=66.041946\ \mu V  
$$

$$  
e_{downstream}=24.318695\ \mu V  
$$

$$  
e_{ADC}=66.041946+24.318695  
$$

$$  
\boxed{e_{ADC}=90.360641\ \mu V}  
$$

The amplifier contribution contains the modeled DC and residual dynamic errors at the sampling instant.

The downstream contribution includes buffer and acquisition-related errors. It should not be interpreted as pure acquisition settling error without establishing an appropriate fully settled reference.

### Original LTspice measurement logs

`assets/Case6/Case6_ResistorTolerance_ADC_Measurements.png` (source asset unavailable in this package)

`assets/Case6/Case6_ResistorTolerance_Margin_Amplifier_Measurements.png` (source asset unavailable in this package)

`assets/Case6/Case6_ResistorTolerance_Downstream_Measurements.png` (source asset unavailable in this package)

### Worst-case results by tolerance

|Individual tolerance|Maximum ADC error|Margin|Result|
|---|---|---|---|
|Nominal reference|90.361 µV|77.57%|PASS|
|±1%|40,495.396 µV|−9,952.45%|FAIL|
|±0.1%|4,094.601 µV|−916.45%|FAIL|
|±0.01%|490.427 µV|−21.74%|FAIL|
|±0.001%|130.415 µV|67.63%|PASS|

### Worst-case passing corner

For ±0.001% individual resistor tolerances:

$$  
E_{ADC,max}=130.414963\ \mu V  
$$

$$  
E_{remaining}=402.832031-130.414963  
$$

$$  
\boxed{E_{remaining}=272.417068\ \mu V}  
$$

$$  
\boxed{M=67.6255}  
$$

### Engineering observations

- The amplifier error increases significantly as resistor mismatch increases.
    
- The downstream error remains approximately 24.3–24.6 µV across the simulated corners.
    
- Feedback resistor mismatch primarily introduces gain error.
    
- Increasing ADC acquisition time cannot eliminate static resistor ratio error.
    
- The ±0.001% resistor-only corners satisfy the nominal half-LSB requirement.
    
- Passing resistor-only simulations does not establish full worst-case accuracy.
    

---

# Case 6B — Matched Resistor Network

## 12. Precision Resistor Network Selection

Rather than relying exclusively on individual absolute resistor tolerances, a precision matched resistor network can provide improved gain accuracy through controlled ratio tolerance and temperature tracking.

### Preliminary design requirements

|Parameter|Preliminary requirement|
|---|---|
|R1|10 kΩ|
|Rf|20 kΩ|
|Resistance ratio|2:1|
|Nominal gain|3 V/V|
|Ratio tolerance|≤0.005%|
|Relative TCR tracking|Preferably ≤1 ppm/°C|
|Final part number|Pending|
|Final ratio tolerance allocation|Pending combined error budget|

### Ratio error formulation

Define the nominal ratio:

$$  
k=\frac{R_f}{R_1}=2  
$$

Define fractional ratio error:

$$  
k_{actual}=k(1+\epsilon_k)  
$$

Then:

$$  
A_{CL}=1+k(1+\epsilon_k)  
$$

$$  
\Delta A_{CL}=k\epsilon_k  
$$

$$  
\boxed{\Delta V_o=V_{in}k\epsilon_k}  
$$

For a 0.005% ratio tolerance:

$$  
\epsilon_k=50\times10^{-6}  
$$

$$  
E_R=1(2)(50\times10^{-6})  
$$

$$  
\boxed{E_R=100\ \mu V}  
$$

### Individual tolerance versus ratio tolerance

Independent ±0.001% resistors produce approximately 20 ppm worst-case ratio mismatch.

A network specified at 0.005% ratio tolerance permits 50 ppm ratio mismatch.

Therefore, the preliminary 0.005% network requirement is not equivalent to the independent ±0.001% resistor simulation.

The final network specification must be determined from the combined error budget.

### Proposed LTspice network model

```
.param RatioTol=50u

.step param Ksign list -1 0 1

; R1 value
10k

; Rf value
{20k*(1+Ksign*RatioTol)}
```

This models the specified ratio error directly rather than independently varying the absolute resistor tolerances.

### Temperature tracking

For small resistance changes:

$$  
R_f(T)=R_{f0}(1+\alpha_f\Delta T)  
$$

$$  
R_1(T)=R_{10}(1+\alpha_1\Delta T)  
$$

The approximate fractional ratio drift is:

$$  
\epsilon_{ratio,T}\approx  
(\alpha_f-\alpha_1)\Delta T  
$$

Therefore:

$$  
\boxed{  
\Delta V_{o,T}\approx  
V_{in}\frac{R_f}{R_1}  
(\alpha_f-\alpha_1)\Delta T  
}  
$$

A matched network reduces the differential temperature coefficient between the feedback resistors.

### Engineering decision

A precision matched resistor network is the preferred design direction for improving gain accuracy and temperature tracking.

A specific component has not yet been selected or validated.

---

# Case 6C — Operational Amplifier Offset Voltage Analysis

## 13. Input Offset Voltage Theory

An actual op-amp requires a small differential input voltage to produce the desired output.

Input offset voltage can be modeled as an equivalent small DC voltage source at the input.

For the chosen positive offset polarity:

$$  
V_o=A_{OL}(V_+-V_-+V_{OS})  
$$

Two equivalent modeling methods were evaluated.

### Method 1 — Internal offset model

The sensor voltage is connected directly to the non-inverting input.

$$  
V_+=V_{in}  
$$

$$  
V_o=A_{OL}(V_{in}-V_-+V_{OS1})  
$$

### Method 2 — External equivalent offset source

The offset is modeled as a separate voltage source in series with the sensor signal.

$$  
V_+=V_{in}+V_{OS1}  
$$

$$  
V_o=A_{OL}(V_+-V_-)  
$$

Both methods yield the same result when the offset is included only once.

### Modeling lesson

Do not include the offset in both the external input source and the internal differential input equation.

Doing so incorrectly produces:

$$  
V_o\propto V_{in}+2V_{OS1}  
$$

This double-counts the same physical offset.

---

## 14. U1 Offset Voltage Derivation

### Ideal high-loop-gain model

Starting with:

$$  
V_+-V_-+V_{OS1}\approx0  
$$

Rearrange:

$$  
V_-=V_++V_{OS1}  
$$

The feedback voltage is:

$$  
V_-=\beta_1V_o  
$$

Where:

$$  
\beta_1=\frac{R_1}{R_1+R_f}  
$$

Substitute:

$$  
\beta_1V_o=V_{in}+V_{OS1}  
$$

Solve for the output:

$$  
V_o=\frac{1}{\beta_1}(V_{in}+V_{OS1})  
$$

$$  
\boxed{  
V_o=  
\left(1+\frac{R_f}{R_1}\right)  
(V_{in}+V_{OS1})  
}  
$$

For the current circuit:

$$  
\boxed{V_o=3(V_{in}+V_{OS1})}  
$$

Expand:

$$  
V_o=3V_{in}+3V_{OS1}  
$$

The U1 input offset is amplified by the noise gain of three.

### U1 offset sensitivity


$$
1+\frac{R_f}{R_1}  
$$  $$
\boxed{  
\frac{\partial V_o}{\partial V_{OS1}}=3  
}  
$$

### Physical interpretation

For every 1 µV change in U1 input offset voltage, the amplifier output changes by approximately 3 µV.

---

## 15. Finite Open-Loop Gain Derivation

Using the external equivalent offset source:

$$  
V_+=V_{in}+V_{OS1}  
$$

$$  
V_-=\beta_1V_o  
$$

$$  
V_o=A_{OL1}(V_+-V_-)  
$$

Substitute:

$$  
V_o=A_{OL1}(V_{in}+V_{OS1}-\beta_1V_o)  
$$

Expand:

$$  
V_o=A_{OL1}(V_{in}+V_{OS1})  
-A_{OL1}\beta_1V_o  
$$

Collect output terms:

$$  
V_o(1+A_{OL1}\beta_1)  
=A_{OL1}(V_{in}+V_{OS1})  
$$

Therefore:

$$  
\boxed{  
V_o=  
\frac{A_{OL1}}{1+A_{OL1}\beta_1}  
(V_{in}+V_{OS1})  
}  
$$

### Finite offset sensitivity
$$
\frac{A_{OL1}}{1+A_{OL1}\beta_1}  
$$

Taking the limit as open-loop gain approaches infinity:

$$  
\lim_{A_{OL1}\rightarrow\infty}  
\frac{\partial V_o}{\partial V_{OS1}}  
=\frac{1}{\beta_1}  
$$

$$  
\boxed{  
\lim_{A_{OL1}\rightarrow\infty}  
\frac{\partial V_o}{\partial V_{OS1}}=3  
}  
$$

### Original handwritten derivations

`assets/Case6/Case6_U1_Offset_HandCalculations.png` (source asset unavailable in this package)

_Figure 6.8 — Hand derivation of ideal and finite-gain offset sensitivity._

---

## 16. U2 Buffer Offset Voltage Derivation

U2 is configured as a unity-gain voltage follower.

$$  
\beta_2=1  
$$

$$  
A_{CL2}\approx1  
$$

Using the external equivalent offset model and neglecting the DC voltage drop across the interstage resistor:

$$  
V_{bi}=V_o+V_{OS2}  
$$

$$  
V_{bo}=A_{CL2}(V_o+V_{OS2})  
$$

For ideal unity gain:

$$  
V_{bo}=V_o+V_{OS2}  
$$

Substitute the U1 output:

$$  
V_{bo}=  
\left(1+\frac{R_f}{R_1}\right)  
(V_{in}+V_{OS1})+V_{OS2}  
$$

For the nominal resistor values:

$$  
\boxed{  
V_{bo}=3V_{in}+3V_{OS1}+V_{OS2}  
}  
$$

### Finite-gain cascaded model

$$  
G_1=\frac{A_{OL1}}{1+A_{OL1}\beta_1}  
$$

$$  
G_2=\frac{A_{OL2}}{1+A_{OL2}\beta_2}  
$$

$$  
\boxed{  
V_{bo}=G_2[G_1(V_{in}+V_{OS1})+V_{OS2}]  
}  
$$

### Offset sensitivity coefficients

$$  
\frac{\partial V_{bo}}{\partial V_{OS1}}  
=G_1G_2  
$$

$$  
\frac{\partial V_{bo}}{\partial V_{OS2}}  
=G_2  
$$

Under ideal closed-loop gain assumptions:

$$  
\boxed{  
\frac{\partial V_{bo}}{\partial V_{OS1}}=3  
}  
$$

$$  
\boxed{  
\frac{\partial V_{bo}}{\partial V_{OS2}}=1  
}  
$$

### Signal and error propagation

```
flowchart LR
    A["Vin"] --> B((+))
    O1["Vos1"] --> B
    B --> C["Gain = 3"]
    C --> D((+))
    O2["Vos2"] --> D
    D --> E["Gain = 1"]
    E --> F["Vbo"]
```

The first-stage offset passes through both amplifiers, whereas the second-stage offset passes through only the unity-gain buffer.

### Original handwritten derivation

`assets/Case6/Case6_Cascaded_Offset_HandCalculations.png` (source asset unavailable in this package)

_Figure 6.9 — Cascaded amplifier and buffer offset sensitivity calculations._

---

## 17. Partial Derivatives and Geometric Interpretation

For the ideal cascaded system:

$$  
V_{bo}=3V_{in}+3V_{OS1}+V_{OS2}  
$$

The output is a multivariable linear function of the two offset voltages when the sensor input is fixed.

### First partial derivatives

$$  
\frac{\partial V_{bo}}{\partial V_{OS1}}=3  
$$

$$  
\frac{\partial V_{bo}}{\partial V_{OS2}}=1  
$$

When plotting $V_{bo}$ versus $V_{OS1}$:

- The slope of each line represents U1 offset sensitivity.
    
- Each line corresponds to a fixed value of $V_{OS2}$.
    
- Changing $V_{OS2}$ translates the line vertically.
    
- The lines remain parallel under the ideal linear model.
    

### Vertical separation between parallel lines

$$  
\Delta V_{bo}=  
\frac{\partial V_{bo}}{\partial V_{OS2}}  
\Delta V_{OS2}  
$$

For a 100 µV change in U2 offset:

$$  
\Delta V_{bo}=1(100\ \mu V)  
$$

$$  
\boxed{\Delta V_{bo}=100\ \mu V}  
$$

The vertical separation is determined by the first partial derivative with respect to the second offset variable, multiplied by its change.

It is not a second-order derivative.

### Second-order derivatives

$$  
\frac{\partial^2V_{bo}}{\partial V_{OS1}^2}=0  
$$

$$  
\frac{\partial^2V_{bo}}{\partial V_{OS2}^2}=0  
$$

$$  
\frac{\partial^2V_{bo}}  
{\partial V_{OS1}\partial V_{OS2}}=0  
$$

These are zero for the ideal linear model because the sensitivity coefficients are constant.

### Engineering interpretation

Partial derivatives allow a circuit designer to quantify how strongly individual component parameters affect the final output.

This is a fundamental tool in:

- Analog error budgeting
    
- Component tolerance analysis
    
- Worst-case circuit analysis
    
- Temperature sensitivity
    
- Statistical design analysis
    
- Circuit optimization
    

---

## 18. Worst-Case Combined Offset Voltage Error

Assume each op-amp has an input offset bound of:

$$  
|\Delta V_{OS1}|=100\ \mu V  
$$

$$  
|\Delta V_{OS2}|=100\ \mu V  
$$

These are the assumed bounds used for the current analysis. The final device specification must be verified for the intended operating temperature and conditions.

### Total differential

$$  
dV_{bo}=  
\frac{\partial V_{bo}}{\partial V_{OS1}}dV_{OS1}  
+  
\frac{\partial V_{bo}}{\partial V_{OS2}}dV_{OS2}  
$$

### Worst-case magnitude

$$  
|\Delta V_{bo}|_{WC}=  
\left|  
\frac{\partial V_{bo}}{\partial V_{OS1}}  
\Delta V_{OS1}  
\right|  
+  
\left|  
\frac{\partial V_{bo}}{\partial V_{OS2}}  
\Delta V_{OS2}  
\right|  
$$

Substitute:

$$  
|\Delta V_{bo}|_{WC}  
=|3(100\ \mu V)|+|1(100\ \mu V)|  
$$

$$  
|\Delta V_{bo}|_{WC}=300\ \mu V+100\ \mu V  
$$

$$  
\boxed{|\Delta V_{bo}|_{WC}=400\ \mu V}  
$$

### Offset polarity corners

|Vos1|Vos2|Ideal output offset|
|---|---|---|
|−100 µV|−100 µV|−400 µV|
|−100 µV|+100 µV|−200 µV|
|+100 µV|−100 µV|+200 µV|
|+100 µV|+100 µV|+400 µV|

### Half-LSB budget utilization

$$  
U=\frac{E_{OS}}{E_{limit}}  
$$

$$  
U=\frac{400}{402.832031}  
$$

$$  
\boxed{U=0.992970}  
$$

$$  
\boxed{U_{}=99.297}\% \ 
$$

This ratio is dimensionless and represents the fraction of the half-LSB error budget consumed.

### Remaining error budget

$$  
E_{remaining}=402.832031-400  
$$

$$  
\boxed{E_{remaining}=2.832031\ \mu V}  
$$

### Percentage margin

$$  
M_{}=100(1-0.992970)  
$$

$$  
\boxed{M_{}=0.70303\%}\  
$$

### Equivalent ADC LSB error

$$  
E_{OS,LSB}=\frac{400}{805.664}  
$$

$$  
\boxed{E_{OS,LSB}=0.496485\ LSB}  
$$

### Original handwritten calculation

`assets/Case6/Case6_WorstCase_Offset_HandCalculations.png` (source asset unavailable in this package)

_Figure 6.10 — Worst-case offset error calculated using partial derivative sensitivity coefficients._

### Conclusion

Offset voltage alone nearly exhausts the entire analog error budget.

Although the isolated theoretical offset calculation technically passes, it leaves insufficient practical margin for other error sources.

---

# Case 6D — LTspice Offset Sensitivity Verification

## 19. Simulation Configuration

Two independent equivalent offset voltage sources were inserted into the existing AFE circuit.

- Vos1 was inserted between the input RC filter and the non-inverting input of U1.
    
- Vos2 was inserted between the U1 output and the interstage source resistor leading to U2.
    

The original passive components were retained to preserve the baseline circuit configuration.

### Components retained

- Rfilter = 1 kΩ
    
- Cfilter = 100 pF
    
- C1 = 1 pF
    
- Rsrc = 3 kΩ
    
- Riso = 100 Ω
    
- Csh = 20 pF
    

At DC steady state, ideal capacitors behave as open circuits. Resistors may still contribute errors through input bias currents and loading.

### LTspice schematic

`assets/Case6/Case6_OpAmpOffset_Schematic.png` (source asset unavailable in this package)

_Figure 6.11 — OPA2197 amplifier and buffer with independent external offset voltage sources._

### Offset source values

```
{Vos1}
```

```
{Vos2}
```

### DC analysis directives

```
.include "OPAx197.lib"

.step param Vos1 list -100u 0 100u
.step param Vos2 list -100u 0 100u

.op
```

### Number of offset combinations

$$  
N_{corners}=3\times3=9  
$$

### Input and switch settings

```
Vin = 1V DC

Vswitch = 3.3V DC
```

### Plot expressions

```
V(vo)
V(vbo)
V(vo)/V(vin)
V(vo)-3
V(vbo)-3
```

### Simulation limitation

The OPA2197 macromodel already exhibits nominal non-ideal behavior.

External offset voltage sources introduce additional controlled perturbations around that nominal model.

Therefore, the external offset sweep is appropriate for sensitivity verification but must not automatically be interpreted as the complete physical device offset distribution.

The existing model offset must be accounted for before conducting final worst-case simulations.

---

## 20. U1 Offset Sensitivity Results

### Original simulation plot

`assets/Case6/Case6_U1_Offset_Sensitivity.png` (source asset unavailable in this package)

_Figure 6.12 — Amplifier output voltage versus U1 input offset voltage._

### Cursor measurements

|Parameter|Value|
|---|---|
|Initial offset|0 µV|
|Final offset|−100 µV|
|Initial amplifier output|Approximately 3.000066 V|
|Final amplifier output|Approximately 2.9997661 V|
|Output change|−299.93057 µV|
|Input offset change|−100 µV|
|Measured slope|2.99931 V/V|
|Theoretical slope|3 V/V|

### Simulated sensitivity

$$  
S_{OS1}\approx\frac{\Delta V_o}{\Delta V_{OS1}}  
$$

$$  
S_{OS1}=\frac{-299.93057}{-100}  
$$

$$  
\boxed{S_{OS1}=2.9993057}  
$$

### Percentage deviation from theory

$$
100\left|\frac{2.9993057-3}{3}\right|  
$$

$$  
\boxed{\text{Deviation}\approx0.02314}  
$$

The simulation verifies that U1 amplifies input offset voltage by approximately three.

### Apparent DC gain plot

`assets/Case6/Case6_U1_Offset_Apparent_Gain.png` (source asset unavailable in this package)

_Figure 6.13 — Amplifier output and apparent DC gain during offset variation._

Since the input is fixed at 1 V:

$$  
\frac{V_o}{V_{in}}=V_o  
$$

Numerically, the plots are identical when expressed in their respective units.

The offset changes the DC output intercept; it does not necessarily change the true incremental signal gain.

---

## 21. Cascaded Buffer Offset Sensitivity Results

### Original simulation plot

`assets/Case6/Case6_Buffer_Offset_Parallel_Traces.png` (source asset unavailable in this package)

_Figure 6.14 — Buffer output voltage versus Vos1 for three fixed Vos2 values._

The three traces correspond to:

$$  
V_{OS2}=-100\ \mu V  
$$

$$  
V_{OS2}=0  
$$

$$  
V_{OS2}=+100\ \mu V  
$$

### U1 offset sensitivity measured at buffer output

`assets/Case6/Case6_Buffer_Vos1_Slope_Negative.png` (source asset unavailable in this package)

`assets/Case6/Case6_Buffer_Vos1_Slope_Positive.png` (source asset unavailable in this package)

### Cursor results

|Measurement|Simulated sensitivity|
|---|---|
|Vos1 change from −100 µV to 0 µV|2.99931 V/V|
|Vos1 change from 0 µV to +100 µV|3.00169 V/V|
|Theoretical sensitivity|3 V/V|

The small differences are consistent with the non-ideal model and numerical measurement behavior. Their exact cause was not isolated.

### U2 offset sensitivity

`assets/Case6/Case6_Buffer_Vos2_Vertical_Separation.png` (source asset unavailable in this package)

_Figure 6.15 — Vertical separation between adjacent buffer output traces at constant Vos1._

At a fixed U1 offset voltage:

$$  
|\Delta V_{bo}|=99.897385\ \mu V  
$$

$$  
|\Delta V_{OS2}|=100\ \mu V  
$$

Therefore:

$$  
S_{OS2}\approx  
\frac{99.897385}{100}  
$$

$$  
\boxed{S_{OS2}=0.99897385}  
$$

### Percentage deviation

$$  
%\text{Deviation}  
=100|0.99897385-1|  
$$

$$  
\boxed{\text{Deviation}=0.102615}  
$$

### Verification summary

|Sensitivity|Analytical|Simulated|
|---|---|---|
|∂Vo/∂Vos1|3|2.99931|
|∂Vbo/∂Vos1|3|2.99931–3.00169|
|∂Vbo/∂Vos2|1|0.998974|

The LTspice results verify the analytical sensitivity coefficients to within approximately 0.11%.

---

# Case 6E — Combined Worst-Case Error Analysis

## 22. Multivariable Circuit Model

The next stage combines the previously analyzed resistor and offset errors.

Under ideal closed-loop gain assumptions:

$$  
V_{bo}=  
\left(1+\frac{R_f}{R_1}\right)  
(V_{in}+V_{OS1})+V_{OS2}  
$$

The buffer output is a function of multiple independent parameters:

$$  
V_{bo}=f(V_{in},R_1,R_f,V_{OS1},V_{OS2})  
$$

Holding the sensor input constant:

$$  
\begin{aligned}  
dV_{bo}={}&  
\frac{\partial V_{bo}}{\partial R_1}dR_1\  
&+\frac{\partial V_{bo}}{\partial R_f}dR_f\  
&+\frac{\partial V_{bo}}{\partial V_{OS1}}dV_{OS1}\  
&+\frac{\partial V_{bo}}{\partial V_{OS2}}dV_{OS2}  
\end{aligned}  
$$

### General sensitivity coefficients

$$  
\frac{\partial V_{bo}}{\partial R_1}  
=-\frac{R_f(V_{in}+V_{OS1})}{R_1^2}  
$$

$$  
\frac{\partial V_{bo}}{\partial R_f}  
=\frac{V_{in}+V_{OS1}}{R_1}  
$$

$$  
\frac{\partial V_{bo}}{\partial V_{OS1}}  
=1+\frac{R_f}{R_1}  
$$

$$  
\frac{\partial V_{bo}}{\partial V_{OS2}}=1  
$$

### First-order worst-case error equation

$$  
\begin{aligned}  
|\Delta V_{bo}|_{WC}\approx{}&  
\left|\frac{\partial V_{bo}}{\partial R_1}\Delta R_1\right|\  
&+\left|\frac{\partial V_{bo}}{\partial R_f}\Delta R_f\right|\  
&+\left|\frac{\partial V_{bo}}{\partial V_{OS1}}\Delta V_{OS1}\right|\  
&+\left|\frac{\partial V_{bo}}{\partial V_{OS2}}\Delta V_{OS2}\right|  
\end{aligned}  
$$

### Nominal sensitivity matrix

Evaluated at a 1 V input and zero additional offset:

|Parameter|Sensitivity|Assumed maximum deviation|
|---|---|---|
|R1|−200 µV/Ω|0.1 Ω|
|Rf|+100 µV/Ω|0.2 Ω|
|Vos1|3 V/V|100 µV|
|Vos2|1 V/V|100 µV|

### Preliminary combined error budget

|Error source|Worst-case contribution|
|---|---|
|R1 tolerance|20 µV|
|Rf tolerance|20 µV|
|U1 offset|300 µV|
|U2 offset|100 µV|
|Additional residual errors|Pending|
|Half-LSB error limit|402.832 µV|

The combined calculation is the next exercise and has not yet been independently completed or verified through a combined LTspice corner simulation.

### Important distinction

The nominal simulated ADC error of 90.361 µV must not simply be added to the full physical offset specification without examining which offset contributions are already included in the nominal macromodel.

A final error budget must avoid double-counting.

---

## 23. Planned Combined LTspice Corner Simulation

After completing the combined hand calculation, configure a transient simulation containing both resistor mismatch and controlled offset perturbations.

### Proposed directives

```
.param Tol=0.00001

.step param T1 list -1 1
.step param Tf list -1 1

.step param Vos1 list -100u 100u
.step param Vos2 list -100u 100u

.tran 0 4.5u 0 1n
```

### Number of corners

$$  
N_{corners}=2^4=16  
$$

### Proposed measurements

```
.meas TRAN Vsample FIND V(v_adc) AT=3.9999u

.meas TRAN Eadc PARAM abs(Vsample-3)

.meas TRAN Eadc_uV PARAM Eadc*1e6

.meas TRAN Margin_pct PARAM 100*(1-Eadc/(3.3/8192))
```

### Required validation

- Identify the maximum positive error.
    
- Identify the maximum negative error.
    
- Determine the worst absolute ADC error.
    
- Compare the result against analytical predictions.
    
- Account for the macromodel's nominal offset.
    
- Repeat using the selected matched resistor network specification.
    
- Determine the remaining budget for other non-idealities.
    

**Status: Planned — results not yet available.**

---

# Case 6F — Engineering Tradeoffs and Design Decisions

## 24. Error Mitigation Strategies

### Option 1 — Precision matched resistor network

Advantages:

- Improved resistor ratio accuracy.
    
- Improved relative temperature tracking.
    
- Reduced gain variation.
    
- Improved repeatability between manufactured circuits.
    

Disadvantages:

- Increased component cost.
    
- Limited available resistance ratios.
    
- Potential sourcing constraints.
    
- Does not eliminate op-amp offset.
    

### Option 2 — Lower-offset operational amplifier

Advantages:

- Reduces static DC offset error.
    
- Improves low-level signal accuracy.
    
- Reduces calibration requirements.
    

Disadvantages:

- Potential bandwidth limitations.
    
- Potential slew-rate limitations.
    
- Different capacitive load stability behavior.
    
- Increased cost.
    
- Requires revalidation of acquisition and feedback stability.
    

A replacement amplifier cannot be selected based solely on its offset voltage specification.

### Option 3 — Zero-offset and gain calibration

A two-point calibration can compensate for static gain and offset errors.

Assume:

$$  
V_{ADC}=mV_{in}+b  
$$

Using two known calibration points:

$$  
m=\frac{V_{ADC,2}-V_{ADC,1}}  
{V_{in,2}-V_{in,1}}  
$$

$$  
b=V_{ADC,1}-mV_{in,1}  
$$

The corrected sensor voltage is:

$$  
\boxed{  
V_{in,corrected}=\frac{V_{ADC}-b}{m}  
}  
$$

Advantages:

- Can compensate for static gain error.
    
- Can compensate for static offset.
    
- May allow less expensive components.
    
- Can improve system-level accuracy.
    

Disadvantages:

- Requires calibration infrastructure.
    
- Calibration uncertainty contributes additional error.
    
- Temperature drift can reduce calibration effectiveness.
    
- Does not correct random noise.
    
- Does not necessarily correct nonlinear or dynamic settling errors.
    

### Option 4 — Increase ADC acquisition time

Advantages:

- Reduces dynamic acquisition error.
    
- Allows additional buffer recovery.
    
- Can improve settling margin.
    

Disadvantages:

- Reduces maximum sampling throughput.
    
- Does not eliminate static gain error.
    
- Does not eliminate static offset voltage.
    

The previous 1 µs acquisition time remains the baseline unless further validation demonstrates that a change is necessary.

---

## 25. Engineering Decision Matrix

|Strategy|Gain error|Offset error|Settling error|Temperature drift|
|---|---|---|---|---|
|Matched resistor network|Improves|No direct effect|No direct effect|Improves ratio tracking|
|Lower-offset op-amp|Limited effect|Improves|Device dependent|Device dependent|
|Two-point calibration|Compensates|Compensates|Limited effect|Limited without recalibration|
|Longer acquisition time|No direct effect|No direct effect|Improves|No direct effect|

### Current design decisions

1. Retain the existing OPA2197 baseline until the combined error budget is completed.
    
2. Pursue a precision 2:1 matched resistor network.
    
3. Retain the 100 Ω isolation resistor.
    
4. Retain the 1 µs acquisition interval.
    
5. Retain the existing RC filter and feedback capacitor during validation.
    
6. Evaluate lower-offset devices or calibration if the combined error exceeds the allowable budget.
    
7. Avoid unnecessary circuit modifications until the dominant error sources have been quantified.
    

---

# Case 6G — Remaining Environmental and System Validation

## 26. Temperature Drift Analysis

Pending analysis includes:

- Feedback resistor ratio drift.
    
- Op-amp input offset voltage drift.
    
- Input bias current variation.
    
- ADC reference temperature drift.
    
- Operating temperature range.
    

For an offset drift coefficient:

$$  
\alpha_{OS}=\frac{\Delta V_{OS}}{\Delta T}  
$$

The input offset change is:

$$  
\Delta V_{OS}=\alpha_{OS}\Delta T  
$$

The approximate combined output drift is:

$$  
\boxed{  
\Delta V_{bo,T}\approx  
(3\alpha_{OS1}+\alpha_{OS2})\Delta T  
}  
$$

This expression addresses offset drift only. Resistor ratio drift and other temperature-dependent effects require separate contributions.

---

## 27. Noise Analysis

Pending analysis includes:

- Resistor thermal noise.
    
- Op-amp voltage noise.
    
- Op-amp current noise.
    
- Integrated output noise.
    
- ADC sampling capacitor thermal noise.
    
- Reference noise.
    

### Resistor thermal noise density

$$  
e_n=\sqrt{4k_BTR}  
$$

Units:

$$  
V/\sqrt{Hz}  
$$

### Integrated RMS noise

$$  
V_{n,RMS}=  
\sqrt{\int_{f_L}^{f_H}S_v(f),df}  
$$

For constant voltage noise density and a defined equivalent noise bandwidth:

$$  
V_{n,RMS}=e_n\sqrt{BW_{ENBW}}  
$$

### Sampling capacitor thermal noise

An idealized sampled thermal noise estimate is:

$$  
V_{n,RMS}=\sqrt{\frac{k_BT}{C_{SH}}}  
$$

Random noise must be evaluated using an appropriate RMS or statistical criterion rather than treated as an arbitrary deterministic maximum.

**Status: Pending.**

---

# 28. Case 6 KPI Dashboard

|KPI|Result|Status|
|---|---|---|
|ADC resolution|12 bits|Defined|
|ADC reference|3.3 V|Defined|
|Half-LSB limit|402.832 µV|Defined|
|Nominal gain|3 V/V|Verified|
|Nominal acquisition time|1 µs|Baseline|
|Nominal ADC error|90.361 µV|PASS|
|Nominal error margin|77.57%|PASS|
|±1% resistor worst-case ADC error|40.495 mV|FAIL|
|±0.1% resistor worst-case ADC error|4.095 mV|FAIL|
|±0.01% resistor worst-case ADC error|490.427 µV|FAIL|
|±0.001% resistor worst-case ADC error|130.415 µV|PASS|
|±0.001% resistor corner margin|67.63%|PASS|
|Theoretical U1 offset sensitivity|3 V/V|Derived|
|Simulated U1 offset sensitivity|2.99931 V/V|Verified|
|Theoretical U2 offset sensitivity|1 V/V|Derived|
|Simulated U2 offset sensitivity|0.998974 V/V|Verified|
|Worst-case theoretical offset|400 µV|Limited margin|
|Offset-only budget utilization|99.297%|Critical|
|Offset-only remaining budget|2.832 µV|Critical|
|Combined worst-case error|Pending|Not validated|
|Final resistor network|Pending|Not selected|
|Temperature validation|Pending|Not validated|
|Noise validation|Pending|Not validated|
|Hardware validation|Pending|Not validated|

---

## 29. Key Equations — Engineering Quick Reference

### Closed-loop gain

$$  
A_{CL}=1+\frac{R_f}{R_1}  
$$

### Feedback factor

$$  
\beta=\frac{R_1}{R_1+R_f}  
$$

### Finite closed-loop gain

$$  
A_{CL}=\frac{A_{OL}}{1+A_{OL}\beta}  
$$

### Loop gain

$$  
L=A_{OL}\beta  
$$

### Maximum and minimum gain

$$  
A_{CL,max}=1+\frac{R_f(1+T)}{R_1(1-T)}  
$$

$$  
A_{CL,min}=1+\frac{R_f(1-T)}{R_1(1+T)}  
$$

### Resistor sensitivity

$$  
\frac{\partial V_o}{\partial R_f}  
=\frac{V_{in}}{R_1}  
$$

$$  
\frac{\partial V_o}{\partial R_1}  
=-\frac{V_{in}R_f}{R_1^2}  
$$

### Approximate worst-case resistor error

$$  
E_R\approx2V_{in}\frac{R_f}{R_1}T  
$$

### Matched resistor ratio error

$$  
E_R=V_{in}\frac{R_f}{R_1}|\epsilon_k|  
$$

### Cascaded offset model

$$  
V_{bo}=3V_{in}+3V_{OS1}+V_{OS2}  
$$

### Offset sensitivities

$$  
\frac{\partial V_{bo}}{\partial V_{OS1}}=3  
$$

$$  
\frac{\partial V_{bo}}{\partial V_{OS2}}=1  
$$

### Worst-case offset

$$  
E_{OS}=3|V_{OS1}|+|V_{OS2}|  
$$

### General first-order worst-case sensitivity

$$  
\boxed{  
E_{WC}\approx  
\sum_{i=1}^{n}  
\left|\frac{\partial f}{\partial x_i}\Delta x_i\right|  
}  
$$

### ADC error decomposition

$$  
e_{ADC}=e_{amp}+e_{downstream}  
$$

### Half-LSB error limit

$$  
E_{limit}=\frac{V_{ref}}{2^{N+1}}  
$$

### Remaining error budget

$$  
E_{remaining}=E_{limit}-E_{WC}  
$$

### Percentage margin

$$  
M_{}=100\left(1-\frac{E_{WC}}{E_{limit}}\right)  
$$

---

## 30. Key Engineering Takeaways

### 1. Nominal functionality does not establish worst-case accuracy

A circuit may operate correctly with nominal component values while failing when realistic tolerances and device offsets are introduced.

### 2. Resistance ratio determines non-inverting amplifier gain

Matched resistor networks are valuable because common fractional resistance changes largely cancel in the ratio.

### 3. Partial derivatives quantify circuit sensitivity

A partial derivative measures how strongly an output responds to one independent variable while the others are held constant.

The total differential combines the individual sensitivities.

### 4. Worst-case analysis assumes unfavorable error alignment

Individual error contributions can cancel in some circuits, but a guaranteed worst-case design cannot rely on favorable cancellation.

### 5. Input offset voltage is amplified by noise gain

The first amplifier's offset contribution is three times larger than the buffer's for equal input offset voltage.

### 6. Parallel simulation traces provide geometric insight

The slope of the offset sweep represents sensitivity to Vos1.

The vertical spacing between traces represents the effect of changing Vos2.

### 7. Static and dynamic errors require different mitigation

Resistor mismatch and input offset cannot be eliminated simply by allowing additional ADC acquisition time.

### 8. Error budgets prevent unnecessary overdesign

Quantifying each contribution allows the designer to prioritize improvements that provide the greatest system-level benefit.

### 9. SPICE models must be interpreted carefully

External error sources may duplicate non-ideal behavior already present in a manufacturer macromodel.

### 10. Calibration is a system-level engineering decision

Calibration can compensate for static gain and offset errors but introduces additional requirements and does not eliminate every error source.

---

## 31. Conclusion

Case 6 demonstrates the transition from nominal analog circuit design to precision analog engineering and worst-case validation.

The resistor tolerance analysis established the importance of feedback resistor ratio accuracy and motivated the use of a precision matched resistor network.

The operational amplifier offset analysis established analytical sensitivity coefficients of three and one for U1 and U2, respectively.

These coefficients were verified using LTspice DC parameter sweeps.

The theoretical worst-case combined op-amp offset error of 400 µV consumes approximately 99.3% of the allocated half-LSB error budget.

This finding identifies offset voltage as a critical design constraint and motivates further combined error analysis, component selection, and possible calibration.

The circuit has demonstrated acceptable nominal performance and acceptable resistor-only performance with sufficiently precise resistors.

However, full worst-case accuracy has not yet been established.

---

## 32. Resume Point

**Next task: Case 6E — Combined Worst-Case Error Budget**

Complete the combined hand calculation using:

$$  
R_1=10k\Omega  
$$

$$  
R_f=20k\Omega  
$$

$$  
T=0.001%=10^{-5}  
$$

$$  
|\Delta V_{OS1}|=100\ \mu V  
$$

$$  
|\Delta V_{OS2}|=100\ \mu V  
$$

$$  
V_{in}=1V  
$$

Determine:

1. Combined worst-case resistor and offset error.
    
2. Half-LSB budget utilization.
    
3. Remaining error budget.
    
4. Pass/fail result.
    
5. Required design changes.
    

Afterward, perform the combined LTspice transient corner analysis.

---

## 33. Source Files and Provenance

### LTspice simulation files

- Case6_ResistorToleranceAnalysis.asc
    
- Case6_ResistorToleranceAnalysis.raw
    
- Case6_OpAmpOffsetAnalysis.asc
    
- Case6_OpAmpOffsetAnalysis.raw
    
- OPAx197.lib
    

### Supporting documentation

- Case 6 handwritten resistor sensitivity calculations.
    
- Case 6 handwritten op-amp offset derivations.
    
- Case 6 LTspice DC and transient screenshots.
    
- Case 6 LTspice measurement logs.
    
- Case 6 engineering calculation spreadsheet.
    
- Previous case nominal acquisition and stability results.
    

### Evidence classification

|Evidence type|Status|
|---|---|
|Analytical derivations|Completed for individual error sources|
|LTspice resistor tolerance analysis|Completed|
|LTspice offset sensitivity analysis|Completed|
|Combined worst-case simulation|See `Case 6M.6 - Final Regression`|
|Manufacturer component selection|Pending|
|Physical hardware measurements|Pending|

All numerical simulation results documented in this note are based on the supplied LTspice plots, cursor measurements, and measurement logs. Proposed future simulations are explicitly identified as pending.

The screenshot paths are suggested documentation filenames and must be mapped to the original images before publishing the project.
---

# Case 6K — Rev B Precision Op-Amp Validation

- Replaced the OPAx197 model with OPAx189 and reduced the gain-setting resistors tenfold to 1 kΩ and 2 kΩ, retaining a gain of 3 V/V. The 680 Ω non-inverting input resistance approximately balances the 666.67 Ω feedback-network resistance at DC.
- **Preliminary corner validation.** Two combined LTspice corners with ±3 µV injected offset and 0.001% resistor tolerance reached a maximum observed ADC error of **270.02 µV**, passing the **402.83 µV** half-LSB limit with **32.97%** margin. The earlier ±100 µV / 0.01% stress test reached **1,017.95 µV** and failed. See [Case6K_RevB_Validation](Case6K_RevB_Validation.md) for the detailed results.

# Case 6L — Rev B Component Optimization

- **Nominal simulation.** All six combinations of interstage resistance (1 mΩ and 10 Ω) and charge-bucket capacitance (330, 470 and 680 pF) passed the half-LSB limit. The best observed ADC error was **140.13 µV** with **65.22%** margin at 15 µs pre-settling and 1 µs acquisition. The provisional configuration directly connects U1 to U2 (1 mΩ in SPICE), retains **47 Ω Riso**, and uses **680 pF Cbucket**.
- **Historical U2 stability checkpoint.** Measure loop gain and phase margin with the ADC sampling switch open and closed using the provisional 47 Ω / 680 pF network.
- **Historical Case 6M planning checkpoint.** Confirm the proposed **±4 µV input offset limit per amplifier** against the selected OPAx189 variant, temperature range and datasheet test conditions. Apply the confirmed limits to U1 and U2 in independent combined corner sweeps for the optimized circuit, accounting for any offset or drift already in the SPICE model.

Source Flux AI PCB Design Advice (2) (private source reference)


## Case 6L — Nominal small-signal stability follow-up

The November 29 LTspice run supersedes the earlier pending U2 stability item for the **nominal fixed-switch conditions**. The OPAx189 unity driver was biased at 3 V with ±12 V supplies, 47 Ω isolation, 680 pF bucket capacitance and 20 pF sample capacitance.

| ADC switch | Unity crossover | Phase margin | −180° crossing | Gain margin |
|---|---:|---:|---:|---:|
| Open | 2.700 MHz | 61.00° | 19.439 MHz | 18.11 dB |
| Closed | 2.662 MHz | 61.04° | 19.483 MHz | 18.15 dB |

Hand check for the closed-switch run using the logged phase and magnitude:

$$
PM=180^\circ-118.9597^\circ=61.0403^\circ,
\qquad GM=-20\log_{10}(0.1237371)=18.15\,\mathrm{dB}.
$$

- Both switch states meet the Case 5 reference targets of 60° and 10 dB at this operating point. The smaller phase margin exceeds the target by about 1°.
- A larger bucket reduced the observed sampling disturbance in the nominal transient sweep. The measured small-signal margins apply to the two fixed loads. The switched waveform and worst-case timing still depend on the driver recovery and component corners.
- The later Case 6M simulation is archived in [Case 6M - Validation Progression](Case%206M%20-%20Validation%20Progression.md). The ±4 µV injections are test assumptions whose applicability to the selected device still needs confirmation. For budgeting, $3(4)+1(4)=16\,\mu\mathrm V$ is the first-order same-sign contribution **if** ±4 µV is confirmed per amplifier under the required conditions.

Stability schematic (source reference: `../LTspice/Case6L_RevB_U2_Stability.asc`) · LTspice measurement log (source reference: `../LTspice/Case6L_RevB_U2_Stability.log`)

### Case 6L — LTspice transient and charge-transfer visual

`Case6L_RevB_Transient.png` (source asset unavailable in this package)

Original LTspice capture from the design chat. The upper pane shows U2 and bucket voltage. The lower pane shows the gain stage and ADC node. Use the sweep log (source reference: `../LTspice/Case6L_RevB_ComponentOptimization.log`) for the numerical six-step comparisons.

```mermaid
flowchart LR
    A["Before acquisition: bucket near 3 V; Csh holds prior sample"]
    B["Switch closes: bucket transfers charge to Csh"]
    C["U2 restores charge through 47 Ω"]
    D["ADC holds the settled sample"]
    A --> B --> C --> D
```

- For a 3 V bucket and a discharged sample capacitor, conserved charge gives $V_f=(680\cdot3+20\cdot0)/(680+20)=2.91429\,\mathrm V$, or an ideal droop of 85.71 mV before driver recovery. The closed switch has finite resistance, so charge redistribution takes time.
- At the best nominal sample, the sweep log shows that the bucket voltage sits slightly above the U2 output, so $V_{bucket}-V_{bo}$ partly cancels the negative buffer error. Check this cancellation across corners before relying on it.


