# Simulation validation

Run the audit from the repository root with Python 3.9 or later. It uses the standard library and reads the archived LTspice evidence.

```sh
python3 validation/verify.py
python3 validation/verify.py --csv validation/final-sweep.csv
```

The audit reconciles the [local log](logs/Case6M_6_RevB_FinalValidation.log) and the [pasted log](logs/Case6M_6_pasted_log.txt), checks the archived schematic directives, and verifies step order, timestamps, signed and absolute errors, margins and the worst result. The [decoded CSV](final-sweep.csv) contains one row per simulated combination.

## Configuration mapping

`Corner` varies fastest, then `Config`, then temperature. For zero-based corner $c$, config $k$, and temperature index $j$ in [25, 55, 85] °C, the one-based step is $1+c+16k+432j$. The four corner bits, from least to most significant, set the signs of $R_1$, $R_f$, $V_{OS1}$ and $V_{OS2}$. The resistor magnitude is 10 ppm (0.001%) and each offset magnitude is 4 µV.

| Quantity | Decode | Values |
|---|---|---|
| Pre-settling | `8 + 0.5*(k % 3)` | 8, 8.5, 9 µs |
| Acquisition | `0.9 + 0.1*((k // 3) % 3)` | 0.9, 1.0, 1.1 µs |
| Reservoir | `612 + 68*(k // 9)` | 612, 680, 748 pF |

There are 16 corners × 27 configurations × 3 temperatures. The signed range is −157.302078822 to +175.887792040 µV, with a median absolute error of 48.999 µV. The [worst-step calculation](../docs/design.md#worst-case-from-the-final-log) traces the result back to component and timing settings.

## How the sweep evolved

| Run | Scope | Passed | Peak absolute error |
|---|---|---:|---:|
| [6M.1](logs/Case6M_RevB_WorstCaseValidation.log) | Resistor tolerance and pre-settling | 12 / 12 | 391.921 µV |
| [6M.2](logs/Case6M_2_RevB_OffsetCorners.log) | Offset injection and pre-settling | 24 / 24 | 367.841 µV |
| [6M.3](logs/Case6M_3_RevB_CombinedCorners.log) | Combined corners and pre-settling | 47 / 48 | 407.857 µV |
| [6M.4](logs/Case6M_4_RevB_TemperatureCorners.log) | Combined corners with temperature | 96 / 96 | 196.230 µV |
| [6M.5 C](logs/Case6M_5_RevB_ComponentRobustness.log) | Combined corners with capacitance | 96 / 96 | 237.722 µV |
| [6M.5 T](logs/Case6M_5_RevB_TimingRobustness.log) | Combined corners with timing and capacitance | 144 / 144 | 141.138 µV |
| [6M.6](logs/Case6M_6_RevB_FinalValidation.log) | Combined final grid | 1,296 / 1,296 | 175.888 µV |

6M.2 repeated 12 effective combinations because the logged resistor sign was stepped with zero tolerance. Run maxima cover different sweep domains. In 6M.3, step 43 (corner 14, 6 µs pre-settling) exceeded the limit by 5.024858959 µV.

## Scope and provenance

- The source is `SAR-ADC-AFE Documentation Update.zip` (SHA-256 `093a1d2a6c757bc3798939fe2fea5eefe7ddf6372fd8ef1ac0b815efc46ed946`). The supplementary project folder provided the Case 5 Rev A evidence and six intermediate Rev B schematics. Its final schematic and log matched the archive byte for byte.
- The audit checks existing simulation data. The separate Case 6N zero-injection nominal run is pending. Its proposed point is 8.5 µs pre-settling, 1 µs acquisition, 680 pF and 25 °C. The matching timing grid cell still contains 16 static corners.
- The test uses one 0-to-1 V input transition and a 20 pF capacitor initialized to 0 V. The results cover the stated discrete grid. Hardware measurements, integrated noise, actual ADC kickback, conversion accuracy and production tolerance remain open.
- The final .raw exists in the project folder at about 4.5 GB and is omitted. The [worst-case sampling waveform](../figures/README.md#rev-b-worst-case-sampling-waveform) was extracted from the original trace for step 1167. The historical handwritten-calculation images referenced by the notes were unavailable. The package includes the written derivations and the original screenshots that were available for this release.
- Public log copies retain the step metadata and measurement tables. Machine paths and run start timestamps were scrubbed. Schematic author banners and screenshot title-bar identifiers were removed. The source ZIP and project folder remain available as the original records.

Release checks also reconciled all 1,296 workbook measurement rows and all 81 timing heatmap table cells against the decoded log. The workbook contents were preserved outside the core metadata part.
