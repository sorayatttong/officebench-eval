# 社区服务通道工单日报

## 范围与数据来源

- 报告日期：`2026-05-18`（时区 `Asia/Shanghai`）
- 统计窗口：`2026-05-18 00:00:00` 至 `2026-05-18 23:59:59`（含起止边界）
- 目标服务台：`东区民生服务中心`（精确匹配）
- 目标服务通道：`社区热线-东区服务台`（精确匹配）
- 使用材料（仅本任务目录内公开文件）：
  - `input/ticket_export.csv`：行级导出的主事件表，日报统计依据
  - `input/ticket_state_snapshot.json`：update 数组、`source_row` 引用与公开 `key_aliases`，用于别名合并与状态链核对
  - `input/channel_status_guidance.md`：统计口径、去重/别名规则、状态与进展解释、输出结构与排序规则
  - `environment/mock_ticket_api_description.md`：本地快照接口说明（仅 schema 描述，未调用任何服务）
- 数据处理方式：按公开口径先应用 `key_aliases` 合并，再按合并后的 `normalized_ticket_key` 去重；同一工单在窗口内末次合格更新的 `status` / `progress_pct` 作为当前状态与进展。
- 本报告全部数字由上述公开导出数据计算，未使用未公开公式、未公开 SLA 阈值或快照中的预置汇总。

## 今日总览

| 项目 | 数值 |
|---|---|
| 报告日期 | 2026-05-18（Asia/Shanghai） |
| 统计窗口 | 2026-05-18 00:00:00 ~ 2026-05-18 23:59:59（含边界） |
| 目标服务台 | 东区民生服务中心 |
| 目标服务通道 | 社区热线-东区服务台 |
| 导出行总数 | 64 |
| 窗口内目标通道候选记录数 | 50 |
| 去重后唯一工单数 | 19 |
| 有多条窗口内更新的唯一工单数 | 17 |
| 最新状态仍属未闭环类的唯一工单数 | 14 |
| 其中：已标记解决待复核（resolved） | 3 |
| 其中：已完成复核关闭（closed） | 2 |
| 排除记录数合计 | 14 |
| 　排除：窗口外时间 | 7 |
| 　排除：服务台不精确匹配 | 4 |
| 　排除：服务通道不精确匹配 | 3 |

说明：`50` 条窗口内候选记录折叠为 `19` 个唯一工单，记录数不等于工单数；未闭环类按公开状态解释取 `new`/`assigned`/`in_progress`/`pending_resident`/`pending_external`/`reopened`，`resolved` 单列为“已标记解决但仍可能需复核”，`closed` 单列为已闭环。

## 分类汇总

| 分类 | 唯一工单数 | 状态分布 | 优先级分布 |
|---|---|---|---|
| 便民咨询 | 3 | assigned 1 / closed 2 | 中 1 / 低 2 |
| 环境卫生 | 3 | in_progress 2 / pending_resident 1 | 高 2 / 中 1 |
| 路面/设施 | 3 | assigned 1 / reopened 1 / resolved 1 | 高 2 / 中 1 |
| 供水/排水 | 2 | in_progress 1 / pending_external 1 | 高 1 / 中 1 |
| 动物协助 | 1 | in_progress 1 | 中 1 |
| 噪声/扰民 | 1 | pending_resident 1 | 中 1 |
| 居家关怀 | 1 | in_progress 1 | 高 1 |
| 市容秩序 | 1 | reopened 1 | 中 1 |
| 排水/积水 | 1 | resolved 1 | 高 1 |
| 无障碍设施 | 1 | reopened 1 | 高 1 |
| 楼道维护 | 1 | resolved 1 | 中 1 |
| 绿化养护 | 1 | assigned 1 | 低 1 |
| **合计** | **19** | — | — |

## 状态与进展摘要

### 状态分布（按窗口内末次合格更新）

