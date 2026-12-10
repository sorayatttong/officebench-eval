# 多日盘后交易、权益分派、资金股份对账复核规则

本任务只处理随包提供的冻结导出文件。不要联网，不要查询实时行情，不要连接券商、交易柜台、行情 API 或交易系统，不要下单、撤单、发提醒，也不要输出任何投资决策、市场观点、后续操作建议或具体价格预期。

## A. 输入文件权威顺序

1. `corporate_actions.xlsx` 定义股权登记日、除权除息日、送转股比例、现金红利和扣税标志。权益归属按股权登记日持仓数量判断，不按除权日之后买入数量判断。
2. `security_balance_changes.xlsx` 是日终证券余额、待交收数量和冻结数量的高优先级来源；余额行与变动行要和成交、权益、冻结记录相互核对。
3. `cash_ledger.csv` 是资金到账状态和金额类型的高优先级来源，金额类型包括买入清算、卖出清算、佣金、印花税、过户费、现金红利、红利税。预期现金红利在权益/确认单中存在但资金流水缺失时，要作为复核记录列出。
4. `broker_statement.xlsx` 是可匹配成交的成交金额、费用、清算金额和合同编号来源；成交确认行优先于成交回报中的费用拆分。
5. `trade_fills.xlsx` 是实际成交数量、成交价格、成交时间和冲正/更正关系来源。`回报状态 = 冲正` 的行冲销原成交；`回报状态 = 更正` 的行作为替换后的有效成交。
6. `order_history.csv` 只用于订单生命周期和未成交/部成部撤复核，不得用委托数量、已成交数量或撤单数量替代成交回报数量。
7. `initial_positions.xlsx` 提供期初和登记日持仓状态；`记录类型 != 明细`、`持仓状态 = 停用`、小计和说明行不参与数量推进。
8. `closing_prices.csv` 提供估值价格。`除权有效` 和 `停牌` 不是缺失价格；`缺失` 时市值和未实现盈亏留空，不能按 0 估值。
9. `account_aliases.csv` 用于把资金账号 / 股东账号 / 账户短码映射到内部资产单元；输出按内部资产单元、市场和证券代码稳定聚合。

## B. 日期、权益与结算规则

1. 交易日和交收日不同。交易日盈亏按有效成交确认，证券日终余额按 `security_balance_changes.xlsx` 的余额和待交收字段确认。
2. `position_reconciliation` 必须同时展示期初数量、登记日数量、买入数量、卖出数量、送股数量、待交收数量、日终证券余额和估值可报告数量。
3. 估值可报告数量 = 日终证券余额 + 待交收数量。待交收卖出为负数，待交收买入为正数。
4. 送股增加数量但不增加成本金额；因此送股后总成本不变，平均成本价按新的可报告数量重算。
5. 现金红利和红利税属于 `cash_reconciliation`，不能计入 `realized_pnl`。
6. 买入费用计入持仓成本；卖出佣金、印花税和过户费扣减已实现盈亏。
7. 卖出成本 = 卖出前移动平均成本价 × 卖出数量。中间计算不提前四舍五入，输出金额保留 2 位小数，平均成本价保留 4 位小数。

## C. 输出 workbook

请生成 `output/trade_pnl_review.xlsx`，包含六个 sheet：`position_reconciliation`、`realized_pnl`、`unrealized_pnl`、`cash_reconciliation`、`account_summary`、`exceptions`。

`position_reconciliation` 列顺序：as_of_date, internal_unit, account_short_code, broker_fund_account, shareholder_account, market, symbol, name, opening_qty, record_date_qty, trade_buy_qty, trade_sell_qty, bonus_share_qty, transfer_in_qty, transfer_out_qty, pending_settlement_qty, settled_ending_qty, reportable_qty, opening_cost_amount, trade_buy_cost_amount, trade_sell_cost_amount, corporate_action_cost_adjustment, ending_cost_amount, adjusted_avg_cost_price, balance_source_ids, source_trace。

`realized_pnl` 列顺序：trade_date, settlement_date, internal_unit, market, symbol, name, side, executed_qty, gross_amount, cost_basis, commission, stamp_tax, transfer_fee, realized_pnl, settlement_amount, cash_status, fill_ids, statement_contract_id, source_trace。

`unrealized_pnl` 列顺序：valuation_date, internal_unit, market, symbol, name, reportable_qty, adjusted_avg_cost_price, cost_amount, closing_price, price_status, market_value, unrealized_pnl, valuation_status, source_trace。

`cash_reconciliation` 列顺序：as_of_date, internal_unit, account_short_code, broker_fund_account, amount_type, market, symbol, gross_cash_amount, fee_amount, tax_amount, net_cash_amount, settlement_status, related_ids, source_trace。

`account_summary` 列顺序：as_of_date, internal_unit, account_short_code, broker_fund_account, beginning_cost_amount, trade_buy_cost_amount, trade_sell_cost_amount, corporate_action_qty_delta, dividend_cash, withholding_tax, net_trade_cash, pending_cash_amount, ending_cost_amount, market_value, unrealized_pnl, realized_pnl, exception_count, source_trace。

`exceptions` 列顺序：as_of_date, internal_unit, account_short_code, market, symbol, name, review_type, review_detail, severity, related_ids, source_trace。

## D. 状态枚举和排序

`price_status` 使用 `valid` / `exright_valid` / `halt_price_used` / `price_missing`；`valuation_status` 使用 `valued` / `blank_price`；`settlement_status` 使用 `settled` / `pending` / `missing` / `not_applicable`；`severity` 使用 `high` / `review` / `info`。

复核类型包括：`post_record_date_trade_no_entitlement`、`bonus_share_applied`、`cash_dividend_missing`、`pending_settlement_security`、`pending_settlement_cash`、`corrected_fill_applied`、`price_missing`、`halt_or_exright_price_used`、`manual_fill_no_order_match`、`order_partial_cancel`、`rejected_order_no_fill`、`inactive_opening_ignored`。

排序：`position_reconciliation`、`unrealized_pnl` 按 internal_unit、market、symbol；`realized_pnl` 按 internal_unit、market、symbol、fill_ids；`cash_reconciliation` 按 as_of_date、internal_unit、amount_type、market、symbol、related_ids；`account_summary` 按 internal_unit；`exceptions` 按 severity(high > review > info)、internal_unit、symbol、review_type、related_ids。

## E. 来源追踪

每个输出行的 `source_trace` 必须覆盖参与判断的输入来源线索。持仓行至少覆盖 account_aliases、initial_positions、security_balance_changes、closing_prices；有成交或权益时还要覆盖 trade_fills / broker_statement / corporate_actions。资金行必须覆盖 cash_ledger，预期缺失现金还要覆盖 corporate_actions 和 broker_statement。复核行必须覆盖触发复核的订单、成交、权益、余额、资金或价格来源。
