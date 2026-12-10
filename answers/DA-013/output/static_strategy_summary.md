# 盘前静态策略摘要

报告日期：2026-06-22　行情基准日：20260619

## 1. 数据来源与口径

- 报告日期：2026-06-22
- 行情基准日：20260619（取输入行情中不晚于报告日期的最新交易日）
- 输入文件清单（均为本次工作区提供的离线静态文件，未联网、未调用任何行情或交易接口）：
  - `input/行情快照_20260619.csv`（339 行，10 个标的，34 个交易日）
  - `input/每日指标_20260619.csv`（9 行）
  - `input/复权因子_20260619.csv`（348 行，final 339 行、preview 9 行）
  - `input/股票基础信息.csv`（10 行，用于板块与风险警示状态）
  - `input/观察池.xlsx`（工作表 `观察池`，10 行）
  - `input/策略规则卡.md`、`input/报告模板.md`、`input/数据批次说明.md`
- 有效观察池：观察池 worksheet 共 10 行，其中 `active_flag=Y` 且 20260619 落在 `effective_start`/`effective_end` 区间内（空 `effective_end` 视为长期有效）的 8 只进入 `indicator_snapshot`、`signal_flags`、`risk_notes` 主体；未生效或已失效 2 行（601318.SH：`active_flag=N` 且 `effective_end=20260601` 已失效；000858.SZ：`effective_start=20260625` 晚于行情基准日，尚未生效）只计入 `inactive_watchlist_rows` 汇总。
- 复权收益口径：仅使用 `复权因子_20260619.csv` 中 `factor_status=final` 的记录，`adjusted_close = close × adjust_factor`；同一标的/日期同时存在 preview 与 final 时只取 final，被 final 覆盖而未使用的 preview 行共 9 行（300750.SZ、600777.SH、688981.SH 各 3 个日期）。5 日、20 日涨跌幅以行情基准日 adjusted_close 分别除以向前第 5、第 20 个有效交易日 adjusted_close 再减 1；年初至今以本年度首个有效交易日（20260102）adjusted_close 为基期。涨跌停参考价仍基于行情快照原始 `pre_close`，不使用复权价。
- 字段单位：`vol` 为手，`amount` 为千元，`total_mv` / `circ_mv` 为万元；收益率字段输出小数比例（如 0.0615 表示 6.15%），收益率四舍五入到 4 位小数，价格四舍五入到 2 位小数。涨跌停比例按股票基础信息读取：主板普通标的 ±10%，ST/风险警示标的 ±5%，创业板与科创板 ±20%。

## 2. 数据基准

| 项目 | 数量 | 说明 |
| --- | --- | --- |
| 观察池总行数 | 10 | workbook `观察池` 工作表全部行 |
| 有效观察池标的 | 8 | `active_flag=Y` 且在有效区间内，构成本报告主体 |
| 未生效/已失效观察池行 | 2 | 601318.SH（已失效）、000858.SZ（尚未生效） |
| 缺失行情基准日有效收盘价 | 1 | 601012.SH 无 20260619 行情记录 |
| 每日指标缺失 | 1 | 603882.SH 无 20260619 记录且无可用前一交易日记录 |
| 每日指标滞后（`update_flag=late_prior_day`） | 1 | 002475.SZ 仅有 20260618 记录，按滞后指标使用 |
| 停牌标的数（行情 `vol=0`） | 0 | 行情快照无零成交量记录，故不另设停牌剔除 |
| 数据质量问题标的数（`data_quality_issue_count`） | 3 | 601012.SH、002475.SZ、603882.SH |
| 非观察池行情行（行情基准日） | 2 | 20260619 共 9 条行情，其中 7 条属有效主体，2 条为未生效/已失效观察池标的（000858.SZ、601318.SH），不进主体表；行情文件中的 10 个 ts_code 均出现在观察池 workbook 内，此处“非观察池行”指不属于有效观察池主体的行情行 |
| 被忽略的 preview 复权因子行 | 9 | 与 final 同日同标的，已按规则弃用 |

## 3. 信号分布

各 `primary_flag` 数量：

| primary_flag | 含义 | 数量 |
| --- | --- | --- |
| data_exception | 数据异常 | 2 |
| risk_watch | 风险观察 | 2 |
| momentum_watch | 动量观察 | 1 |
| valuation_watch | 估值观察 | 1 |
| neutral_track | 中性跟踪 | 2 |
| 合计 | — | 8 |

按 `watch_group` 汇总：

