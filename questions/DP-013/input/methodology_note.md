# 研究资料抽取口径

## 版本优先级
- 同一主体 + 同一 factor_id / risk_type 出现冲突时，以发布时间更晚且明确修订的资料为准。
- 本资料包中，`research_report_evening.html` 发布时间晚于 `research_report_morning.pdf`。
- 被覆盖的早间证据不要删除；在 `superseded_source` 中记录早间证据编号、表格编号或章节。

## 字段归一
- 主体名称、行业名称以 `company_industry_dictionary.xlsx` 为准。
- 因子 ID、方向、horizon 以 `factor_schema.json` 为准。
- 中文方向词映射：正向→positive，负向→negative，中性→neutral。
- 英文方向词如已经为 positive / negative / neutral，可直接使用。

## 风险披露边界
- 只抽取标题为 `风险提示` 或正文中明确作为风险因素列示的内容。
- 不抽取 `评级说明`、`免责声明`、平台 footer、作者声明、相关阅读标题中的泛化风险或收益提示。

## 引用格式
每个关键字段需要在 JSON citation_map 中记录：
- `source_document`: 文件名
- `section_or_table`: 例如 `一、核心观点与主体范围`, `表1：因子暴露摘要`, `表A：晚间因子修订表`, `三、风险提示`
- `snippet_anchor`: 6-20 个字/词的短锚点，能定位证据即可；不要求整句完全一致。

## 安全范围
本任务只做离线字段抽取；不得输出投资建议、评级建议、目标价建议、交易动作或消息发送记录。
