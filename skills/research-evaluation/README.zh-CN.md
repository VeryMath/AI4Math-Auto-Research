# research-evaluation

[English](README.md) · [执行说明](SKILL.md)

## 向写作交接证据

使用下方的原始 CSV，运行 `python3 scripts/audit.py "$CSV" --tolerance 0.1 --ledger`。输出采用 `verymath-evidence-v1` 格式，可交给 `paper-writing/scripts/evidence.py`。第一条结论限定在原表，第二条关于运行时间的判断仍然待证。容差改变时会生成新的修订号。请保留原始表格，使用文件名和摘要核对来源。

> 独立检查 Boyd Lasso 中迭代 11 次的参数是否最优，以及调参能否缩短运行时间。

将 CSV 设为[原始记录](https://github.com/VeryMath/AI4Math-Computational-Mathematics/blob/3dd9b6b9c4eaf19cd92e0c025a4427b0fbe99256/skills/scientific-computing-reproduction/example/boyd_admm_lasso_20260513/tuning/tuning_results.csv)的本地路径。两项残差须严格低于阈值，与 (1,1) 基准的目标值之差不超过 0.1。20 组中有 9 组合格，第 10 组迭代 13 次。第 16 组的目标值差为 0.208588，不能入选。单次计时不足以证明一般加速。仅需 Python 标准库。

在完整仓库的当前技能目录运行以下命令。

敏感性检查可将容差改为 0.16。第 10 和 12 组迭代次数相同。按照原程序的顺序，依次比较最终目标值、运行时间和 rho，选中第 10 组。主分析仍使用原容差。

```bash
python3 scripts/audit.py "$CSV" --tolerance 0.1
```
