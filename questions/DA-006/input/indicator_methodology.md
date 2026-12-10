# 指标口径说明

本说明只用于历史数据复盘中的指标口径统一，不要求连接实时行情或外部系统，也不构成任何真实操作建议。

## 数据范围

- 复盘窗口为 `2026-04-17` 至 `2026-05-15`，仅处理 `trading_calendar.csv.is_open = 1` 的日期。
- 行情文件为 `strategy_review_bars.csv`，一行表示一个证券在某交易日某个 `review_time` 的冻结复核快照。
- 复盘默认使用 `review_time = 15:00` 的确认快照。
- 若 `trading_calendar.csv.ops_session_flag = AM_REVIEW_REQUIRED`，该日期需同时保留午间复核快照和收盘确认快照；最终标签仍以各自快照时间判断，午间快照用于差异留痕。
- “上一交易日”以 `trading_calendar.csv.pretrade_date` 为准，不按自然日回退。

## 指标定义

- `MA20`：当前复核快照及之前连续 19 个有效交易日收盘价的简单平均，包含当前快照。
- `MA20_prev`：上一交易日确认快照对应的 `MA20`。
- `ma20_slope`：`MA20 - MA20_prev`。
- `TR`：`max(high - low, abs(high - pre_close), abs(low - pre_close))`。
- `ATR14`：当前复核快照及之前连续 13 个有效交易日 `TR` 的简单平均，包含当前快照。
- 若没有足够历史计算 MA20、MA20_prev 或 ATR14，`history_status` 写为 `insufficient_history`，相关数值留空，不用不足窗口替代。
- 边界比较使用包含等号的口径：`close == MA20` 归入 `close >= MA20`。

## 输出列口径

- `indicator_by_date` 每个复核快照一行，保留 MA20、上一交易日、TR/ATR14、历史状态和基础标签。
- `signals` 与 `indicator_by_date` 使用相同键，记录基础标签、规则原因和阈值边界。
- `risk_overrides` 与 `indicator_by_date` 使用相同键，记录覆盖前标签、停牌状态、风险状态、最终标签和覆盖原因。
- `summary` 用 `summary_key` / `summary_value` / `note` 汇总行数，不要求和输入文件行顺序一致。
