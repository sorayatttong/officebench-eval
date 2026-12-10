# 更晚更正卡片

## 更正卡列表

| source_id | update_time | source_role | source_status | affected_source | corrected_or_limited_item | writing_instruction |
|---|---|---|---|---|---|---|
| SRC-COR-1608 | 2026-04-17T16:08:00+08:00 | late_correction_card | current | SRC-SB-1521 | 南部样例池成交额采用 448.6 synthetic_billion，剔除维护批次 | 只替换成交额字段，不替换南部涨跌幅和宽度行 |
| SRC-COR-1614 | 2026-04-17T16:14:00+08:00 | late_correction_card | current | SRC-WIDTH-0930, draft_margin_71pct | 宽度采用 `SRC-WP-1518` 的可交易排除后分母 | 可以解释早盘 71% 为被替换口径 |
| SRC-COR-1619 | 2026-04-17T16:19:00+08:00 | late_correction_card | current | SRC-THEME-1015 | “智能终端”需按 segment/source_role 拆分 | 不要把硬件链和云边资源机械合并 |
| SRC-COR-1624 | 2026-04-17T16:24:00+08:00 | late_correction_card | current | working_draft_1540 | “全市场主线明确”“资金继续流入”等措辞缺少本地支撑 | 改成描述性、局部、非建议性表述 |

## 备注

更正卡可能只覆盖一个字段或一句话，不表示整个原文件都作废。请在 `daily_recap.md` 内嵌一个简短的来源取舍/更正表，说明采用、替换或排除的理由。