| status | 中文解释 | 唯一工单数 | 工单 |
|---|---|---|---|
| `new` | 新建 | 0 | — |
| `assigned` | 已派单 | 3 | TCK-CS-3115、TCK-CS-3103、TCK-CS-3110 |
| `in_progress` | 处理中 | 5 | TCK-CS-3113、TCK-CS-3118、TCK-CS-3111、TCK-CS-3106、TCK-CS-3119 |
| `pending_resident` | 等待居民 | 2 | TCK-CS-3102、TCK-CS-3108 |
| `pending_external` | 等待外部协同 | 1 | TCK-CS-3117 |
| `resolved` | 已解决待复核 | 3 | TCK-CS-3107、TCK-CS-3114、TCK-CS-3101 |
| `reopened` | 重新打开 | 3 | TCK-CS-3116、TCK-CS-3109、TCK-CS-3104 |
| `closed` | 已关闭 | 2 | TCK-CS-3112、TCK-CS-3105 |
| **合计** | — | **19** | — |

### 进展区间分布

| 进展区间 | 说明 | 唯一工单数 | 工单 |
|---|---|---|---|
| `0-24%` | 登记或刚派单，进展较低 | 2 | TCK-CS-3115、TCK-CS-3110 |
| `25-59%` | 已开始处理或等待协同，尚未接近完成 | 5 | TCK-CS-3113、TCK-CS-3106、TCK-CS-3103、TCK-CS-3119、TCK-CS-3108 |
| `60-99%` | 进展较高但未闭环，可能等待复核/居民/外部协同 | 7 | TCK-CS-3102、TCK-CS-3116、TCK-CS-3109、TCK-CS-3118、TCK-CS-3111、TCK-CS-3104、TCK-CS-3117 |
| `100%` | 标记解决或已关闭，需看最新状态是否 reopened | 5 | TCK-CS-3107、TCK-CS-3114、TCK-CS-3101、TCK-CS-3112、TCK-CS-3105 |
| **合计** | — | **19** | — |

### 优先级分布

| 优先级 | 唯一工单数 |
|---|---|
| 高 | 8 |
| 中 | 8 |
| 低 | 3 |
| **合计** | **19** |

## 需要关注的运营提示

以下提示只引用公开导出中可见的状态、进展、due/responded 字段与记录关系，不构成任何未公开 SLA 阈值或违约结论。

1. **窗口外状态回填未覆盖当日口径。** `TCK-CS-3101`、`TCK-CS-3116`、`TCK-CS-3117` 在 2026-05-19 凌晨有 reopened / in_progress / closed 回填，日报按公开口径保留 05-18 窗口内末次状态（分别 resolved/100、reopened/70、pending_external/90）。若后续日报沿用 snapshot 的 `snapshot_status`，会与当日口径不一致，需在交接时说明。
2. **状态反转后仍处未闭环。** "标记 resolved 后又在窗口内被 reopened / 继续处理"的工单有 4 个：TCK-CS-3116（resolved → reopened）；TCK-CS-3109（resolved → reopened）；TCK-CS-3118（resolved → reopened → in_progress）；TCK-CS-3104（resolved → reopened）。这些工单窗口内曾出现 resolved/100，但末次状态已不是 resolved，100% 进展不代表已闭环，建议优先安排复核。
3. **进展过半但闭环依赖居民或外部单位。** 最新状态为 `pending_resident`/`pending_external` 的工单共 3 个：TCK-CS-3102（pending_resident/60%）、TCK-CS-3108（pending_resident/55%）、TCK-CS-3117（pending_external/90%）。这些工单进展已过半，但闭环取决于居民确认/补充材料或外部单位回传，建议按回访与协同跟进，不要把进展百分比直接当作完成度。
4. **due_at 已早于窗口内最新回填时间。** 按公开字段直接比对，共 8 个工单：TCK-CS-3113（due_at 2026-05-18 17:00，last_responded_at 2026-05-18 18:20:00，当前 in_progress/50%）；TCK-CS-3116（due_at 2026-05-18 16:00，last_responded_at 2026-05-18 18:43:10，当前 reopened/70%）；TCK-CS-3109（due_at 2026-05-18 19:00，last_responded_at 2026-05-18 19:31:15，当前 reopened/80%）；TCK-CS-3118（due_at 2026-05-18 19:00，last_responded_at 2026-05-18 22:19:30，当前 in_progress/60%）；TCK-CS-3111（due_at 2026-05-18 09:00，last_responded_at 2026-05-18 22:46:10，当前 in_progress/85%）；TCK-CS-3107（due_at 2026-05-18 14:00，last_responded_at 2026-05-18 23:59:59，当前 resolved/100%）；TCK-CS-3119（due_at 2026-05-18 12:00，last_responded_at 2026-05-18 15:11:00，当前 in_progress/55%）；TCK-CS-3117（due_at 2026-05-18 22:00，last_responded_at 2026-05-18 22:31:00，当前 pending_external/90%）。此处仅陈述可见时间先后，不推导罚分或 SLA 结论。
5. **缺少首次响应时间。** `first_response_at` 为空的工单：TCK-CS-3113（环境卫生，当前 in_progress/50%）、TCK-CS-3118（居家关怀，当前 in_progress/60%）、TCK-CS-3119（环境卫生，当前 in_progress/55%），共 3 个，建议核对首次响应登记是否漏填。
6. **别名合并需在系统侧收敛。** `east-manual:TCK-CS-3116` / `TCK-CS-3116A` 与 `east:TCK-CS-3116` 指向同一桥下护栏事项，跨键共 4 条窗口内更新（R-043、R-044、R-045、R-046）。若不合并会重复计为 2 个工单，并可能把 18:42:09 的 reopened 与 15:50:12 的 resolved 分开看。
7. **近名服务台/通道干扰已排除。** 窗口内另有 `东区民生服务站`、`东区民生服务中心综合窗口`（服务台不匹配）与 `社区热线-东区夜间服务台`、`社区热线-东区服务台-回访`、`物业协同-转办`（通道不匹配）的记录，均未计入本日报；建议报表取数时坚持精确匹配，避免"东区/服务台"模糊匹配带来的虚增。
8. **仅一条窗口内更新即已关闭的工单。** TCK-CS-3112（便民咨询，closed/100%）、TCK-CS-3105（便民咨询，closed/100%） 窗口内只有一条记录，无后续复核或回填；其余 17 个工单均有 2 条及以上窗口内更新，追溯时需按 `included_record_ids` 逐条核对。

