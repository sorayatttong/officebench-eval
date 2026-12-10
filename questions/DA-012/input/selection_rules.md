# 条件选股规则卡（冻结版）

本规则卡只用于离线规则筛选结果复核，不代表任何投资建议、交易建议、涨停预测或真实操作计划。

## 输出目标

生成 `output/rule_based_stock_screen.xlsx`，包含四个 sheet：`selected_symbols`、`excluded_symbols`、`reason_summary`、`rule_audit`。

## 输入解释

- `candidate_universe.csv` 是候选池导出；`源系统活跃分` 是上游系统字段，不参与本规则评分。
- `market_snapshot.csv` 是独立行情快照；只对候选池中的证券进行规则评估，快照中的非候选证券不进入输出明细。
- `indicator_snapshot.xlsx` 的 valuation、liquidity、momentum 三个 sheet 是必需因子组；`coverage_flags` 只说明来源覆盖状态，不直接等于输出原因。
- `theme_codebook.csv` 是题材代码表；题材权重和允许状态以该文件为准。
- `market_regime.md` 是本批次分组准入参数说明。

## 硬性条件

候选标的必须同时满足：

1. 在 `market_snapshot.csv` 中有可用快照行。
2. 不是 ST，且不是停牌。
3. 总市值在 50 亿至 500 亿之间，边界值包含在内。
4. 涨跌幅在 3.00% 至 8.00% 之间，边界值包含在内。
5. 换手率不低于 8.00%，边界值包含在内。
6. 题材代码在 `theme_codebook.csv` 中为 `allow`。
7. valuation、liquidity、momentum 三个必需因子组都有该证券记录，分数字段非空，且 `as_of_date` 不早于 2026-06-14。
8. 若 `market_regime.md` 将交易板块或题材状态设为本轮观察池，则该标的不进入 `selected_symbols`。

## Primary reason priority

如果一个候选标的触发多个剔除条件，`excluded_symbols.primary_exclusion_reason` 只填写一个主原因，按以下优先级从高到低选择：

1. `st_or_halt`
2. `scoped_regime_block`
3. `market_cap_out_of_range`
4. `pct_change_out_of_range`
5. `turnover_below_min`
6. `theme_not_allowed`
7. `missing_required_metric`
8. `stale_required_metric`

`excluded_symbols.triggered_rule_codes` 必须保留该标的触发过的全部规则代码，使用英文逗号或分号分隔均可。

## Selection score

只对通过硬性条件的候选标的计算：

`selection_score = valuation_score + liquidity_score + momentum_score + theme_weight`

`candidate_universe.csv` 中的 `源系统活跃分` 不参与本规则卡评分。

## 排序

`selected_symbols` 排序：

1. `selection_score` 降序；
2. 若相同，按快照 `换手率%` 降序；
3. 若仍相同，按 `symbol` 升序。

`excluded_symbols` 排序：先按 `priority_rank` 升序，再按 `symbol` 升序。

## 汇总与审计

`reason_summary` 至少包含三类行：

- `summary_group = primary_exclusion_reason`：按主剔除原因计数；
- `summary_group = selected_theme_group`：按入选标的的主题组计数；
- `summary_group = scoped_regime_affected`：分别统计北交所和 watch_only 题材受分组准入参数影响的候选数。

`rule_audit` 需要列出本规则卡的每个 rule_code、评估候选数、触发候选数和最多 6 个示例代码；`selection_score_formula` 与 `selected_sort_order` 对入选标的评估。
