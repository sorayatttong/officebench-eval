# OfficeBench 评测结果

**395 份已收卷全部有分。正式 80/20 综合分覆盖 64 道：50 道确定分、14 道区间分。**

[打开逐题总分表](02_scores/OfficeBench_全量总分_v5.xlsx)

| 题库 | 已出分 | 正式 80/20 |
|---|---:|---:|
| WorkBuddy Office | 40 / 40 | 33 |
| DocOps | 209 / 209 | 27 |
| Workspace-Bench-Lite | 96 / 96 | 4 |
| OfficeEditBench | 50 / 50 | 0 |
| **合计** | **395 / 395** | **64** |

两道补评题均使用原卷：[WS-035](cases/WS-035/script/supplemental_verdict.json) **85.7 分（6/7 项）**；[WS-146](cases/WS-146/script/supplemental_verdict.json) **100 分（3/3 项）**。

<details>
<summary>计分口径与原始记录</summary>

- 395 道来自 400 题清洗版。正式综合分以 [80/20 冻结表](02_scores/OfficeBench_正式80-20综合分_v4.xlsx) 为准。
- 总分表另含仅脚本 191 道、仅裁判 41 道、待复核的重算或参考分 99 道。不同口径的均分不用于比较题库。
- 被测模型：DeepSeek V4.1 Flash；裁判：Kimi K3.1 Pro、GLM 5.4。
- 核对入口：[逐题 CSV](02_scores/all_totals_v5.csv)、[冻结记录](02_scores/frozen_all_totals_v5.json)、[逐题证据](cases/)。

</details>
