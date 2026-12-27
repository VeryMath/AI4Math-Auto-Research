import argparse
import csv
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path


def number(value):
    x = Decimal(value)
    if not x.is_finite():
        raise ValueError("Nonfinite measurement")
    return x


def audit(path, tolerance):
    if not tolerance.is_finite() or tolerance < 0:
        raise ValueError("Invalid objective tolerance")
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    keys = [int(r["trial"]) for r in rows]
    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate trial")
    base, = [r for r in rows if number(r["rho"]) == number(r["alpha"]) == 1]
    if base["status"] != "success":
        raise ValueError("Baseline unavailable")
    f0 = number(base["final_objective"])
    decisions = []
    for i, row in zip(keys, rows):
        if row["status"] != "success":
            decisions.append(dict(trial=i, accepted=False, status=row["status"]))
            continue
        diff = abs(number(row["final_objective"]) - f0)
        r, ep, s, ed = (number(row[k]) for k in ("r_norm", "eps_pri", "s_norm", "eps_dual"))
        steps = int(row["iterations"])
        elapsed = number(row["elapsed_seconds"])
        if min(r, s, steps, elapsed) < 0 or min(ep, ed) <= 0:
            raise ValueError(f"Invalid iteration or residual data in trial {i}")
        decisions.append(dict(trial=i, iterations=steps, primal=r < ep, dual=s < ed,
                              rho=row["rho"], alpha=row["alpha"], status=row["status"],
                              final_objective=row["final_objective"], elapsed_seconds=str(elapsed),
                              gap=str(diff), accepted=r < ep and s < ed and diff <= tolerance))
    good = [d for d in decisions if d["accepted"]]
    # 与 run_tuning.m 的有效候选排序一致，所有字段都相同时保持输入顺序。
    good.sort(key=lambda d: (d["iterations"], number(d["final_objective"]),
                             number(d["elapsed_seconds"]), number(d["rho"])))
    best = good[0] if good else None
    return dict(total=len(rows), accepted=len(good), baseline=int(base["trial"]),
                baseline_seconds=base["elapsed_seconds"], best=best,
                tied_on_iterations=[d["trial"] for d in good if d["iterations"] == best["iterations"]],
                rows=decisions)


def ledger(path, tolerance):
    before = sha256(path.read_bytes()).hexdigest()
    report = audit(path, tolerance)
    if sha256(path.read_bytes()).hexdigest() != before:
        raise ValueError("Input changed during the audit")
    program = sha256(Path(__file__).read_bytes()).hexdigest()
    assumptions = (f"Successful runs in this table, both residuals strictly below thresholds, "
                   f"objective difference from trial {report['baseline']} at most {tolerance}.")
    result = f"{report['accepted']} of {report['total']} rows pass."
    if report["best"]:
        best = report["best"]
        result += f" Trial {best['trial']} ranks first with {best['iterations']} iterations."
    revision = sha256(json.dumps([before, program, assumptions]).encode()).hexdigest()
    source = dict(path=path.name, sha256=before, kind="computation", verification="tested",
                  locator="All rows, indexed by trial", scope="CSV arithmetic only")
    return {"schema": "verymath-evidence-v1", "revision": revision, "program_sha256": program,
            "claims": [
                dict(id="lasso-candidates", statement=result, assumptions=assumptions,
                     judgment="supported", evidence=[source],
                     limits="Ranking in the supplied table. No solver rerun or global optimality check."),
                dict(id="lasso-speed", statement="Tuning gives a typical runtime improvement.",
                     assumptions=assumptions, judgment="open", evidence=[source],
                     limits="One elapsed time per configuration cannot identify a typical speedup."),
            ]}


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("csv", type=Path)
    cli.add_argument("--tolerance", type=number, required=True)
    cli.add_argument("--ledger", action="store_true")
    args = cli.parse_args()
    run = ledger if args.ledger else audit
    print(json.dumps(run(args.csv, args.tolerance), indent=2))
