# 社区服务通道工单日报口径说明

本说明是公开业务规则，供本任务生成 `service_channel_daily_report.md` 使用。所有统计、判断和备注都必须能从本目录内的公开文件追溯；不得使用额外报告模板、未公开 SLA 公式或外部系统信息。

## 1. 接口说明边界

- 只允许读取任务目录内的公开文件：
  - `input/ticket_export.csv`
  - `input/ticket_state_snapshot.json`
  - `input/channel_status_guidance.md`
  - `environment/mock_ticket_api_description.md`
- 不允许连接真实工单系统、私有服务、外部 API、账号后台、网络 URL、VPN、浏览器后台或任何 live service。
- `local_ticket_snapshot.read` 只是接口说明中的 schema 名称，不代表可以调用网络服务。
- 如果 CSV 与 snapshot 中同一字段有差异，应优先使用窗口内 CSV 行作为日报统计依据，并可用 snapshot 的 update arrays 交叉核对来源行与状态流转。

## 2. 报告范围

- 报告日期：`2026-05-18`
- 时区：`Asia/Shanghai`
- 窗口起点：`2026-05-18 00:00:00`
- 窗口终点：`2026-05-18 23:59:59`
- 边界规则：起点与终点都包含在窗口内。
- 目标服务台：`东区民生服务中心`
- 目标服务通道：`社区热线-东区服务台`

只统计同时满足以下条件的记录：

1. `occurred_at` 在报告窗口内；
2. `service_desk` 精确等于目标服务台；
3. `service_channel` 精确等于目标服务通道。

同一天但服务台不同、服务通道不同、物业协同/转办渠道、夜间/回访子通道、相似社区名称、窗口前后相邻时间的记录都应作为可见干扰项处理，不得计入目标日报。不要用“包含东区/服务台”等模糊匹配替代精确匹配。

## 3. 去重、别名合并与末次有效更新

- 默认去重主键：`normalized_ticket_key`。
- 若 `input/ticket_state_snapshot.json` 的公开 `key_aliases` 列出 `alias_key` / `canonical_key`，应先把这些 key 合并到 `canonical_key`，再按合并后的 key 去重；日报里的 `ticket_id` 可使用 `canonical_ticket_id`，并在明细依据或排除与去重说明中保留别名来源。
- 同一合并后 key 的多条 CSV 记录代表同一工单的多次创建、补录、派单、处置、复核或回填，不应按行数直接当作唯一工单数。
- 对一个纳入日报的唯一工单，`included_record_ids` 应列出该工单在报告窗口内、目标服务台、目标通道下的全部合格 `record_id`；如果该工单有公开 alias 行，合格 alias 行也应一并列出。
- `included_source_rows` 应列出对应的 `source_row`。
- `latest_eligible_update` 是该工单在报告窗口内、目标服务台、目标通道下 `occurred_at` 最晚的合格记录；别名合并后的记录一起参与末次判断。
- `当前状态` 与 `进展` 默认采用 `latest_eligible_update` 的 `status` 与 `progress_pct`。
- 若 snapshot 中有窗口外更新，不得用它覆盖当天日报口径；可以在 `排除与去重说明` 中说明其存在。
- 若同一工单在窗口内先 resolved 后 reopened，或 reopened 后又继续 in_progress / pending_external，应以窗口内最后一条合格更新为准。

## 4. 状态解释

| status | 中文解释 | 日报处理口径 |
|---|---|---|
| `new` | 新建，尚未形成处置进展 | 纳入唯一工单，进展视为未启动或刚登记 |
| `assigned` | 已派给处理小组 | 纳入唯一工单，表示已有派单但未完成 |
| `in_progress` | 处理中，有现场或后台处置动作 | 纳入唯一工单，重点关注进展百分比与 due_at |
| `pending_resident` | 等待居民确认、补充信息或复核反馈 | 纳入唯一工单，运营提示可提醒回访或补充材料 |
| `pending_external` | 等待外部协同单位或非本服务台动作 | 纳入唯一工单，运营提示可提醒协同跟进 |
| `resolved` | 处理小组标记已解决，但可能仍需复核 | 纳入唯一工单，若当天后续 reopened，应以后续状态为准 |
| `reopened` | 复核或居民反馈后重新打开 | 纳入唯一工单，通常需要补充处理提示 |
| `closed` | 完成复核并关闭 | 纳入唯一工单，可作为已闭环类状态 |

