# 离线因子评估口径说明

## 1. 样本期
- 训练期和测试期以 `universe.xlsx / params_codebook` 为准，日期边界均为闭区间。
- 本次输出只统计测试期，不需要重新训练模型，也不要补写代码。

## 2. Rank IC
- 对每个测试期，分别计算 `baseline_score` 和 `model_score` 与 `fwd_20_return` 的 Spearman Rank IC。
- 缺少未来收益、缺少对应 score、或不在允许股票池内的记录，不进入该 score 的 IC 分母。
- 本任务使用已给出的 score 快照，不要求重新 winsorize、z-score、行业中性化或训练模型。
- 因子暴露缺失只作为数据质量风险记录；只要该记录存在有效 score、收益标签且满足 universe 规则，仍可进入相应 score 的 IC 分母。
- ICIR = 测试期 Rank IC 均值 / 测试期 Rank IC 的样本标准差。
- 正 IC 占比 = Rank IC > 0 的测试期数量 / 有效测试期数量。

## 3. TopN
- 每个测试期只从 eligible 股票中选择 TopN。
- eligible 要求：`pool_status=active`、可交易、未停牌、板块允许、行业不在禁入名单、存在 model_score。`watch` 只进入数据风险统计，不进入 IC 分母或 TopN 候选。
- TopN 排序不要求未来收益标签存在；未来收益缺失只影响 Rank IC 分母。
- 排序顺序：`model_score` 降序；若相同，`liquidity_rank` 升序；仍相同，`symbol` 升序。

## 4. 输出
- 输出一个新的 `.xlsx` 文件，不要只输出 Markdown 表格。
- 不要给出买卖建议；summary 只解释固定规则下的排序质量和数据风险。
