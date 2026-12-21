# experiment-design

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Compare Boyd, the adaptive penalty and the adaptive rule without damping when both residuals decrease. Keep the dynamic tau schedule and evaluator limits unchanged. Freeze the primary endpoint before opening the held-out cases.

Use 3 arms with identical instance seeds, objective tolerance and iteration budget. For n independent instances and r repeats budget 3nr runs. Predefine how to score a failed residual check. The [six published rows](https://github.com/VeryMath/AI4Math-Evolving/blob/f0438bf65d125aa6e8dafdf5481491e36a898002/skills/openevolve-experiment-workflow/examples/admm-adaptive-rho-session/README.md#L196-L208) are exploratory. Mean iterations fall from 33 to 28.67 with two regressions and one tie. Python standard library only.

Run from this package in a full checkout.

```bash
python3 scripts/paired.py examples/boyd.csv
```
