> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

# Case 6M · Validation progression

[Case 6 - Rev B Master](Case%206%20-%20Rev%20B%20Master.md) · `Case 6M.6 - Final Regression`

| Run | Sweep | Passes | Peak absolute error (µV) | Min. margin | Original log |
|---|---|---:|---:|---:|---|
| 6M.1 | Resistors ±0.001%, pre 6 / 8.5 / 15 µs | 12/12 | 391.921 | 2.71% | [LTspice log](../../validation/logs/Case6M_RevB_WorstCaseValidation.log) |
| 6M.2 | U1/U2 offsets ±4 µV, same pre-settling | 24/24 | 367.841 | 8.69% | [LTspice log](../../validation/logs/Case6M_2_RevB_OffsetCorners.log) |
| 6M.3 | Combined 16 corners, same pre-settling | 47/48 | 407.857 | -1.25% | [LTspice log](../../validation/logs/Case6M_3_RevB_CombinedCorners.log) |
| 6M.4 | Combined, pre 8.5 / 15 µs, 25 / 55 / 85 °C | 96/96 | 196.230 | 51.29% | [LTspice log](../../validation/logs/Case6M_4_RevB_TemperatureCorners.log) |
| 6M.5 C | Combined, pre 8.5 / 15 µs, 612 / 680 / 748 pF | 96/96 | 237.722 | 40.99% | [LTspice log](../../validation/logs/Case6M_5_RevB_ComponentRobustness.log) |
| 6M.5 T | Combined, pre 8 / 8.5 / 9 µs, 612 / 680 / 748 pF | 144/144 | 141.138 | 64.96% | [LTspice log](../../validation/logs/Case6M_5_RevB_TimingRobustness.log) |

Case 6M.1 through 6M.3 ran at 27 °C. The two 6M.5 runs used 25 °C. These runs held acquisition at 1 µs. In 6M.2, the log steps Tf, but the schematic sets Tol to zero. The 24 logged rows represent 12 effective combinations repeated over the inactive resistor sign. The workbook preserves all rows and the raw stepped Tf.

The 6M.3 failure was step 43 at 6 µs pre-settling, corner 14. Its +407.856890209 µV exceeded the limit by 5.024858959 µV. The 6M.4 and 6M.5 peak values compare different sweep domains, including a 15 µs timing point outside the final grid.

## Original 6M.1 LTspice captures

![Resistor-sweep schematic and signed measurements](../../figures/rev-b-resistor-margin.png)

[Original cursor and error-log capture](../../figures/rev-b-resistor-samples.png)