## 明细审计表

排序：`priority` 高→中→低；同优先级按 `latest_eligible_update` 时间升序；仍相同按 `ticket_id` 升序。

| ticket_id | normalized_ticket_key | 分类 | 当前状态 | 进展 | 优先级 | latest_eligible_update | included_record_ids | included_source_rows | 状态/进展依据 | 范围说明 |
|---|---|---|---|---|---|---|---|---|---|---|
| TCK-CS-3102 | `east:TCK-CS-3102` | 环境卫生 | pending_resident（等待居民） | 60% | 高 | 2026-05-18 14:22:10 / R-007 | R-005、R-006、R-007 | row-005、row-006、row-007 | R-005 new/0 → R-006 in_progress/45 → R-007 pending_resident/60；取末次 R-007（pending_resident/60）。窗口内三次更新，末次为居民确认等待。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3113 | `east:TCK-CS-3113` | 环境卫生 | in_progress（处理中） | 50% | 高 | 2026-05-18 18:15:45 / R-032 | R-031、R-032 | row-031、row-032 | R-031 new/0 → R-032 in_progress/50；取末次 R-032（in_progress/50）。窗口内创建后进入处理中，first_response_at 为空。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3116 | `east:TCK-CS-3116` | 路面/设施 | reopened（重新打开） | 70% | 高 | 2026-05-18 18:42:09 / R-046 | R-043、R-044、R-045、R-046 | row-043、row-044、row-045、row-046 | R-043 new/0 → R-044 assigned/30 → R-045 resolved/100 → R-046 reopened/70；取末次 R-046（reopened/70）。alias 合并：east-manual:TCK-CS-3116（R-044、R-046）并入 canonical east:TCK-CS-3116（R-043、R-045）；15:50:12 R-045 标为 resolved/100，18:42:09 R-046 复查后 reopened/70，按合并后末次取 reopened；R-047（2026-05-19 00:20:16 in_progress/80）在窗口外，不覆盖当日；snapshot_status=in_progress 属窗口外回填。 | 服务台/通道精确匹配，窗口内；含 alias 行（TCK-CS-3116A）；另有窗口外记录 R-047(2026-05-19 00:20:16) 未计入；snapshot 状态未用于覆盖当日 |
| TCK-CS-3109 | `east:TCK-CS-3109` | 无障碍设施 | reopened（重新打开） | 80% | 高 | 2026-05-18 19:30:37 / R-025 | R-023、R-024、R-025 | row-023、row-024、row-025 | R-023 new/0 → R-024 resolved/100 → R-025 reopened/80；取末次 R-025（reopened/80）。12:20:18 R-024 标为 resolved/100，19:30:37 R-025 居民反馈后 reopened/80，按末次取 reopened（状态反转）。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3118 | `east:TCK-CS-3118` | 居家关怀 | in_progress（处理中） | 60% | 高 | 2026-05-18 22:18:44 / R-056 | R-053、R-054、R-055、R-056 | row-053、row-054、row-055、row-056 | R-053 new/0 → R-054 resolved/100 → R-055 reopened/45 → R-056 in_progress/60；取末次 R-056（in_progress/60）。12:28:39 R-054 标为 resolved/100，18:05:12 R-055 家属反馈后 reopened/45，22:18:44 R-056 继续 in_progress/60，按末次取 in_progress（resolved→reopened→继续处理）。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3111 | `east:TCK-CS-3111` | 供水/排水 | in_progress（处理中） | 85% | 高 | 2026-05-18 22:45:33 / R-029 | R-028、R-029 | row-028、row-029 | R-028 new/0 → R-029 in_progress/85；取末次 R-029（in_progress/85）。窗口内仅创建与处理中两条记录。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3115 | `east:TCK-CS-3115` | 路面/设施 | assigned（已派单） | 20% | 高 | 2026-05-18 23:10:02 / R-037 | R-036、R-037 | row-036、row-037 | R-036 new/0 → R-037 assigned/20；取末次 R-037（assigned/20）。窗口内创建后夜间派单。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3107 | `east:TCK-CS-3107` | 排水/积水 | resolved（已解决待复核） | 100% | 高 | 2026-05-18 23:59:59 / R-019 | R-016、R-017、R-018、R-019 | row-016、row-017、row-018、row-019 | R-016 new/0 → R-017 assigned/25 → R-018 in_progress/70 → R-019 resolved/100；取末次 R-019（resolved/100）。R-016（00:00:00）与 R-019（23:59:59）均为含边界记录，二者都计入窗口。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3106 | `east:TCK-CS-3106` | 动物协助 | in_progress（处理中） | 40% | 中 | 2026-05-18 13:15:14 / R-015 | R-014、R-015 | row-014、row-015 | R-014 new/0 → R-015 in_progress/40；取末次 R-015（in_progress/40）。窗口内创建后进入处理中。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3103 | `east:TCK-CS-3103` | 便民咨询 | assigned（已派单） | 25% | 中 | 2026-05-18 15:05:31 / R-009 | R-008、R-009 | row-008、row-009 | R-008 new/0 → R-009 assigned/25；取末次 R-009（assigned/25）。窗口内创建后仅派单，无后续处置回填。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3119 | `east:TCK-CS-3119` | 环境卫生 | in_progress（处理中） | 55% | 中 | 2026-05-18 15:10:07 / R-060 | R-057、R-058、R-059、R-060 | row-057、row-058、row-059、row-060 | R-057 new/0 → R-058 assigned/20 → R-059 pending_external/40 → R-060 in_progress/55；取末次 R-060（in_progress/55）。窗口内经历 assigned→pending_external→in_progress，末次为处理中；first_response_at 为空。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3104 | `east:TCK-CS-3104` | 市容秩序 | reopened（重新打开） | 65% | 中 | 2026-05-18 16:05:20 / R-012 | R-010、R-011、R-012 | row-010、row-011、row-012 | R-010 new/0 → R-011 resolved/100 → R-012 reopened/65；取末次 R-012（reopened/65）。11:30:55 R-011 标为 resolved/100，16:05:20 R-012 复核后 reopened/65，按窗口内末次取 reopened（状态反转）。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3114 | `east:TCK-CS-3114` | 楼道维护 | resolved（已解决待复核） | 100% | 中 | 2026-05-18 16:55:09 / R-035 | R-034、R-035 | row-034、row-035 | R-034 assigned/30 → R-035 resolved/100；取末次 R-035（resolved/100）。R-033（2026-05-17 22:30:18 new/0）为前一日记录，不计入窗口；窗口内采用 R-034→R-035。 | 服务台/通道精确匹配，窗口内；另有窗口外记录 R-033(2026-05-17 22:30:18) 未计入 |
| TCK-CS-3101 | `east:TCK-CS-3101` | 路面/设施 | resolved（已解决待复核） | 100% | 中 | 2026-05-18 17:40:03 / R-003 | R-001、R-002、R-003 | row-001、row-002、row-003 | R-001 new/0 → R-002 assigned/20 → R-003 resolved/100；取末次 R-003（resolved/100）。R-004（2026-05-19 00:12:18 reopened/70）在窗口外，不覆盖当日口径；snapshot_status=reopened 属窗口外回填。 | 服务台/通道精确匹配，窗口内；另有窗口外记录 R-004(2026-05-19 00:12:18) 未计入；snapshot 状态未用于覆盖当日 |
| TCK-CS-3108 | `east:TCK-CS-3108` | 噪声/扰民 | pending_resident（等待居民） | 55% | 中 | 2026-05-18 21:10:08 / R-022 | R-020、R-021、R-022 | row-020、row-021、row-022 | R-020 new/0 → R-021 pending_external/50 → R-022 pending_resident/55；取末次 R-022（pending_resident/55）。18:30:44 pending_external 后 21:10:08 转 pending_resident，按末次取等待居民（状态转换）。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3117 | `east:TCK-CS-3117` | 供水/排水 | pending_external（等待外部协同） | 90% | 中 | 2026-05-18 22:30:18 / R-051 | R-049、R-050、R-051 | row-049、row-050、row-051 | R-049 assigned/25 → R-050 in_progress/65 → R-051 pending_external/90；取末次 R-051（pending_external/90）。R-048（2026-05-17 21:35:00）为前一日记录，不计入窗口；窗口内末次为 R-051 pending_external/90；R-052（2026-05-19 00:04:11 closed/100）在窗口外，不覆盖当日；snapshot_status=closed 属窗口外回填。 | 服务台/通道精确匹配，窗口内；另有窗口外记录 R-048(2026-05-17 21:35:00)、R-052(2026-05-19 00:04:11) 未计入；snapshot 状态未用于覆盖当日 |
| TCK-CS-3112 | `east:TCK-CS-3112` | 便民咨询 | closed（已关闭） | 100% | 低 | 2026-05-18 12:00:00 / R-030 | R-030 | row-030 | R-030 closed/100；取末次 R-030（closed/100）。窗口内仅一条 closed 记录。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3105 | `east:TCK-CS-3105` | 便民咨询 | closed（已关闭） | 100% | 低 | 2026-05-18 15:18:09 / R-013 | R-013 | row-013 | R-013 closed/100；取末次 R-013（closed/100）。窗口内仅一条 closed 记录。 | 服务台/通道精确匹配，窗口内 |
| TCK-CS-3110 | `east:TCK-CS-3110` | 绿化养护 | assigned（已派单） | 15% | 低 | 2026-05-18 17:05:19 / R-027 | R-026、R-027 | row-026、row-027 | R-026 new/0 → R-027 assigned/15；取末次 R-027（assigned/15）。窗口内仅创建与派单，进展较低。 | 服务台/通道精确匹配，窗口内 |

