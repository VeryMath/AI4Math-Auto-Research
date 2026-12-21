# QSkill — 完整问题分析管线

## 功能

组合大skill。输入一个或多个数学公开问题，自动执行：
1. **skill1** (literature-search)：文献调研
2. **skill2** (literature-analysis)：方法分析
3. **skill3** (literature-proof-framework)：证明框架构建

输出 Markdown 和逐题 JSON，并在编译成功后提供 PDF。

## 使用方式

```
qskill: Vizing猜想
qskill: 哥德巴赫猜想
qskill: 两个问题：1. 黎曼猜想 2. 孪生素数猜想
```

## 输出产物

自动保存到 `outputs/qs_reports/`

| 文件 | 说明 |
|------|------|
| `<slug>_完整分析报告_<date>.md` | Markdown 源文件 |
| `<slug>_完整分析报告_<date>.json` | 逐题汇总数据，多题文件使用 `MultiProblem` 作为文件名前缀 |
| `<slug>_完整分析报告_<date>.pdf` | PDF 文档 |

## 中间产物

执行过程中会自动生成三个子skill的中间产物：

| 路径 | 说明 |
|------|------|
| `outputs/literature_reports/*.json` | skill1 文献调研 |
| `outputs/literature_analysis_reports/*.json` | skill2 方法分析 |
| `outputs/literature_proof_reports/*.json` | skill3 证明框架 |

## 嵌入更大的Skill

读取本次生成的 JSON，按 `problems[i].slug` 选择题目，再读取对应字段。

- `problems[i].literature_review` 包含文献调研。
- `problems[i].method_analysis` 包含方法分析。
- `problems[i].proof_frameworks` 包含证明框架。