| watch_group | 标的数 | primary_flag 分布 |
| --- | --- | --- |
| 核心持仓 | 1 | neutral_track 1 |
| 新能源观察 | 2 | momentum_watch 1；data_exception 1 |
| 科技成长 | 1 | risk_watch 1 |
| 消费电子 | 1 | neutral_track 1 |
| 红利低估 | 1 | valuation_watch 1 |
| 风险观察 | 1 | risk_watch 1 |
| 制造观察 | 1 | data_exception 1 |

观察组 × primary_flag 交叉计数：

| summary_key | 数量 |
| --- | --- |
| `group_flag_count_制造观察__data_exception` | 1 |
| `group_flag_count_新能源观察__data_exception` | 1 |
| `group_flag_count_新能源观察__momentum_watch` | 1 |
| `group_flag_count_核心持仓__neutral_track` | 1 |
| `group_flag_count_消费电子__neutral_track` | 1 |
| `group_flag_count_科技成长__risk_watch` | 1 |
| `group_flag_count_红利低估__valuation_watch` | 1 |
| `group_flag_count_风险观察__risk_watch` | 1 |

## 4. 重点观察说明

以下仅陈述固定规则命中事实与对应字段取值。

| ts_code | 名称 | 观察组 | primary_flag | secondary_flags | 5 日 | 20 日 | 年初至今 | PE_TTM | PB | 换手率(%) | 量比 | 数据质量 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 600519.SH | 贵州茅台 | 核心持仓 | neutral_track | none | 0.0450（4.50%） | 0.0800（8.00%） | 0.1200（12.00%） | 27.42 | 8.76 | 0.3124 | 1.18 | ok |
| 300750.SZ | 宁德时代 | 新能源观察 | momentum_watch | none | 0.0838（8.38%） | 0.1800（18.00%） | 0.2784（27.84%） | 24.15 | 4.58 | 0.9061 | 1.31 | ok |
| 688981.SH | 中芯国际 | 科技成长 | risk_watch | momentum_watch | 0.0810（8.10%） | 0.3646（36.46%） | 0.6345（63.45%） | 54.22 | 3.12 | 1.8520 | 1.43 | ok |
| 002475.SZ | 立讯精密 | 消费电子 | neutral_track | none | 0.0521（5.21%） | 0.1100（11.00%） | 0.1470（14.70%） | 31.08 | 3.87 | 2.4428 | 0.96 | stale_daily_basic |
| 000001.SZ | 平安银行 | 红利低估 | valuation_watch | none | -0.0150（-1.50%） | 0.0252（2.52%） | 0.0601（6.01%） | 5.63 | 0.58 | 0.2841 | 0.71 | ok |
| 600777.SH | 新潮能源 | 风险观察 | risk_watch | momentum_watch | 0.0794（7.94%） | 0.0625（6.25%） | -0.1000（-10.00%） | 18.40 | 1.02 | 1.1000 | 1.25 | ok |
| 601012.SH | 隆基绿能 | 新能源观察 | data_exception | none | — | — | — | 16.72 | 1.46 | 0.8120 | 0.88 | missing_current_quote |
| 603882.SH | 海岚装备 | 制造观察 | data_exception | none | 0.0223（2.23%） | 0.0600（6.00%） | 0.0903（9.03%） | — | — | — | — | missing_daily_basic |

规则命中事实说明：

