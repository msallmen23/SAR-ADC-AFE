> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

# Case 4 — SAR ADC Acquisition & Error Analysis

> Rev A OPAx197 nominal acquisition benchmark. See [Case 6 Rev B master](Case%206%20-%20Rev%20B%20Master.md) for the validation handoff.

**Status:** Nominal simulation complete; worst-case validation pending. Updated 2026-11-24.

Current circuit schematic (source reference: `AFE-schematic.svg`)

Reconstructed from the current LTspice schematic (source reference: `../LTspice/SensorAmplifierToADC.asc`). Both amplifiers use OPAx197 models with ±12 V rails.

## Results

Acquisition comparison (source reference: `acquisition-comparison.png`)

| Metric | 500 ns | 1 µs |
|---|---:|---:|
| Buffer tracking error (µV) | 306.606 | 24.557 |
| ADC deviation from 3 V (µV) | 367.403 | 90.361 |
| Remaining half-LSB margin (µV) | 35.429 | 312.471 |
| Remaining margin (%) | 8.8 | 77.6 |
| Nominal criterion | PASS | PASS |

The deviation fell by 75.4%. The 1 µs acquisition window is provisionally selected.

## Error budget

$$E_{max}=3.3/2^{13}=402.832\ \mu V$$

$$E_{total}=(V_o-3)+(V_{bi}-V_o)+(V_{bo}-V_{bi})+(V_{ADC}-V_{bo})$$

| Stage | 500 ns error (µV) |
|---|---:|
| Amplifier | +69.856644 |
| Interstage | −15.020370 |
| Buffer | +306.606290 |
| Sampling network | +5.960465 |
| Total | +367.403029 |

Pre-switch buffer error: +22.172928 µV. Change at 500 ns: +284.433362 µV. Total deviation includes static and dynamic errors; establish a fully settled reference before claiming pure settling error.

$$\tau=(100+10)(20\,pF)=2.2\,ns$$

$$t_{settle}\ge\tau\ln(3/E_{max})\approx19.6\,ns$$

The ideal RC prediction excludes driver recovery. The observed improvement motivates Case 5.

## Reproduction

Current source: `PULSE(0 1 0 1n 1n 5u 10u)`; switch: `PULSE(0 3.3 3u 1n 1n 1u 6u)`; `.tran 0 4.5u 0 1n`. For the earlier test change the switch width to `500n`. Sample immediately before switch opening. These are nominal simulation results, not bench measurements.

## Evidence

500 ns buffer error (source reference: `image(20261121-221304).png`)

1 µs buffer error (source reference: `image(20261121-225555).png`)

1 µs ADC deviation (source reference: `image(20261121-225734).png`)

Interstage error (source reference: `image(20261121-214531).png`)

Original detailed design review (source reference: `Original design review.md`) · Engineering calculator (source reference: `../Engineering Calculators/SensorAmplifierADC_Calculator.xlsx`)


## Remember — acquisition time and timing budget

- At the same nominal setup, doubling acquisition freed $367.403-90.361=277.042\,\mu\mathrm V$ of error budget. Treat this as a measured difference between two simulation conditions.
- At a fixed sample period, the extra $0.5\,\mu\mathrm s$ is unavailable for conversion, hold or timing guard. For a converter that performs acquisition and conversion sequentially, use $T_s\ge t_{acq}+t_{conv}+t_{guard}$ when evaluating throughput.