## 排除与去重说明

### 去重与别名

- 去重主键为 `normalized_ticket_key`；先应用 snapshot 公开 `key_aliases`（`east-manual:TCK-CS-3116` → `east:TCK-CS-3116`），再按合并后 key 去重，因此 `TCK-CS-3116A` 并入 `TCK-CS-3116`。
- 窗口内 50 条合格记录折叠为 19 个唯一工单；其中 2 个工单在窗口内只有 1 条合格记录，17 个工单有 2 条及以上（含 alias 行一起参与末次判断）。
- 同一工单的多条记录为创建、补录、派单、处置、复核、回填等重复更新，按一条工单统计；明细表 `included_record_ids` / `included_source_rows` 列出全部合格记录以便追溯。

### 窗口外记录（7 条，未计入）

| record_id | ticket_id | occurred_at | 说明 |
|---|---|---|---|
| R-004 | TCK-CS-3101 | 2026-05-19 00:12:18 | 晚于窗口终点（2026-05-19 00:12:18），该工单仍有窗口内合格记录，此条不参与末次判断 |
| R-033 | TCK-CS-3114 | 2026-05-17 22:30:18 | 早于窗口起点（2026-05-17 22:30:18），该工单仍有窗口内合格记录，此条不参与末次判断 |
| R-041 | TCK-CS-3123 | 2026-05-17 23:50:19 | 早于窗口起点（2026-05-17 23:50:19），该工单在窗口内无合格记录，整体不计入当日工单 |
| R-042 | TCK-CS-3124 | 2026-05-19 00:08:02 | 晚于窗口终点（2026-05-19 00:08:02），该工单在窗口内无合格记录，整体不计入当日工单 |
| R-047 | TCK-CS-3116 | 2026-05-19 00:20:16 | 晚于窗口终点（2026-05-19 00:20:16），该工单仍有窗口内合格记录，此条不参与末次判断 |
| R-048 | TCK-CS-3117 | 2026-05-17 21:35:00 | 早于窗口起点（2026-05-17 21:35:00），该工单仍有窗口内合格记录，此条不参与末次判断 |
| R-052 | TCK-CS-3117 | 2026-05-19 00:04:11 | 晚于窗口终点（2026-05-19 00:04:11），该工单仍有窗口内合格记录，此条不参与末次判断 |

