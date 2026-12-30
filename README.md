# OfficeBench 评测集：560 道去重任务，其中 400 道有历史答卷

仓库保留原 400 题评测批次，并收录了 [WorkBuddy Office / Web / Code 完整版](workbuddy/README.md)。三个子集共 200 题，其中 40 道 Office 题已在原批次内；新增 Office 10、Web 70、Code 80，共 160 题。新增部分提供官方题面、输入环境和评分材料，不含本项目的历史答卷。

以下目录与统计对应**原 400 题批次**：

1. **400 道办公任务的原题与输入材料**；
2. **被测办公智能体（Diligentia）在这 400 题上的真实答卷成品**。

评分细则、脚本判定、AI 裁判票、总分与各类过程报告都不在 `main` 上；需要追溯旧评分时看 `backup/scoring-history` 分支。

> 注意：`answers/` 里是被测智能体的历史作答，**不是标准答案**，只能作为对照基线，不能当判分依据。

## 目录结构

```
questions/
  题目清单.csv                    # 400 题逐题索引（场景/来源/材料口径/文件数）
  办公智能体评测集_400题清洗版.xlsx  # 题库总表
  <题号>/
    prompt.txt                    # 实际发给智能体的完整题面
    input/                        # 该题挂载的全部输入材料（表格、文档、数据等，按内容去重）
answers/
  <题号>/
    delivery_manifest.json        # 平台交付清单
    ...                           # 智能体实际交付的成品文件（docx/xlsx/pptx/md/csv/json 等）
```

每题的 `questions/<题号>/input/` 与 `answers/<题号>/` 通过题号一一对应。

## 规模与构成

- **400 题，400 份真实答卷**，每题都有题面、输入材料和交付物，无空卷、无缺收。
- 按场景：文档处理 237、数据分析 77、智能写作 84、研发专项 2（单列，不进主排名）。
- 按来源库：DocOps 210、Workspace-Bench-Lite 100、OfficeEditBench 50、WorkBuddy Office 40。

| 场景 | DocOps | Workspace-Bench-Lite | OfficeEditBench | WorkBuddy Office | 合计 |
|---|---:|---:|---:|---:|---:|
| 文档处理 | 151 | 22 | 50 | 14 | 237 |
| 数据分析 | 22 | 37 | 0 | 18 | 77 |
| 智能写作 | 37 | 39 | 0 | 8 | 84 |
| 研发专项（单列） | 0 | 2 | 0 | 0 | 2 |
| **合计** | **210** | **100** | **50** | **40** | **400** |

## 怎么用这套材料重新评测

1. 打开 `questions/题目清单.csv`，按场景或来源选题；
2. 以 `questions/<题号>/prompt.txt` 为指令、`questions/<题号>/input/` 为输入材料，让被测对象作答；
3. 把新交付物与 `answers/<题号>/` 中的历史答卷对照，但判定标准需要另行建立；
4. 评分、裁判与计分口径属于新的评测流程，不在本仓库范围内。

## 数据来源

题目来自四个公开/开源办公评测基准：DocOps、Workspace-Bench-Lite、OfficeEditBench、WorkBuddy Bench Office。原题材料的版权与许可归对应数据集所有，本仓库仅用于评测与研究。
