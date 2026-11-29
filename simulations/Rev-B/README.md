# Rev B · OPAx189

Open the [final regression schematic](Case6M_6_RevB_FinalValidation.asc) in LTspice. The archive records LTspice 26.0.2 for macOS. Get the OPAx189 PSpice model (SBOMAE9E) from [Texas Instruments](https://www.ti.com/product/OPA189). Extract the library beside the schematic at `sbomae9e/OPAx189.lib`, matching the include's capitalization. See the [model notice](../THIRD-PARTY.md).

![Original LTspice setup capture showing U1 gain, U2 buffering, output isolation and the final sweep grid](../../figures/rev-b-final-grid-setup.png)

The screenshot records the final parameter grid and the annotated circuit. Its 17 µs transient and fixed acquisition measurement expression are from a setup state. The archived schematic specifies `.tran 0 12u 0 1n` and `AT={Tpre+Tacq-0.1n}`. The logged sample times agree with that expression at every step.

The adjacent 6M schematics document the intermediate sweeps. The [validation record](../../validation/README.md) links to the logs and summarizes the progression. A final simulation can create a multi-gigabyte waveform file. Python can audit the archived tables directly.