其中 `TCK-CS-3123`（R-041，2026-05-17 23:50:19）与 `TCK-CS-3124`（R-042，2026-05-19 00:08:02）在窗口内无任何合格记录，因此不作为当日工单计入；`TCK-CS-3101`、`TCK-CS-3114`、`TCK-CS-3116`、`TCK-CS-3117` 仅剔除窗口外记录，工单本身仍按窗口内记录计入。

### 服务台不精确匹配（4 条，未计入）

| record_id | ticket_id | service_desk | occurred_at | 说明 |
|---|---|---|---|---|
| R-038 | TCK-CS-3120 | 西区民生服务中心 | 2026-05-18 09:20:31 | 名称与目标服务台相近但不精确等于 `东区民生服务中心` |
| R-039 | TCK-CS-3121 | 北区民生服务中心 | 2026-05-18 10:40:17 | 名称与目标服务台相近但不精确等于 `东区民生服务中心` |
| R-061 | TCK-CS-3125 | 东区民生服务站 | 2026-05-18 16:50:22 | 名称与目标服务台相近但不精确等于 `东区民生服务中心` |
| R-064 | TCK-CS-3128 | 东区民生服务中心综合窗口 | 2026-05-18 23:58:30 | 名称与目标服务台相近但不精确等于 `东区民生服务中心` |

