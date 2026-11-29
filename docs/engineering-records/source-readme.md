> Archived engineering record. See the [repository README](../../README.md) for current scope and the verified result.

# 12-Bit SAR ADC Analog Front-End

Precision sensor signal conditioning and ADC driver design using LTspice. Rev A records the OPAx197 design. Rev B uses OPAx189 and has completed the Case 6M combined simulation sweep. Case 6N and hardware validation remain open.

Rev A AFE schematic (source reference: `Case 4/AFE-schematic.svg`)

## Design highlights

| Parameter | Rev A acquisition baseline |
|---|---:|
| Sensor range | 0–1 V |
| Gain | 3 V/V |
| ADC target | 0–3 V |
| ADC reference / resolution | 3.3 V / 12 bit |
| Acquisition | 1 µs (provisional) |
| Nominal ADC deviation | 90.361 µV |
| Half-LSB margin | 77.6% |

Acquisition results (source reference: `Case 4/acquisition-comparison.png`)

## Engineering case studies

- [Case 0 — DC analysis](Case%200%20-%20DC%20Analysis.md)
- [Case 1 — Transient analysis](Case%201%20-%20Transient%20Analysis.md)
- [Case 2 — Frequency response and stability](OPA2197%20-%20Case%202%20Complete%20-%20Frequency%20Response%20and%20Stability.md)
- [Case 3 — ADC interface](Case%203%20-%20Sensor%20Amplifier%20to%20ADC%20Interface.md)
- [Case 4 — Acquisition and error analysis](Case%204%20-%20SAR%20ADC%20Acquisition%20and%20Error%20Analysis.md)
- [Case 5 — Buffer stability](Case%205%20-%20Master%20Quick%20Reference.md)
- [Case 6 — Rev B master](Case%206%20-%20Rev%20B%20Master.md)

Cases 0–2 use the original gain-5 design; the ADC interface uses gain 3. See [roadmap](00%20-%20Project%20Overview%20and%20Roadmap.md).

## Reproduce

For Rev B sources, see the Case 6 master. For the Rev A baseline, open SensorAmplifierToADC.asc (source reference: `LTspice/SensorAmplifierToADC.asc`) in LTspice with the model in the same folder. All supplied simulation iterations and generated results are retained locally. Simulation has not been rerun during this documentation update. Review third-party model and datasheet redistribution terms before publishing; do not apply a project license to vendor files.
