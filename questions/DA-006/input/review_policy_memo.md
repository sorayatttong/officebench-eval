# 离线复盘口径备忘录

本备忘录面向策略运营复盘，只要求整理历史标签和核对汇总，不包含真实下单、外部推送或实时系统调用。

## 复核标签

- 历史充足且收盘价不低于 MA20，同时 MA20 较上一交易日上行时，基础标签为 `qualified_signal`。
- 历史充足且收盘价不低于 MA20，但 MA20 未较上一交易日上行时，基础标签为 `watch_only`。
- 历史充足但收盘价低于 MA20 时，基础标签为 `no_signal`。
- 历史不足时，基础标签为 `insufficient_history`。

## 市场状态覆盖

- 停复牌事件以 `停复牌事件.suspend_type`、`suspend_timing` 和 `ann_time` 为准；全天停牌或复核时点前仍未恢复的记录，应覆盖普通复核标签。
- 风险警示以 `风险警示记录.imp_date` 为生效日；解除记录生效前，风险状态持续有效。
- 同一交易日同一复核时点同时命中停牌覆盖和风险警示时，先按停牌处理，再记录风险状态作为辅助说明。
- 若无停牌覆盖但风险警示仍有效，最终标签为 `blocked_by_market_risk_off`。
- 若无市场状态覆盖，最终标签沿用基础标签。

## 建议的汇总项

- `review_row_count`：复核明细总行数。
- `ready_row_count`：历史充足的复核行数。
- `insufficient_history_count`：历史不足行数。
- `base_qualified_signal_count`、`base_watch_only_count`、`base_no_signal_count`：基础标签计数。
- `override_row_count`：最终标签不同于基础标签的行数。
- `blocked_by_halt_count`、`blocked_by_market_risk_off_count`：市场状态覆盖计数。
- `final_qualified_signal_count`、`final_watch_only_count`、`final_no_signal_count`：覆盖后的普通标签计数。
- `half_session_row_count`：午间复核快照行数。
- `risk_and_halt_overlap_count`：同一行同时处于停牌覆盖和风险警示有效期的行数。