### 服务通道不精确匹配（3 条，未计入）

| record_id | ticket_id | service_channel | occurred_at | 说明 |
|---|---|---|---|---|
| R-040 | TCK-CS-3122 | 物业协同-转办 | 2026-05-18 13:00:05 | 与目标通道相近或为其子/协同渠道，不精确等于 `社区热线-东区服务台` |
| R-062 | TCK-CS-3126 | 社区热线-东区夜间服务台 | 2026-05-18 17:20:35 | 与目标通道相近或为其子/协同渠道，不精确等于 `社区热线-东区服务台` |
| R-063 | TCK-CS-3127 | 社区热线-东区服务台-回访 | 2026-05-18 19:05:44 | 与目标通道相近或为其子/协同渠道，不精确等于 `社区热线-东区服务台` |

### 其他口径说明

- snapshot 中 `snapshot_status` / `snapshot_progress_pct` 为快照时刻的最新已知状态，可能包含窗口外更新，日报不采用其覆盖窗口内末次合格更新；相关工单已在明细表"范围说明"中标注。
- `due_at`、`first_response_at`、`last_responded_at` 仅作事实性引用，本报告未定义或使用任何未公开 SLA 公式与阈值。
- 全部数据来自本地公开文件，未调用真实工单系统、外部 API、网络 URL 或任何 live service，未使用账号、凭证或真实客户信息。
