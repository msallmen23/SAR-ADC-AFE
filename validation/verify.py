"""Audit the archived LTspice tables and optionally export the decoded final sweep."""

import argparse
import csv
from decimal import Decimal as D
from pathlib import Path
import re
from statistics import median

ROOT = Path(__file__).resolve().parent
PREFIX = "Case6M_6_RevB_FinalValidation"
LIMIT = D("3.3e6") / 8192
TABLES = ("vsample", "eadc_uv", "margin_pct", "eadc_signed_uv")


def check(condition, message):
    if not condition:
        raise ValueError(message)


def parse(path):
    steps = []
    tables = {name: {} for name in TABLES}
    active = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith(".step "):
            steps.append(dict(re.findall(r"(\w+)=(-?[\d.]+)", line)))
        if line.startswith("Measurement: "):
            active = line.split(": ", 1)[1]
        elif active in tables and re.match(r"^\s*\d+\s", line):
            step, *values = line.split()
            step = int(step)
            check(step not in tables[active], f"{path.name} duplicate {active} step {step}")
            tables[active][step] = tuple(map(D, values))
    expected = set(range(1, len(steps) + 1))
    check(bool(expected), f"{path.name} has no step records")
    for name, rows in tables.items():
        check(rows.keys() == expected, f"{path.name} has incomplete {name} rows")
    return steps, tables


def verify(steps, tables, schematic):
    directives = (
        ".step param Corner 0 15 1",
        ".step param Config 0 26 1",
        ".step temp list 25 55 85",
        ".param Tpre={8u+0.5u*mod(Config,3)}",
        ".param Tacq={0.9u+0.1u*mod(floor(Config/3),3)}",
        ".param Cb={612p+68p*floor(Config/9)}",
        ".meas TRAN Vsample FIND V(v_adc) AT={Tpre+Tacq-0.1n}",
        ".param Tol=0.00001",
        ".param VosMax=4u",
        ".param T1={2*mod(floor(Corner/1),2)-1}",
        ".param Tf={2*mod(floor(Corner/2),2)-1}",
        ".param Vos1={VosMax*(2*mod(floor(Corner/4),2)-1)}",
        ".param Vos2={VosMax*(2*mod(floor(Corner/8),2)-1)}",
    )
    check(all(line in schematic for line in directives), "Archived schematic directives changed")
    check(len(steps) == 1296, "Expected 1296 final steps")
    rows = []
    for step, meta in enumerate(steps, 1):
        corner, config, temp = (int(meta[key]) for key in ("corner", "config", "temp"))
        check((corner, config, temp) == ((step - 1) % 16, (step - 1) // 16 % 27,
                                        (25, 55, 85)[(step - 1) // 432]),
              f"Unexpected grid position at step {step}")
        tpre = 8 + D("0.5") * (config % 3)
        tacq = D("0.9") + D("0.1") * (config // 3 % 3)
        cb = 612 + 68 * (config // 9)
        sample, time = tables["vsample"][step]
        error, = tables["eadc_uv"][step]
        margin, = tables["margin_pct"][step]
        signed, = tables["eadc_signed_uv"][step]
        check(time * 10**6 == tpre + tacq - D("0.0001"), f"Sample time mismatch at {step}")
        check(abs(signed) == error, f"Error magnitude mismatch at {step}")
        check(abs((sample - 3) * 10**6 - signed) <= D("0.0000051"),
              f"Sample voltage and signed error disagree at {step}")
        check(abs(100 * (1 - error / LIMIT) - margin) < D("0.00000001"),
              f"Margin mismatch at {step}")
        signs = [2 * (corner >> bit & 1) - 1 for bit in range(4)]
        rows.append(dict(step=step, corner=corner, config=config, temperature_c=temp,
                         pre_us=tpre, acquisition_us=tacq, reservoir_pf=cb,
                         r1_delta_ppm=10*signs[0], rf_delta_ppm=10*signs[1],
                         vos1_uv=4*signs[2], vos2_uv=4*signs[3], sample_time_s=time,
                         sample_v=sample, signed_error_uv=signed, absolute_error_uv=error,
                         margin_percent=margin, passed=error <= LIMIT))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="Write the decoded final sweep to this path")
    args = parser.parse_args()
    steps, tables = parse(ROOT / "logs" / f"{PREFIX}.log")
    check((steps, tables) == parse(ROOT / "logs/Case6M_6_pasted_log.txt"),
          "Pasted and original log data differ")
    schematic = (ROOT.parent / "simulations/Rev-B" / f"{PREFIX}.asc").read_text()
    rows = verify(steps, tables, schematic)
    worst = max(rows, key=lambda row: row["absolute_error_uv"])
    error = worst["absolute_error_uv"]
    check(worst["step"] == 1167 and error == D("175.88779204"), "Unexpected worst case")
    print(f'{sum(row["passed"] for row in rows)}/{len(rows)} passed | limit {LIMIT} µV')
    print(f'Peak {error} µV at step {worst["step"]} | {LIMIT - error} µV headroom '
          f'| {worst["margin_percent"]:.2f}% margin')
    print(f'Median absolute error {median(tables["eadc_uv"][s][0] for s in tables["eadc_uv"]):.3f} µV')
    for temp in (25, 55, 85):
        group = [r for r in rows if r["temperature_c"] == temp]
        peak = max(group, key=lambda row: row["absolute_error_uv"])
        print(f'{temp} °C | {sum(r["passed"] for r in group)}/{len(group)} passed '
              f'| step {peak["step"]} | {peak["absolute_error_uv"]} µV')
    print("Progression (cases, passed, peak µV)")
    for path in sorted((ROOT / "logs").glob("*.log")):
        if path.stem == PREFIX:
            continue
        stage_steps, stage_tables = parse(path)
        errors = [v[0] for v in stage_tables["eadc_uv"].values()]
        print(path.stem, len(stage_steps), sum(e <= LIMIT for e in errors), max(errors))
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as stream:
            out = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
            out.writeheader()
            out.writerows(rows)


if __name__ == "__main__":
    main()
