# research-evaluation

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

## Evidence for writing

With the CSV below, run `python3 scripts/audit.py "$CSV" --tolerance 0.1 --ledger`.
This outputs two claims in the `verymath-evidence-v1` format consumed by
`paper-writing/scripts/evidence.py`. The first is limited to table arithmetic. The
second retains the runtime question as open. Changing tolerance changes the revision.
Keep the source table with the record. The evidence refers to its filename and digest.

> Audit the claim that the 11-iteration Boyd Lasso trial is best, and that tuning reduced runtime.

Use the [original CSV](https://github.com/VeryMath/AI4Math-Computational-Mathematics/blob/3dd9b6b9c4eaf19cd92e0c025a4427b0fbe99256/skills/scientific-computing-reproduction/example/boyd_admm_lasso_20260513/tuning/tuning_results.csv). Set CSV to its local path. Both residuals must be strictly below threshold and the objective within 0.1 of (1,1). Expect 9 of 20, trial 10 in 13 iterations. Trial 16 misses by an objective difference of 0.208588. One timing cannot establish a typical speedup. Python standard library only.

Run from this package in a full checkout.

At tolerance 0.16, trials 10 and 12 tie on iterations. Following the original MATLAB ordering, break ties by final objective, elapsed time and rho. Trial 10 wins. Keep the original threshold in the primary analysis.

```bash
python3 scripts/audit.py "$CSV" --tolerance 0.1
```
