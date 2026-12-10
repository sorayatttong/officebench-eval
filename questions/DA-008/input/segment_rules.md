# 离线信号段复盘口径备忘

## 数据边界

本次复盘只使用工作区内冻结的 `kline_ohlcv.csv`、`signal_params.xlsx` 和 `trading_calendar.csv`。不要联网补行情，不调用行情、券商、交易、邮件、IM 或外部消息接口，也不要把结果推送到外部系统。

## 指标口径

- 移动均线按收盘价计算，窗口包含当前交易日。
- 如果某证券截至当前交易日的可用交易日数量不足窗口长度，该日不参与有效信号判断；输出异常标记写 `insufficient_history`。
- 窗口平均成交量使用同一个窗口，包含当前交易日。
- MA 趋势看当前 MA 是否大于前一个可计算 MA；如果前一个 MA 还不可计算，趋势记为 `undetermined`，该日不生成有效信号。
- `停牌标记=停牌` 的记录保留在明细中，但不参与有效信号判断，异常标记写 `suspended_bar`。

## 参数选择

先使用 `signal_params.xlsx` 中 `生效状态=active` 且 `适用证券` 精确包含该证券代码的单证券覆盖行；没有单证券覆盖行时，使用该证券所属分组的 active 默认行。inactive 版本只作历史备注，不参与本次计算。

## 信号日口径

某交易日同时满足以下条件时，记为信号日：

1. 收盘价相对当日 MA 的超出比例 ≥ 参数表中的 `突破阈值`。
2. 当日成交量 / 窗口平均成交量 ≥ 参数表中的 `量比阈值`。
3. MA 趋势为向上。
4. 该日不是停牌记录，且没有 `insufficient_history` 或 `ma_trend_undetermined` 异常。

## 信号段切分

- 每个证券单独切分，不跨证券合并。
- 某证券的第一个信号日作为第一段起始日。
- 后续信号日如果距离上一信号日的缺失交易日数 ≤ `缺口容忍交易日数`，并入当前段。
- 如果缺失交易日数超过容忍值，上一段在上一信号日结束，当前信号日另起新段。
- 缺失交易日数只按 `trading_calendar.csv` 中标记为交易日但没有形成信号的日期计算；周末和节假日不计入。
- `duration_trading_days` 是区间起止日之间的交易日历交易日数量，起止日均包含在内。

## 区间统计

- 区间收益 = 结束日收盘价 / 起始日收盘价 - 1。
- 最大回撤使用该信号段起止日期内该证券的收盘价序列，从区间内任意历史高点到后续低点计算。
- 小数口径：价格和 MA 保留 4 位以内即可；收益、回撤、突破比例和量比建议保留 6 位以内。
- 输出排序：证券代码升序、区间起始日升序、区间结束日升序；明细表按证券代码、交易日期升序。

## 输出字段

生成 `output/kline_signal_segments.xlsx`，包含四个 sheet：

1. `indicator_values`：`security_code`, `security_name`, `trade_date`, `close`, `ma_window`, `ma_value`, `prev_ma_value`, `ma_trend`, `breakout_ratio`, `volume_ratio`, `signal_day`, `exception_flag`。
2. `signal_segments`：`security_code`, `security_name`, `segment_no`, `start_date`, `end_date`, `duration_trading_days`, `signal_day_count`, `gap_trading_days_max`, `segment_return`, `max_drawdown`, `trigger_rules`。
3. `segment_summary`：`security_code`, `security_name`, `segment_count`, `longest_duration`, `average_segment_return`, `deepest_drawdown_segment`, `deepest_max_drawdown`。
4. `exceptions`：`security_code`, `security_name`, `trade_date`, `exception_type`, `detail`。

## 使用提醒

输出只表示固定规则下的历史复盘结果，不构成预测、评级或操作建议。