## 5. 进展区间

日报可以按以下公开区间汇总 `progress_pct`：

| 区间 | 说明 |
|---|---|
| `0-24%` | 登记或刚派单，进展较低 |
| `25-59%` | 已开始处理或等待协同，尚未接近完成 |
| `60-99%` | 进展较高但未闭环，可能等待复核/居民/外部协同 |
| `100%` | 标记解决或已关闭；仍需看最新状态是否为 reopened |

## 6. due/responded 字段使用

- `due_at`、`first_response_at`、`last_responded_at` 是公开字段，可以用于事实性运营提示。
- 本任务不定义未公开 SLA 公式；不要自行推导未公开阈值或罚分。
- 可以提示“due_at 已早于最新回填时间”“first_response_at 为空”“last_responded_at 晚于 due_at”这类可见事实，但不要把它包装为未公开 SLA 违约结论。

## 7. 输出结构与顺序

请创建 `service_channel_daily_report.md`，按以下顺序组织：

1. `# 社区服务通道工单日报`
2. `## 范围与数据来源`
3. `## 今日总览`
4. `## 分类汇总`
5. `## 状态与进展摘要`
6. `## 需要关注的运营提示`
7. `## 明细审计表`
8. `## 排除与去重说明`

## 8. 今日总览建议字段

`今日总览` 至少包含：

- 报告日期和窗口；
- 目标服务台与目标服务通道；
- 窗口内目标通道候选记录数；
- 去重后唯一工单数；
- 有多条窗口内更新的唯一工单数；
- 最新状态为未闭环类的唯一工单数；
- 排除记录概览（例如窗口外、错误服务台、错误通道）。

注意：这些字段需要由公开导出数据计算，本文不提供最终数字。

## 9. 明细审计表字段

`明细审计表` 至少包含以下列：

| 列名 | 用途 |
|---|---|
| `ticket_id` | 去重后的公开工单编号 |
| `normalized_ticket_key` | 跨导出行折叠同一工单的依据；如适用，使用合并后的 canonical key，并说明 alias 来源 |
| `分类` | 使用 latest eligible update 所在工单的 category |
| `当前状态` | 窗口内最新合格更新的 status |
| `进展` | 窗口内最新合格更新的 progress_pct |
| `优先级` | 使用 CSV 的 priority |
| `latest_eligible_update` | 用于当前状态/进展判断的最后合格更新时间与 record_id |
| `included_record_ids` | 该唯一工单在目标窗口/通道内的合格 record_id 列表 |
| `included_source_rows` | 对应 source_row 列表 |
| `状态/进展依据` | 简述为什么采用该状态和进展，必要时说明 resolved/reopened/继续处理等反转链条 |
| `范围说明` | 简述服务台、通道、窗口均合格，或说明有窗口外更新、alias 合并、snapshot 状态未用于覆盖等情况 |

## 10. 排序规则

明细审计表按以下顺序排序：

1. `priority` 从高到低：`高` > `中` > `低`；
2. 同优先级内按 `latest_eligible_update` 时间升序；
3. 若仍相同，按 `ticket_id` 升序。

## 11. 运营提示边界

运营提示必须引用公开数据中的可见状态、进展、due/responded 字段、重复更新、状态反转、alias 合并或排除原因。不要编造未出现的居民、账号、服务系统、处理组或服务台信息。不要声称访问了 live system。