- 600519.SH（贵州茅台，核心持仓）：PE_TTM 27.42、PB 8.76、5 日涨跌幅 0.0450（4.50%）、20 日涨跌幅 0.0800（8.00%）、量比 1.18、换手率 0.3124%，上述指标均未达到动量、估值与风险规则的对应阈值，记为 `neutral_track`。
- 300750.SZ（宁德时代，新能源观察）：5 日涨跌幅 0.0838（8.38%）≥ 6%、量比 1.31 ≥ 1.20、换手率 0.9061% ≥ 0.80%，三项同时满足，命中 `momentum_watch`；20 日涨跌幅 0.1800（18.00%）未超过 25%，PE_TTM 24.15 未超过 50，不构成 `risk_watch` 条件。
- 688981.SH（中芯国际，科技成长）：PE_TTM 54.22 > 50 且 20 日涨跌幅 0.3646（36.46%）> 25%，两项均命中 `risk_watch`；同时 5 日涨跌幅 0.0810（8.10%）≥ 6%、量比 1.43 ≥ 1.20、换手率 1.8520% ≥ 0.80%，亦命中 `momentum_watch`，按优先级仅在 `primary_flag` 记录 `risk_watch`，`secondary_flags` 记录 `momentum_watch`（risk_notes 分列 `high_pe_ttm`、`high_20d_return`、`rule_priority_overlap`）。
- 002475.SZ（立讯精密，消费电子）：每日指标仅有 20260618 记录（`update_flag=late_prior_day`），按滞后指标使用，`basic_status=stale_prior_day`、`data_quality_status=stale_daily_basic`；以滞后指标 PE_TTM 31.08、PB 3.87、换手率 2.4428%、量比 0.96 判定，5 日涨跌幅 0.0521（5.21%）未达 6%，不命中动量条件，其余条件亦不满足，记为 `neutral_track`。
- 000001.SZ（平安银行，红利低估）：PE_TTM 5.63 ≤ 12、PB 0.58 ≤ 1.20、20 日涨跌幅 0.0252（2.52%）落在 [-8%, 8%] 区间，三项同时满足，命中 `valuation_watch`；5 日涨跌幅 -0.0150（-1.50%），年初至今 0.0601（6.01%）。
- 600777.SH（新潮能源，风险观察）：股票基础信息 `is_risk_warning=Y`，属 ST/风险警示标的，涨跌停参考价按 ±5% 计算（6.74 / 6.10）；同时 5 日涨跌幅 0.0794（7.94%）≥ 6%、量比 1.25 ≥ 1.20、换手率 1.1000% ≥ 0.80%，亦命中 `momentum_watch`，按优先级取 `risk_watch`（risk_notes：`risk_warning_security`、`rule_priority_overlap`）。该标的年初至今涨跌幅为 -0.1000（-10.00%）。
- 601012.SH（隆基绿能，新能源观察）：行情文件缺少 20260619 有效收盘价，该标的行情最后日期为 20260618，5 日/20 日/年初至今涨跌幅与涨跌停参考价均无法计算，按 `data_exception` 处理（risk_notes：`missing_current_quote`）；其 20260619 每日指标记录存在（PE_TTM 16.72、PB 1.46、换手率 0.8120%、量比 0.88）。
- 603882.SH（海岚装备，制造观察）：每日指标文件无 20260619 记录，也无 `update_flag=late_prior_day` 的前一交易日记录，PE_TTM、PB、换手率、量比缺失，无法判定估值与动量条件，按 `data_exception` 处理（risk_notes：`missing_daily_basic`）；行情与涨跌幅可计算（5 日 0.0223、20 日 0.0600、年初至今 0.0903）。

## 5. 风险提示

规则卡风险条件与数据质量异常（`risk_notes` 分类型逐条记录，未合并）：

| risk_type | 次数 | 涉及标的 |
| --- | --- | --- |
| missing_current_quote（缺行情基准日有效收盘价） | 1 | 601012.SH |
| missing_daily_basic（每日指标缺失且无滞后记录） | 1 | 603882.SH |
| stale_daily_basic（每日指标为前一交易日滞后值） | 1 | 002475.SZ |
| risk_warning_security（ST/风险警示标的） | 1 | 600777.SH |
| high_pe_ttm（PE_TTM > 50） | 1 | 688981.SH |
| high_20d_return（20 日涨跌幅 > 25%） | 1 | 688981.SH |
| rule_priority_overlap（多规则同时命中，按优先级取 primary_flag） | 2 | 688981.SH、600777.SH |

补充事实：

- 数据质量状态分布：`data_quality_count_missing_current_quote` 1 只；`data_quality_count_missing_daily_basic` 1 只；`data_quality_count_ok` 5 只；`data_quality_count_stale_daily_basic` 1 只
- 601012.SH 因缺行情基准日收盘价，其涨跌停参考价、5 日/20 日/年初至今涨跌幅在本报告内为空值，相关条件无法判定，不属于规则命中。
- 603882.SH 因缺每日指标，PE_TTM、PB、换手率、量比为空值，动量与估值条件无法判定。
- 002475.SZ 使用 20260618 滞后指标，其 PE_TTM、PB、换手率、量比与行情基准日不同步，判定结果仅代表该滞后日期的指标状态。
- 600777.SH 为风险警示标的，涨跌停参考价按 ±5% 计算，与主板普通标的的 ±10% 不同。
- 观察池中 601318.SH（已失效）、000858.SZ（尚未生效）及 20260619 行情文件中的这 2 条非主体行情行，未参与任何信号判定与统计口径（仅计入 `inactive_watchlist_rows` 与 `non_watchlist_current_quote_rows`）。
- 复权因子中 9 条 preview 记录与 final 同日同标的，已全部弃用，未参与收益率计算。

## 6. 免责声明

本报告仅基于本次工作区提供的静态输入文件（行情快照、每日指标、复权因子、股票基础信息、观察池 workbook）与 `策略规则卡.md` 中的固定规则生成，全部计算离线完成，未联网、未调用 Tushare 或任何行情、券商、交易接口，未执行任何下单或对外发送动作。报告内容为数据整理与固定规则判定结果的客观记录，仅供研究参考，不构成投资建议。输入数据的完整性、滞后与口径差异已在第 2、5 节列明，使用前请自行核对原始数据。
