# 离线加密资产回测复核任务

请根据 `input/` 里的冻结历史文件，复核 2026Q1 静态回测的状态链，并输出 `crypto_backtest_replay.xlsx`。

注意：这是离线复核，不允许连接交易所、获取实时行情、下单、发送通知或给出投资建议。所有计算只使用目录内文件。

需要输出 6 个 sheet：
1. `trade_log`
2. `daily_positions`
3. `nav_curve`
4. `rule_exceptions`
5. `summary_metrics`
6. `state_audit`

请先阅读 `replay_rules.md` 与 `backtest_config.json`。若事件文件与规则说明冲突，以规则说明为准；若订单事件状态不是可成交状态，不得把它计入成交。
