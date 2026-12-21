import argparse
import csv
import json
from math import comb, isfinite
from pathlib import Path
from statistics import mean


def compare(path):
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    units = [r["unit"].strip() for r in rows]
    if not units or not all(units) or len(set(units)) != len(units):
        raise ValueError("Provide one row per independent unit")
    base = [float(r["baseline"]) for r in rows]
    new = [float(r["candidate"]) for r in rows]
    changes = {u: y-x for u, x, y in zip(units, base, new)}
    if not all(map(isfinite, base + new + list(changes.values()))):
        raise ValueError("Nonfinite observations")
    wins = sum(d < 0 for d in changes.values())
    losses = sum(d > 0 for d in changes.values())
    n = wins + losses
    tail = sum(comb(n, k) for k in range(min(wins, losses)+1))
    return dict(lower_is_better=True, baseline=mean(base), candidate=mean(new),
                differences=changes, mean_delta=mean(changes.values()),
                wins=wins, losses=losses, ties=len(rows)-n,
                two_sided_sign_p=min(1, 2*tail/2**n) if n else None)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("table", type=Path)
    print(json.dumps(compare(cli.parse_args().table), indent=2))
