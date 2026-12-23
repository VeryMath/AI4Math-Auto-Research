# experiment-design

[English](README.md) · [执行说明](SKILL.md)

> 比较 Boyd 基线、自适应罚参数和去掉双残差同时下降时阻尼的版本。保持动态 tau 和评估器限制不变，查看留出题之前确定主指标。

三组保持实例种子、目标值容差和迭代上限一致。n 个独立实例、每组重复 r 次，共需 3nr 次运行。预先定义残差不合格时的计分规则。[公开数据](https://github.com/VeryMath/AI4Math-Evolving/blob/f0438bf65d125aa6e8dafdf5481491e36a898002/skills/openevolve-experiment-workflow/examples/admm-adaptive-rho-session/README.md#L196-L208)中平均迭代次数从 33 降至 28.67，两组退步，一组持平。这批数据参与过调参，仅供探索。仅需 Python 标准库。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/paired.py examples/boyd.csv
```
