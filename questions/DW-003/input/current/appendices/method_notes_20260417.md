# 方法说明：宽度、成交额与来源取舍

## 宽度口径

- 今日合并宽度使用 `tradable_after_exclusions`：排除维护池、旧日摘录、盘中草稿和 note_only 行。
- `SRC-WP-1518` 提供上涨、下跌、平盘和分母行；`SRC-COR-1614` 说明为何不用早盘 71% 旁注。
- 若简报提到早盘或草稿口径，只能作为修订说明，不能作为当前市场宽度。

## 成交额口径

- `synthetic_billion` 是示例金额单位，来自交易所风格导出或更正卡。
- 换手分桶是百分比或样本数，来自工作底稿，不能与成交额合并。
- 南部样例池成交额需核对 `SRC-COR-1608`，因为 `SRC-SB-1521` 有部分替换。

## 来源状态

`current`、`current_context_only`、`partially_superseded`、`superseded`、`excluded`、`stale_prior_date` 的含义不同。写作时请说明取舍，不要只按文件夹名判断。
