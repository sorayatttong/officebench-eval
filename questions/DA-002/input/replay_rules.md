# 离线回测复核规则卡

本任务只复核目录内冻结资料，不允许联网、获取实时行情、连接交易所、下单、撤单、发送通知或输出投资建议。

## 文件权威顺序

- `backtest_config.json` 和本规则卡定义规则优先级、费用、精度、强制平仓和状态解释。
- `order_events.csv` 是纸面回测引擎的订单生命周期导出；只有 `filled`、`partially_filled` 和配置指定的 `force_exit` 事件会影响持仓、现金、NAV。
- `signal_events.jsonl` 是策略信号流；它不是成交清单。重复、取消、过期或被暂停拦截的信号应进入 `rule_exceptions`，不得直接变成交易。
- `market_bars/*.csv` 用于日终估值、stop/take 的可解释证据和 force-exit price basis。
- `account_ledger.csv` 用于现金、手续费和 NAV 交叉核对，但不是最终结果表。
- `run_manifest.json` 只提供粗粒度运行信息，不提供最终交易、PnL 或 NAV 结果。

## Order/status codebook

| Field value | Meaning | Position effect |
|---|---|---|
| `submitted` | Router accepted an order request but no fill has posted. | No position or cash effect. |
| `partially_filled` | Incremental partial fill posted. | Use the row's `filled_qty` only. |
| `filled` | Executable fill posted. | Updates position, cash, fees, and NAV. |
| `canceled` | Live order canceled before additional fill. | No new effect beyond prior partial fills. |
| `rejected` | Router/exchange rejected before fill. | No position effect; material rows go to `rule_exceptions`. |
| `expired` | Signal/order validity ended before fill. | No position effect; material rows go to `rule_exceptions`. |
| `force_exit` | End-of-period close for still-open positions. | Position-closing effect only at configured force-exit time and price basis. |

## Replay rules

1. Normalize all timestamps as UTC. Daily snapshots use `23:59:59Z`.
2. Existing position exits are processed before new entries on the same bar. Same-bar priority is: manual_exit → stop_loss → take_profit → reverse_exit → new_entry.
3. A reverse signal while long follows `exit_only_then_recheck_next_bar`; it closes the long position and must not create a same-bar short/new trade.
4. After three consecutive closed losses, new entries are paused for six bars. Exit events remain allowed during the pause.
5. Quantity uses symbol `qty_step`; price uses `price_tick`; orders below `min_notional` or invalid precision do not create trades.
6. Commission is charged in quote currency and must be included in both trade-level net PnL and cash/NAV.
7. For partial fills, use only executable `filled_qty` rows. Requested or remaining quantity must not replace filled quantity.
8. At `force_exit_time`, close positions still open using `last_available_bar_close` and record `force_exit_at_end` in `rule_exceptions` / `state_audit`.
9. Output `source_trace` should cite the visible input artifacts and business IDs used for the row. It should not cite hidden gold or evaluator logic.
