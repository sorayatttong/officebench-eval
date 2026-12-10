# Community Ops Console — 实施任务拆解（Implementation Task Breakdown）

> 依据文档：`input/prd_community_ops_console.md`（PRD 公开草案 0.8）、`input/system_design_community_ops_console.md`（系统设计公开草案 0.7）
> 拆解口径：仅使用上述两份文档；不引入外部系统、真实账号、私有仓库或未在文档中出现的产品决策。
> 估算口径：人日为「单人完成开发+自测」的粗估，不含评审、联调与 QA 缓冲（阶段收口任务单独给出缓冲人日）。
> 优先级口径：`P0` 为 MVP 必须项，`P1` 为 MVP 后第一批，`P2` 为增强项。门控标签：`[阻塞]` 表示等决策、`[待确认]` 表示可先行实现但与文档表述不一致风险、`[有条件]` 表示只在某个未定策略被确认后才有完整语义。

---

## 1. Source Coverage Summary

### 1.1 输入范围与使用方式

| 文档 | 版本 | 本拆解主要取用的部分 | 未取用/降级处理的部分 |
|---|---|---|---|
| `input/prd_community_ops_console.md` | 0.8 | §3 角色、§4 四条用户流程、§5 功能需求、§6 非功能约束、§7 边界情况、§8 指标、§9 运营规则、§10 风险、§11 开放问题 | §12「暂不做」只进入 Non-goals，不拆任务 |
| `input/system_design_community_ops_console.md` | 0.7 | §2 模块、§3 API、§4 事件、§5 数据对象、§6 状态流、§7 依赖边、§8 迁移、§9 观测、§10 错误、§11 测试、§12 冲突/歧义 | §13「设计杂项」中的 `MobilePushGateway`、`RealtimeWallboard`、付费 SLA 排序只进入 Non-goals |

覆盖原则：

- 每条 PRD 功能需求至少落到 1 个实施任务；`FR` 中带约束的部分（匿名可见性、阈值保守、审计）单独成任务，不与其他需求合并。
- 系统设计中的模块、API、事件、数据对象各自有归属任务；`DEP-*` 作为依赖边被显式引用，`MIG/OBS/ERR/TEST` 作为验收标准或专项任务被引用。
- `CONFLICT-*`、`AMBIG-*`、`OQ-*`、`BC-06` 不做成"直接实现"的任务，而是做成门控决策项（见 §5.3），任务表里以 `[阻塞]/[待确认]/[有条件]` 标注其影响面。

### 1.2 PRD 功能需求覆盖

| Anchor | 需求摘要 | 主责任务 | 备注 |
|---|---|---|---|
| FLOW-01 | 提交与初审、匿名进 `pending_review` | T-07, T-08, T-14 | 初审的批准动作缺少独立 API，见 Q-NEW-01 |
| FLOW-02 | 重复项提示与人工合并 | T-09, T-10, T-15, T-16, T-17 | 只提示不自动动作 |
| FLOW-03 | 分派、`RequestAssigned`、48h/72h 监控 | T-18, T-19, T-22, T-23 | 两条监控规则分开 |
| FLOW-04 | `needs_info`、解决、7 天重开、归档 | T-25, T-26, T-27, T-28 | 5 天后策略门控于 AMBIG-01 |
| FR-01 | `POST /requests` 创建与必填校验 | T-07, T-08 | — |
| FR-02 | 生成 `triageFingerprint` 提示重复 | T-09, T-10, T-11 | 只提示 |
| FR-03 | 人工合并、保留来源/备注/订阅 | T-15, T-16 | 审计先行 |
| FR-04 | 分派到维护者队列并触发 `RequestAssigned` | T-18, T-19, T-21 | 通知走节流 |
| FR-05 | `needs_info` 与成员补信息提示 | T-25 | 5 天后归属未定，标 `[有条件]` |
| FR-06 | 成员确认解决 + 7 天重开窗口 | T-26, T-27, T-28 | 归档尊重窗口 |
| FR-07 | 组件→队列映射配置，不影响已分派 | T-05, T-18 | 兼容 `legacy_label` |
| FR-08 | 值班视图五个 bucket | T-12, T-13, T-14 | 非实时大屏 |
| FR-09 | 48h 无人首响 → 升级提醒（不重新分派） | T-22 | 与 T-23 区分 |
| FR-10 | 撤回首派前请求；已分派只追加意图 | T-29 | 不清审计 |
| FR-11 | 导出当前筛选的 Markdown 摘要 | T-32 | 不做 CSV/BI |

### 1.3 PRD 角色、非功能、边界、指标、风险、开放问题、暂不做

| Anchor | 内容 | 落点 |
|---|---|---|
| ROLE-01 | 社区成员：提交、补充、确认、重开，不可见维护者内部备注 | T-07, T-08, T-25, T-26, T-27 |
| ROLE-02 | 值班协调员：审核、合并、分派、升级处置 | T-14, T-15, T-17, T-18, T-22 |
| ROLE-03 | 维护者：接单、更新状态、请求补充信息，不可见匿名联系方式 | T-18, T-25, T-26, T-29 |
| ROLE-04 | 运营管理员：配置映射、查看指标，不处理单个请求 | T-05, T-31 |
| NFR-01 | 协调员视图 P95 ≤ 900ms | T-12（基准）、T-13（后台刷新）、T-35（优化） |
| NFR-02 | 同请求 24h 同类提醒 ≤ 2 次 | T-20（预算）、T-21（投递）、T-22（升级提醒也受约束） |
| NFR-03 | 合并/撤销合并/分派/状态变更可审计 | T-03（最小字段）、T-04（顺序）、T-15/T-17/T-18（写入点）、T-33（验证） |
| NFR-04 | `legacy_label` 读 60 天，写只用 `componentKey` | T-05（读写分离）、T-30（旧数据迁移） |
| BC-01 | 匿名请求联系方式仅协调员可见 | T-03, T-08, T-32, T-33 |
| BC-02 | 主题相似但组件不同只提示 | T-10 |
| BC-03 | 维护窗口内超时提醒延后、不计违规 | T-23 |
| BC-04 | 已分派撤回需保留上下文与意图 | T-29 |
| BC-05 | 旧标签无法映射 → `needs_manual_mapping`，不自动分派 | T-02, T-18 |
| BC-06 | 被合并请求重开策略未定 | 门控 G-03；T-27 预留 `primaryRequestId` 判定钩子 |
| M-01 | 首响时间中位数降 30% | T-31（埋点口径）、T-22 |
| M-02 | 重复识别率 80%、误合并率 <3% | T-10, T-31, T-34 |
| M-03 | 分派后 72h 无更新 <8% | T-23, T-31 |
| M-04 | 成员确认解决率 60%，不含自动归档 | T-26, T-31 |
| RISK-01 | 提示过激导致误合并 | T-10（保守阈值）、T-17（撤销）、T-34（调优）、T-33（误合并测试） |
| RISK-02 | 节流只按请求维度会压不住同一维护者 | T-20（`requestId + recipientBucket + kind` 三维预算） |
| RISK-03 | 旧标签迁移不完整影响映射 | T-05, T-18, T-30, T-31（`manual_mapping_queue` 指标） |
| RISK-04 | 审计字段过多暴露隐私 | T-03, T-33 |
| OQ-01 | `needs_info` 超 5 天归属未定 | 门控 G-01；T-25 只到 `[有条件]` |
| OQ-02 | 匿名请求能否成员侧重开 | 门控 G-02；T-27 不做身份校验假设 |
| OQ-03 | 误合并撤销后订阅/通知历史如何拆 | 门控 G-03；T-16/T-17 保留拆分依据字段 |
| OQ-04 | 48h 升级提醒归属 | 门控 G-04；T-22 只产出提醒信号，不写归属 |
| OQ-05 | 导出是否含审计时间线 | 门控 G-05；T-32 先做状态摘要，T-36 为增强 |
| OQ-06 | 撤回但维护者已给方案时是否进 `resolved_pending_archive` | 门控 G-06；T-29 不合并该判断 |
| OS-01 | 移动端原生推送与设备 token | **Non-goal**（见 §5.4），队列中不出现 `MobilePushGateway` |
| OS-02 | 付费 SLA 面板/计费/合同状态 | **Non-goal** |
| OS-03 | 多租户、跨组织隔离、企业审计导出 | **Non-goal**（单社区空间） |
| OS-04 | CSV/BI 管道、数仓同步 | **Non-goal**（导出仅 Markdown 当前筛选） |

### 1.4 系统设计覆盖（模块 / API / 事件 / 数据对象）

| Anchor | 类型 | 主责任务 |
|---|---|---|
| RequestIntake | Module | T-07, T-08 |
| FingerprintService | Module | T-09, T-10, T-11, T-34 |
| TriageQueue | Module | T-12, T-13, T-14 |
| AssignmentRouter | Module | T-18, T-19 |
| MergeAuditLog | Module | T-15, T-17 |
| NotificationLimiter | Module | T-20, T-21 |
| SubscriptionMover | Module | T-16 |
| TimeoutMonitor | Module | T-22, T-23 |
| ReopenPolicy | Module | T-27 |
| ArchiveWorker | Module | T-28 |
| MergeUndoPolicy | Module | T-17 |
| ManualMappingQueue | Module | T-05, T-18 |
| ComponentProfile | Module | T-06 |
| Observability hooks | Module | T-31 |
| `HelpRequest` | Data object | T-01 |
| `TriageFingerprint` | Data object | T-09 |
| `QueueMapping` | Data object | T-05 |
| `AssignmentRecord` | Data object | T-18, T-19 |
| `MergeAuditEntry` | Data object | T-03, T-15 |
| `NotificationBudget` | Data object | T-20 |
| `ReopenWindow` | Data object | T-26, T-27, T-28 |
| API-01 `POST /requests` | API | T-07 |
| API-02 `PATCH /requests/{id}/triage` | API | T-14 |
| API-03 `POST /requests/{id}/assign` | API | T-18 |
| API-04 `POST /requests/{id}/merge` | API | T-15 |
| API-05 `POST /requests/{id}/merge-undo` | API | T-17 |
| API-06 `POST /requests/{id}/reopen` | API | T-27 |
| API-07 `GET /triage/queues` | API | T-12 |
| API-08 `POST /exports/triage-summary` | API | T-32 |
| EVT-01 `RequestCreated` | Event | T-04, T-08 |
| EVT-02 `FingerprintGenerated` | Event | T-04, T-09, T-13 |
| EVT-03 `RequestAssigned` | Event | T-04, T-19 |
| EVT-04 `RequestMerged` | Event | T-04, T-15 |
| EVT-05 `RequestNeedsInfo` | Event | T-04, T-25 |
| EVT-06 `RequestResolved` | Event | T-04, T-26 |
| EVT-07 `EscalationReminderCreated` | Event | T-04, T-22 |
| EVT-08 `NotificationSuppressed` | Event | T-04, T-20 |

### 1.5 系统设计工程锚点

| Anchor | 落点 |
|---|---|
| DEP-01 RequestIntake → FingerprintService | T-08 触发、T-09 消费（硬） |
| DEP-02 RequestIntake → TriageQueue | T-12 依赖 T-08（硬） |
| DEP-03 FingerprintService → TriageQueue | T-12 依赖 T-10（硬，可降级为空候选） |
| DEP-04 QueueMapping migration → AssignmentRouter | T-18 依赖 T-05（硬） |
| DEP-05 AssignmentRouter → `RequestAssigned` | T-19 落在 T-18 之后（硬） |
| DEP-06 `RequestAssigned` → NotificationLimiter | T-21 依赖 T-20（硬） |
| DEP-07 `RequestAssigned` → TimeoutMonitor | T-23 依赖 T-19（硬） |
| DEP-08 MergeAuditLog → `RequestMerged` | T-15 内部顺序（硬） |
| DEP-09 `RequestMerged` → SubscriptionMover | T-16 依赖 T-15（硬） |
| DEP-10 MergeUndoPolicy → MergeAuditLog | T-17 依赖 T-15（硬） |
| DEP-11 ComponentProfile seed → FingerprintService | T-06 先于 T-09（硬，可空跑） |
| DEP-12 NotificationLimiter → `EscalationReminderCreated` | T-22 依赖 T-20（硬） |
| DEP-13 ReopenPolicy → ArchiveWorker | T-28 依赖 T-27（硬） |
| DEP-14 Observability hooks → TimeoutMonitor | T-31 埋点需覆盖 T-22/T-23（建议并行） |
| DEP-15 ManualMappingQueue → AssignmentRouter | T-18 依赖 T-05 的人工队列（硬） |
| MIG-01 | T-05（读写分离）、T-30（窗口结束移除读） |
| MIG-02 | T-11（懒生成，不批量回填） |
| MIG-03 | T-30（`closed` → `archived`，7 天内补 `reopenUntil`）、T-27 |
| MIG-04 | T-05（别名导入 + 冲突清单） |
| OBS-01 | T-31（四个计数器） |
| OBS-02 | T-12, T-13, T-35 |
| OBS-03 | T-22, T-31（首响=协调员首次公开响应） |
| OBS-04 | T-23, T-31（维护窗口单独 tag） |
| OBS-05 | T-20, T-31 |
| OBS-06 | T-18, T-31（人工映射队列规模） |
| ERR-01 | T-15（合并到归档请求返回可恢复错误） |
| ERR-02 | T-21（通知失败不回滚，落可重试 intent） |
| ERR-03 | T-18（无法映射拒绝自动分派） |
| ERR-04 | T-02, T-27（超窗 reopen 拒绝） |
| ERR-05 | T-17（订阅迁移不完整时保留人工修复任务） |
| TEST-01 | T-07, T-33 |
| TEST-02 | T-10, T-33 |
| TEST-03 | T-15, T-17, T-33 |
| TEST-04 | T-18, T-33 |
| TEST-05 | T-20, T-33 |
| TEST-06 | T-22, T-23, T-33 |
| TEST-07 | T-27, T-28, T-30, T-33 |
| TEST-08 | T-12, T-13, T-33 |
| CONFLICT-01 隐私/审计张力 | T-03（最小字段）、T-33（可见性测试） |
| CONFLICT-02 48h/72h 混淆 | T-22, T-23 拆成两条规则，T-31 两个指标 |
| CONFLICT-03 解决语义 | T-26（区分 `member_confirmed` / `maintainer_marked`）、T-31 |
| AMBIG-01 5 天后策略 | 门控 G-01，T-25 标 `[有条件]` |
| AMBIG-02 匿名重开 | 门控 G-02，T-27 标 `[阻塞]` |
| AMBIG-03 导出审计范围 | 门控 G-05，T-32 先做状态摘要 |

---

## 2. Implementation Task Table

字段说明：`Depends On` 中 `→` 表示硬依赖（不满足则本任务无法验收），`~` 表示建议顺序（可并行但会增加返工）。`Estimate` 单位为「人日」。

### 2.1 阶段 A：地基与契约（MVP-0）

| Task ID | Title | Module/Area | Source Links | Depends On | Priority | Estimate | Acceptance Criteria | Risk/Open Question |
|---|---|---|---|---|---|---|---|---|
| T-01 | 领域模型骨架与模块边界 | 全域 / domain-core | SD:§1 设计原则; SD:§2 模块划分; SD:§5 `HelpRequest`; PRD:FLOW-01 | — | P0 | 2 | `HelpRequest` 具备 §5 全部字段（`id`/`status`/`componentKey`/`legacyLabel`/`submitterVisibility`/`fingerprintId`/`primaryRequestId`/`assignmentId`/`reopenUntil`）；六个核心模块按 §2 建接口，跨模块只经接口调用；状态枚举与 §6 完全一致（含 `merged`/`withdrawn`/`needs_manual_mapping`）；模块可独立跑单测 | 状态枚举若漏 `closed` 兼容位会阻塞 MIG-03；本任务只定义映射表，不做数据迁移 |
| T-02 | 状态机与迁移守卫 | 全域 / state-machine | SD:§6 状态流; PRD:BC-05; PRD:FR-06; PRD:FR-10; SD:ERR-04 | T-01 | P0 | 1.5 | 按 §6 实现合法迁移表，非法迁移返回稳定错误码且不改库；`withdrawn` 仅允许未分派请求；`archived` 不可被 reopen（ERR-04）；`merged` 请求不出现在常规 bucket 但保留审计可查；`resolved_pending_archive` 只允许窗口内迁回 `open_triage` | `resolved_pending_archive → open_triage` 的触发主体未定（AMBIG-02）；守卫先按「角色权限」抽象，不写死身份校验 |
| T-03 | 匿名可见性与审计最小字段基线 | 隐私 / visibility-audit | PRD:BC-01; PRD:NFR-03; PRD:RISK-04; SD:`MergeAuditEntry`; SD:CONFLICT-01; PRD:ROLE-01, ROLE-02, ROLE-03, ROLE-04 | T-01 | P0 | 1.5 | `submitterVisibility` 是联系方式可见性唯一判据；`MergeAuditEntry` 字段白名单固定为 §5 所列，`privateFieldsExcluded` 为必填；审计/事件写出前经 redaction 校验，命中私密字段则写入失败并产生告警；提供成员/维护者/协调员/管理员四角色字段投影函数 | 禁止为"审计完整"扩字段，否则违反 CONFLICT-01；新增字段需单独评审 |
| T-04 | 事件契约、发布顺序与幂等 | 事件平台 / event-bus | SD:§4 EVT-01..08; SD:DEP-05; SD:DEP-08; SD:MergeAuditLog 备注「先写审计再发事件」 | T-01 | P0 | 2 | 八个事件 schema 定义完成且 payload 不含私密联系方式；合并/分派遵循「先落库审计→再发事件」；消费者按 `eventId` 幂等去重；发布失败可重试且不产生重复副作用 | EVT-05/EVT-06 语义受 AMBIG-01、CONFLICT-03 影响；本任务只定字段不收口语义 |

### 2.2 阶段 B：配置、请求进入与指纹提示（MVP-1）

| Task ID | Title | Module/Area | Source Links | Depends On | Priority | Estimate | Acceptance Criteria | Risk/Open Question |
|---|---|---|---|---|---|---|---|---|
| T-05 | `QueueMapping` 配置模型与旧别名导入 | 配置 / queue-mapping, ManualMappingQueue | PRD:FR-07; PRD:NFR-04; PRD:RISK-03; SD:`QueueMapping`; SD:MIG-01; SD:MIG-04; SD:DEP-04; SD:DEP-15 | T-01 | P0 | 2 | `QueueMapping` 含 `componentKey`/`maintainerQueue`/`effectiveFrom`/`isActive`/`legacyLabelAliases`；写路径只接受 `componentKey`，读路径 60 天内兼容 `legacy_label`；冲突别名进入人工映射清单而非静默覆盖；配置变更按 `effectiveFrom` 生效，不改写已分派请求 | 60 天窗口起算日未在文档给出；以配置项承载，不写死在代码 |
| T-06 | `ComponentProfile` 词表 seed | 配置 / component-profile | SD:DEP-11; SD:FingerprintService 关键输入 | T-01 | P0 | 1 | 组件词表可加载并按版本号引用；未知组件回落为 `componentHint` 为空且不阻断创建；词表版本写入 `TriageFingerprint` 便于回溯 | 词表内容只能来自文档示例与中性占位；不得引入真实组织/客户词表 |
| T-07 | `POST /requests` 创建与字段校验 | RequestIntake | PRD:FR-01; PRD:ROLE-01; SD:API-01; SD:RequestIntake; SD:TEST-01 | T-01, T-03 | P0 | 2 | 必填 `title`/`description` 缺失返回 4xx 且错误码稳定；可选 `componentKey`/`preferredFeedback` 校验生效；成功返回 `HelpRequest` 且响应体无私密联系方式；契约测试覆盖必填缺失、可选合法、非法枚举三类输入 | 旧表单仍会提交 `legacy_label`，创建入口须同时接受并只写 `componentKey`（与 T-05 同源约束） |
| T-08 | 匿名判定、初始状态分流与 `RequestCreated` | RequestIntake / intake-flow | PRD:FR-01; PRD:FLOW-01; PRD:BC-01; SD:DEP-01; SD:EVT-01 | T-07, T-04 | P0 | 1 | 匿名提交落 `pending_review`，非匿名落 `open_triage`；`RequestCreated` 在事务提交后发布且不含私密字段；`pending_review` 可被协调员推入 `open_triage` 并留审计 | 初审「批准」在 API 清单中无独立端点（Q-NEW-01），暂复用 API-02，标 `[待确认]` |
| T-09 | `FingerprintService` v1 生成指纹 | FingerprintService | PRD:FR-02; SD:FingerprintService; SD:`TriageFingerprint`; SD:DEP-01; SD:EVT-02 | T-08, T-06 | P0 | 2.5 | 基于 `normalizedTitle`/`componentHint`/描述片段生成 `TriageFingerprint` 并回写 `HelpRequest.fingerprintId`；生成失败不阻断创建，可异步重试；`FingerprintGenerated` 异步发布；指纹只读，不参与任何状态变更 | 相似度算法与阈值属 RISK-01 范畴，v1 只产出打分与候选，不设自动动作 |
| T-10 | 重复候选展示与保守阈值 | FingerprintService / candidate-policy | PRD:FR-02; PRD:BC-02; PRD:RISK-01; SD:DEP-03; SD:TEST-02 | T-09 | P0 | 2 | 同组件高相似输出候选列表；跨组件相似只标「疑似重复」，不可作为合并预选；阈值可配置且默认保守；候选生成不写状态、不发合并/关闭事件 | 默认阈值需 M-02 观测后调优（T-34）；本期按配置项发布，不允许硬编码 |
| T-11 | 历史请求指纹懒生成 | FingerprintService / lazy-backfill | SD:MIG-02; PRD:§9 运营规则「历史请求可懒生成」 | T-09 | P1 | 1 | 协调员打开无指纹历史请求时生成一次并缓存；不提供批量回填作业；重复打开幂等且不重复生成；生成受频控保护 | 触发入口在 T-12/T-13 的详情打开动作上，属软依赖；历史存量未知，需限流避免打开风暴；是否长期保留该策略待 M-02 数据支撑 |

### 2.3 阶段 C：协调员队列视图（MVP-2）

| Task ID | Title | Module/Area | Source Links | Depends On | Priority | Estimate | Acceptance Criteria | Risk/Open Question |
|---|---|---|---|---|---|---|---|---|
| T-12 | `GET /triage/queues` 与五个 bucket | TriageQueue | PRD:FR-08; PRD:NFR-01; SD:API-07; SD:TriageQueue; SD:DEP-02; SD:DEP-03; SD:OBS-02; SD:TEST-08 | T-08, T-10 | P0 | 2.5 | 返回新请求/待补充/疑似重复/超时/待归档五个 bucket；筛选条件与分页结果稳定可复现；bucket 口径与时间区配置一致；本地基准 P95 < 900ms（不含后台刷新） | 「超时」「待归档」bucket 在 T-22/T-23/T-28 完成前返回空结构并带 `stale` 标记，不伪造数据 |
| T-13 | 视图后台刷新与「刷新中」状态 | TriageQueue / async-refresh | PRD:NFR-01; PRD:FR-08; SD:EVT-02; SD:OBS-02; SD:TEST-08 | T-12 | P0 | 1.5 | 首屏不依赖指纹计算即可返回；指纹到达后局部刷新候选区并显示刷新中/已刷新状态；后台刷新不计入 900ms 阻塞口径；承压时降级为「稍后重试」而非阻塞 | 刷新触发方式（打开即算/定时）文档未定，按「打开触发 + 事件驱动」实现并留配置开关 |
| T-14 | `PATCH /requests/{id}/triage` | TriageQueue / triage-edit | PRD:FR-08; PRD:FLOW-01; SD:API-02; SD:NFR-03（经 T-03） | T-12, T-02 | P0 | 1.5 | 可更新组件、优先级、重复项判断和公开备注；每次变更写审计（不含私密字段）；非法字段或越权角色返回稳定错误；`pending_review → open_triage` 迁移走同一入口 | 该入口同时承担初审批准（Q-NEW-01），语义需产品确认，标 `[待确认]` |

### 2.4 阶段 D：人工合并与撤销（MVP-3）

| Task ID | Title | Module/Area | Source Links | Depends On | Priority | Estimate | Acceptance Criteria | Risk/Open Question |
|---|---|---|---|---|---|---|---|---|
| T-15 | `MergeAuditLog` 与 `POST /requests/{id}/merge` | MergeAuditLog | PRD:FR-03; PRD:FLOW-02; PRD:NFR-03; PRD:RISK-01; SD:API-04; SD:`MergeAuditEntry`; SD:EVT-04; SD:DEP-08; SD:ERR-01; SD:TEST-03 | T-14, T-04 | P0 | 2.5 | 合并必须提供人工确认原因并落 `MergeAuditEntry`；写审计成功后发 `RequestMerged`；源请求置 `merged` 且保留来源、备注、订阅关系依据；目标请求已归档时返回可恢复错误并提示先 reopen（ERR-01）；无原因调用被拒绝 | 误合并风险由 T-17 撤销能力兜底；审计字段严禁扩展（CONFLICT-01） |
| T-16 | `SubscriptionMover` 订阅迁移 | SubscriptionMover | PRD:FR-03; PRD:FLOW-02; PRD:BC-06; PRD:OQ-03; SD:DEP-09; SD:EVT-04 | T-15 | P0 | 1.5 | 消费 `RequestMerged` 完成订阅迁移并记录迁移依据；迁移失败不回滚合并，但产出可重试任务；通知历史保留在原请求上可追溯 | OQ-03（撤销后如何拆分）未定，本任务只保证「可拆分依据」字段完整，不实现拆分策略 |
| T-17 | 合并撤销 `POST /requests/{id}/merge-undo` | MergeUndoPolicy | PRD:FR-03; PRD:RISK-01; SD:API-05; SD:MergeUndoPolicy; SD:DEP-10; SD:ERR-05; SD:TEST-03 | T-15, T-16 | P0 | 2 | 只能撤销最近一次合并且保留完整审计链；撤销后源请求回到合并前状态；订阅迁移状态不完整时生成人工修复任务而非删除审计（ERR-05）；撤销不产生新的通知风暴（受 T-20 约束） | 撤销后的订阅/通知历史拆分属 OQ-03，标 `[待确认]`，实现止于「标记待人工修复」 |

### 2.5 阶段 E：分派与通知节流（MVP-4，MVP 收口）

| Task ID | Title | Module/Area | Source Links | Depends On | Priority | Estimate | Acceptance Criteria | Risk/Open Question |
|---|---|---|---|---|---|---|---|---|
| T-18 | `AssignmentRouter` 与 `POST /requests/{id}/assign` | AssignmentRouter, ManualMappingQueue | PRD:FR-04; PRD:FR-07; PRD:BC-05; PRD:RISK-03; SD:API-03; SD:`AssignmentRecord`; SD:DEP-04; SD:DEP-15; SD:ERR-03; SD:OBS-06; SD:TEST-04 | T-05 | P0 | 2.5 | 按 `componentKey` 与 `QueueMapping` 分派并写 `assignmentId`、`AssignmentRecord`；`componentKey` 缺失且旧标签不可映射时拒绝自动分派并置 `needs_manual_mapping`（ERR-03/BC-05）；映射配置变更不影响已分派请求；人工映射队列条目可查询、不静默丢弃 | 别名冲突处理依赖 T-05 的人工清单；冲突未清空时该组件持续进入人工队列属预期行为 |
| T-19 | `RequestAssigned` 发布与分派记录完善 | AssignmentRouter / event-emit | PRD:FR-04; PRD:FLOW-03; SD:EVT-03; SD:DEP-05; SD:DEP-07; SD:`AssignmentRecord` | T-18, T-04 | P0 | 1.5 | 分派记录落库成功后发布 `RequestAssigned`（含 `assignmentId`、`maintainerQueue`，不含私密字段）；事件重复发布不产生重复分派；`firstMaintainerUpdateAt` 字段可被后续维护者操作回填 | 无维护者更新时该字段为空，T-23 必须按「空即未更新」处理 |
| T-20 | `NotificationLimiter` 节流预算 | NotificationLimiter | PRD:NFR-02; PRD:RISK-02; SD:`NotificationBudget`; SD:EVT-08; SD:DEP-06; SD:DEP-12; SD:OBS-05; SD:TEST-05 | T-04 | P0 | 3 | 预算按 `requestId + recipientBucket + kind` 三维计算，24h 同类 ≤2 次；超限返回 suppressed 并发布 `NotificationSuppressed`；预算只影响通知不改变核心状态；窗口与计数可查询便于对账 | RISK-02：只按请求维度实现即视为未完成；收件人 bucket 划分口径需与运营确认（Q-NEW-02） |
| T-21 | 站内通知与邮件占位事件投递 | NotificationLimiter / delivery | PRD:FR-04; PRD:NFR-02; SD:ERR-02; SD:EVT-03; SD:DEP-06 | T-20, T-19 | P0 | 1.5 | 站内通知写入用户可见列表；邮件仅生成占位 intent（无真实发送）；通知失败不回滚分派/合并，写入可重试 intent（ERR-02）；同一 intent 重试不重复触达 | 邮件占位与真实发送的边界须在代码层硬隔离，禁止引入外部 SMTP/API |
| T-22 | 48h 无人首响升级提醒 | TimeoutMonitor / first-response | PRD:FR-09; PRD:FLOW-03; PRD:NFR-02; PRD:OBS-03; PRD:CONFLICT-02; PRD:OQ-04; SD:EVT-07; SD:DEP-07; SD:DEP-12; SD:TEST-06 | T-19, T-20 | P0 | 2 | 以「协调员首次公开响应」为 48h 起算与判定口径，与维护者首更严格区分（OBS-03）；到期创建 `EscalationReminderCreated` 提醒，不重新分派；提醒自身受 T-20 节流；规则可独立开关与单独观测 | 提醒处理归属未定（OQ-04），只产出信号与展示，不写归属人，标 `[待确认]` |
| T-23 | 72h 已分派无维护者更新监控与维护窗口延后 | TimeoutMonitor / stale-assignment | PRD:M-03; PRD:BC-03; PRD:OBS-04; PRD:CONFLICT-02; SD:DEP-07; SD:DEP-14; SD:TEST-06 | T-19, T-22 | P0 | 2 | 独立于 48h 规则实现，进入「待关注」列表而非升级提醒；维护窗口内到期提醒延后执行且不打违规标记（BC-03）；指标按窗口内外分 tag 统计；两条规则的判定口径在配置与文档中互不复用 | CONFLICT-02 的高发点：任何把两条规则合并为一条的实现都不满足验收 |
| T-24 | MVP 集成验收与端到端冒烟 | QA / release-gate | PRD:FR-01..FR-08; SD:TEST-01..TEST-06; SD:§7 DEP-01..DEP-12 | T-12, T-15, T-21, T-23 | P0 | 1.5 | 跑通「创建（匿名/非匿名）→ 指纹候选 → 队列可见 → 合并/撤销 → 分派 → 节流通知 → 48h 提醒」主线；匿名请求在维护者视图与导出中无联系方式；P95 基准达标；失败用例登记为遗留缺陷而非降级验收 | 端到端依赖固定样例数据；不得引入真实账号或外部服务 |

MVP（阶段 A–E）合计：约 44 人日，任务 24 个。

### 2.6 阶段 F：状态闭环与归档（第二阶段，P1）

| Task ID | Title | Module/Area | Source Links | Depends On | Priority | Estimate | Acceptance Criteria | Risk/Open Question |
|---|---|---|---|---|---|---|---|---|
| T-25 | `needs_info` 与成员补充信息提示 | TriageQueue / needs-info | PRD:FR-05; PRD:FLOW-04; PRD:OQ-01; PRD:AMBIG-01; SD:EVT-05; SD:DEP-07 | T-14, T-21 | P1 | 1.5 | 维护者可置 `needs_info` 并生成面向成员的提示；成员补充后回到 `assigned`（§6 迁移）；发布 `RequestNeedsInfo`；进入该状态的时长被记录以便后续策略评估 | AMBIG-01/OQ-01「5 天后归属」未定：本期只记录时长与指标，不做自动流转，标 `[有条件]` |
| T-26 | 解决动作与解决来源区分 | TriageQueue / resolution | PRD:FR-06; PRD:M-04; PRD:CONFLICT-03; SD:EVT-06; SD:`ReopenWindow` | T-14 | P1 | 2 | 支持成员确认解决与维护者标记解决两种来源，`RequestResolved` 携带来源字段；两者均进入 `resolved_pending_archive` 并写 `ReopenWindow.resolvedAt`/`reopenUntil`；M-04 口径只统计成员确认，自动归档不计入 | CONFLICT-03：来源字段缺失即无法满足 M-04；不得把两种来源合并为一个布尔 |
| T-27 | 重开窗口与 `POST /requests/{id}/reopen` | ReopenPolicy | PRD:FR-06; PRD:OQ-02; PRD:BC-06; PRD:AMBIG-02; SD:API-06; SD:ERR-04; SD:DEP-13; SD:TEST-07 | T-26, T-02 | P1 | 2 | 窗口内重开把请求迁回 `open_triage`；超过 `reopenUntil` 返回明确错误且不重开归档请求（ERR-04）；`reopenedByRole` 记录操作角色；被合并请求的重开走独立判定分支 | 匿名成员重开需身份校验，策略未定（AMBIG-02/OQ-02），`[阻塞]`：未确认前只开放协调员角色重开 |
| T-28 | `ArchiveWorker` 归档任务 | ArchiveWorker | PRD:FR-06; PRD:M-04; SD:DEP-13; SD:TEST-07; SD:`ReopenWindow` | T-27 | P1 | 2 | 仅在 `reopenUntil` 之后归档；归档前二次校验窗口，避免与重开竞态；归档写审计且不删除历史；同一请求重复执行幂等 | 归档与重开的竞态必须有用例；使用条件更新而非读后写 |
| T-29 | 撤回与已分派撤回意图 | RequestIntake / withdrawal | PRD:FR-10; PRD:BC-04; PRD:OQ-06; SD:§6 `withdrawn` 备注 | T-18, T-02 | P1 | 2 | 未分派请求可撤回并置 `withdrawn`；已分派请求只追加撤回意图，维护者仍可见上下文（BC-04）；撤回不清除审计与订阅关系；协调员可据此决定是否关闭 | OQ-06「撤回但已有方案是否进 `resolved_pending_archive`」未定，`[待确认]`：本期不做自动流转 |

### 2.7 阶段 G：迁移、可观测性与导出（第二阶段）

| Task ID | Title | Module/Area | Source Links | Depends On | Priority | Estimate | Acceptance Criteria | Risk/Open Question |
|---|---|---|---|---|---|---|---|---|
| T-30 | 旧状态迁移与兼容读下线准备 | 数据迁移 / migration | PRD:NFR-04; SD:MIG-03; SD:MIG-01; SD:TEST-07 | T-05, T-27 | P1 | 1.5 | 旧 `closed` 映射为 `archived`；最近 7 天内关闭的请求补写 `reopenUntil`；迁移可重复执行且幂等；产出未映射存量清单供人工处理 | 迁移窗口与 60 天读兼容期需同表管理；回滚方案为「保留原状态列只读快照」，不做原地改写 |
| T-31 | 可观测性埋点与指标口径 | Observability hooks | PRD:M-01..M-04; SD:OBS-01..OBS-06; SD:DEP-14; SD:CONFLICT-02; SD:CONFLICT-03 | T-23, T-26 | P1 | 2.5 | 四个事件计数器按成功发布计数；视图延迟、首响延迟、分派后无更新占比、节流抑制数、人工映射队列规模均可查询；首响与维护者首更使用不同指标名；维护窗口事件带 tag；解决来源可区分统计 | M-02/M-04 需要「误合并撤销数」与「成员确认解决数」两个派生口径，缺一即无法验证目标 |
| T-32 | Markdown 导出摘要 | 导出 / export | PRD:FR-11; PRD:BC-01; PRD:OQ-05; PRD:OS-04; SD:API-08; SD:AMBIG-03; SD:§13 导出范围 | T-12, T-03 | P2 | 1.5 | 导出当前筛选结果的 Markdown，字段限于当前状态与公开备注；不含私密联系方式；不提供 CSV/BI 或外部同步；导出内容与视图筛选一致可复现 | AMBIG-03/OQ-05：是否包含审计时间线未定，`[待确认]`：本期不含，结构上预留段落位 |

### 2.8 阶段 H：后续增强（可在 MVP 数据支撑后启动）

| Task ID | Title | Module/Area | Source Links | Depends On | Priority | Estimate | Acceptance Criteria | Risk/Open Question |
|---|---|---|---|---|---|---|---|---|
| T-33 | 隐私与契约测试套件收口 | QA / test-suite | SD:TEST-01..TEST-08; PRD:CONFLICT-01; PRD:RISK-01; PRD:RISK-04 | T-24, T-31 | P1 | 2 | TEST-01..08 每条都有对应自动化用例；匿名请求在事件、审计、导出、视图四处均断言无私密字段；跨组件相似标题只提示断言；误合并撤销后审计链完整断言 | 用例数据必须为合成数据，不得包含任何真实联系人信息 |
| T-34 | 指纹策略 v2 与阈值调优 | FingerprintService | PRD:M-02; PRD:RISK-01; SD:TEST-02 | T-10, T-31 | P2 | 3 | 基于 M-02 观测调整归一化与阈值，误合并率 <3%；阈值变更可灰度并可回退；跨组件仍只提示 | 阈值调优需真实运营数据，离线环境下只能以样例集验证方法而非效果 |
| T-35 | 协调员视图性能优化 | TriageQueue | PRD:NFR-01; SD:OBS-02; PRD:FR-08 | T-12, T-31 | P2 | 2 | P95 在目标数据集下稳定 <900ms；bucket 查询索引命中；后台刷新不影响首屏 | 依赖 T-12 的基准数据集；无基准则不做优化 |
| T-36 | 导出审计时间线（视决策） | 导出 / export-audit | PRD:OQ-05; SD:AMBIG-03; SD:API-08 | T-32, G-05 | P2 | 1.5 | 仅在 G-05 确认后实施；时间线需 redaction 通过；不含私密联系方式 | `[待确认]` 门控任务，未确认前不排期 |

---

## 3. Dependency and Sequencing Notes

### 3.1 硬依赖（不满足则无法验收）

| 序号 | 硬依赖 | 依据 | 后果 |
|---|---|---|---|
| H-1 | T-07/T-08（请求创建与初始状态）→ T-09（指纹） | DEP-01 | 无稳定 `HelpRequest` 字段则指纹无输入 |
| H-2 | T-08 → T-12（队列） | DEP-02 | 队列 bucket 依赖初始状态与字段校验 |
| H-3 | T-10（候选）→ T-12（疑似重复 bucket） | DEP-03 | 缺失时候选区只能空置（T-12 允许降级） |
| H-4 | T-05（映射配置与别名）→ T-18（分派） | DEP-04, DEP-15 | 无 `componentKey` 映射即无法分派，且必然误分派 |
| H-5 | T-18（写分派记录）→ T-19（发 `RequestAssigned`） | DEP-05 | 先发事件后落库会产生幽灵分派 |
| H-6 | T-20（节流）→ T-21（投递）与 T-22（升级提醒） | DEP-06, DEP-12 | 绕过节流直接投递即违反 NFR-02 |
| H-7 | T-19 → T-23（72h 无更新） | DEP-07 | 未分派请求无 72h 口径 |
| H-8 | T-15（写审计）→ 发 `RequestMerged` → T-16（订阅迁移） | DEP-08, DEP-09 | 先发事件会导致订阅迁移读到不存在的合并 |
| H-9 | T-15 → T-17（撤销） | DEP-10 | 撤销必须能追踪原合并关系 |
| H-10 | T-27（重开策略）→ T-28（归档） | DEP-13 | 窗口判定缺失会造成误归档 |
| H-11 | T-26（`ReopenWindow` 写入）→ T-27 | SD:`ReopenWindow` | 无 `resolvedAt`/`reopenUntil` 无法判定窗口 |
| H-12 | T-03（隐私投影）→ T-07/T-15/T-32 | CONFLICT-01, BC-01 | 后补隐私约束会返工全部出口 |

### 3.2 建议顺序（可并行，但顺序影响返工）

- **视图先行、指纹增强后置**：PRD §9 记录协调员希望先上线可见队列。因此 T-12 可在 T-10 仅具备「空候选 + 已生成指纹」时先行验收，T-10 的阈值打磨与 T-34 后置。代价是首版疑似重复 bucket 命中率低，需在发布说明中标注。
- **节流与分派必须同期**：PRD §9 记录维护者要求「通知节流与分派一起上线」。这不是纯技术依赖，而是发布约束——T-18/T-19 与 T-20/T-21 应在同一发布列车；若强行拆分，则分派功能必须默认关闭通知投递，否则活动周会产生提醒风暴（RISK-02）。
- **T-03 尽量前置**：虽然后续任务可先写功能，但隐私投影后补需要改动所有出口（事件、审计、视图、导出），建议与 T-01 同期完成。
- **T-06 可空跑**：组件词表缺失时指纹可用标题+描述降级生成，故 T-06 可与 T-07/T-08 并行，但必须在 T-09 验收前完成。
- **T-11 跟在 T-12 之后排期**：懒生成逻辑本身只依赖 T-09，但触发点是协调员在视图里打开请求，故实际排期放在 T-12/T-13 之后，不阻塞队列视图验收。
- **T-13 与 T-12 同期交付**：NFR-01 要求「不要求每次打开页面同步完成指纹」，若先交付同步版本，等于把 900ms 预算花在指纹计算上。

### 3.3 并行轨道划分

| 轨道 | 任务 | 说明 |
|---|---|---|
| 轨道 1：核心请求流 | T-01, T-02, T-03, T-07, T-08, T-09, T-10, T-12, T-13, T-14 | 关键路径主干 |
| 轨道 2：配置与分派 | T-05, T-06, T-18, T-19 | 与轨道 1 在 T-18 汇合，可提前启动 |
| 轨道 3：合并与审计 | T-04, T-15, T-16, T-17 | 依赖 T-14 与事件契约 |
| 轨道 4：通知与监控 | T-20, T-21, T-22, T-23 | 必须等 T-19，且与轨道 2 同发布列车 |
| 轨道 5：闭环与治理 | T-25..T-33 | 第二阶段，可并行但依赖轨道 1–4 的字段 |

### 3.4 关键路径

`T-01 → T-03 → T-07 → T-08 → T-09 → T-10 → T-12 → T-14 → T-15 → T-18 → T-19 → T-20 → T-22 → T-24`

其中 T-20（节流预算）与 T-18（分派）在关键路径上相邻，是 MVP 收口前最容易挤压的环节，建议预留独立联调窗口。

### 3.5 阶段门（Exit Criteria）

| 阶段 | 退出条件 |
|---|---|
| A | 状态枚举与事件契约冻结；隐私投影函数可复用；任何模块可独立启动测试 |
| B | 匿名/非匿名请求落入正确初始状态；指纹可生成且不阻断创建；旧别名可导入 |
| C | 五 bucket 可返回（缺失数据源时显式 stale）；P95 基准达标；初审入口可用 |
| D | 合并需人工原因；撤销保留审计链；订阅迁移失败有人工修复任务 |
| E | 分派不误入未映射组件；`RequestAssigned` 后通知受节流；48h 与 72h 规则互不混淆；MVP 端到端冒烟通过 |
| F | 7 天窗口与归档竞态用例通过；解决来源可区分；撤回不清审计 |
| G | 观测六项指标可查；导出无隐私泄漏；测试套件覆盖 TEST-01..08 |

---

## 4. Testing / Migration / Observability Coverage

### 4.1 测试覆盖矩阵

| 测试方向 | Anchor | 覆盖任务 | 关键断言 |
|---|---|---|---|
| 创建契约 | TEST-01 | T-07, T-33 | 必填缺失 4xx；匿名落 `pending_review`；`RequestCreated` payload 无私密字段 |
| 重复候选 | TEST-02 | T-10, T-33 | 跨组件相似只提示；阈值可配置；无自动合并副作用 |
| 合并与撤销审计 | TEST-03 | T-15, T-16, T-17, T-33 | 合并前后审计链完整；订阅迁移成功/失败两条路径；私密字段被排除 |
| 分派路由 | TEST-04 | T-18, T-33 | `componentKey` 正常；别名命中；无法映射进入 `needs_manual_mapping` 且不自动分派 |
| 通知节流 | TEST-05 | T-20, T-33 | 同请求同类 24h ≤2；同一 recipient bucket 跨请求也受限；suppressed 不影响状态 |
| 超时监控 | TEST-06 | T-22, T-23, T-33 | 48h 首响与 72h 无更新分别触发；维护窗口延后；两条规则不共用判定函数 |
| 重开/归档 | TEST-07 | T-27, T-28, T-30, T-33 | 窗口内重开成功；窗口外拒绝；窗口后归档；旧 `closed` 迁移可回滚 |
| 协调员视图 | TEST-08 | T-12, T-13, T-33 | bucket 归属正确；刷新中状态可见；P95 口径不含后台刷新 |

补充门禁用例（只在决策落地后补齐）：5 天后 `needs_info` 流转、匿名重开身份校验、被合并请求重开分支。当前以「不实现自动流转 + 断言不发生自动流转」代替，确保未决策部分不会静默上线。

### 4.2 迁移覆盖

| Anchor | 迁移内容 | 任务 | 步骤要点 | 回滚/兜底 |
|---|---|---|---|---|
| MIG-01 | `legacy_label` 读 60 天、写只用 `componentKey` | T-05, T-30 | 读写路径分离；读取带窗口配置；写入拒绝 `legacy_label` | 关闭读取开关即可回到纯新字段；旧字段保留只读 |
| MIG-02 | 历史无指纹不批量回填 | T-11 | 懒生成 + 缓存 + 频控 | 关闭懒生成不影响请求可用性 |
| MIG-03 | `closed` → `archived`，7 天内补 `reopenUntil` | T-30 | 幂等脚本；产出未映射清单 | 保留原状态快照列，脚本可重跑 |
| MIG-04 | 队列别名导入 `legacyLabelAliases`，冲突入人工清单 | T-05 | 导入前做冲突检测；冲突不覆盖 | 冲突条目全部进 `needs_manual_mapping`，宁可人工也不猜 |

迁移共同约束：所有迁移不得静默丢弃数据；无法判定的记录一律进入人工队列并计入 OBS-06。

### 4.3 可观测性覆盖

| Anchor | 指标 | 任务 | 口径要求 |
|---|---|---|---|
| OBS-01 | 四事件计数器 | T-31 | 按「成功发布」计数，重试不重复计数 |
| OBS-02 | 协调员视图延迟 | T-12, T-13, T-35 | P95 <900ms；后台刷新单独计时不计入阻塞 |
| OBS-03 | 首响延迟 | T-22, T-31 | 以协调员首次公开响应为准，与维护者首更分列 |
| OBS-04 | 分派后无更新占比 | T-23, T-31 | 维护窗口事件单独 tag，避免污染 M-03 |
| OBS-05 | 通知抑制数 | T-20, T-31 | 按 `requestId + recipientBucket + kind` 汇总 |
| OBS-06 | 人工映射队列规模 | T-18, T-31 | 进入即计数，不允许静默丢弃 |

指标与目标映射：M-01←OBS-03、M-02←候选生成数 + 撤销合并数、M-03←OBS-04、M-04←解决来源为 `member_confirmed` 的计数。

---

## 5. Risks, Open Questions, and Non-goals

### 5.1 风险台账

| Anchor | 风险 | 影响面 | 缓解任务 | 残留风险 |
|---|---|---|---|---|
| RISK-01 | 重复提示过激导致误合并 | T-10, T-15, T-17 | 保守默认阈值 + 人工原因必填 + 可撤销 + T-34 调优 | 阈值调优缺真实数据，首版可能偏低命中 |
| RISK-02 | 节流只按请求维度，压不住同一维护者 | T-20, T-21 | 三维预算（请求 + recipient bucket + kind） | bucket 划分口径待运营确认（Q-NEW-02） |
| RISK-03 | 旧标签迁移不完整影响映射 | T-05, T-18, T-30 | 无法映射进人工队列、不自动分派、OBS-06 监控 | 存量别名规模未知，人工队列可能积压 |
| RISK-04 | 审计字段过多暴露匿名提交者隐私 | T-03, T-33 | 字段白名单 + redaction 校验 + 四处出口断言 | 后续新增字段需持续评审，易回退 |

### 5.2 开放问题与冲突处理

| Anchor | 问题 | 处理方式 | 状态 |
|---|---|---|---|
| OQ-01 / AMBIG-01 | `needs_info` 超 5 天：提醒成员 / 退回协调员 / 转低优先级 | 只记录停留时长与指标，不做自动流转；策略确认后再加 | **阻塞（策略层）**，功能层 `[有条件]` |
| OQ-02 / AMBIG-02 | 匿名请求是否允许成员侧重开、如何验证提交者 | 不实现身份校验假设；仅开放协调员重开 | **阻塞** |
| OQ-03 / BC-06 | 误合并撤销后订阅与通知历史如何拆分；被合并请求重开如何处理 | 保留可拆分依据字段，撤销后标记人工修复 | **待确认** |
| OQ-04 | 48h 升级提醒由协调员还是队列负责人处理 | 只产出提醒信号与展示，不写归属人 | **待确认** |
| OQ-05 / AMBIG-03 | 导出是否含审计时间线 | 先做状态摘要，预留段落位，T-36 门控 | **待确认** |
| OQ-06 | 撤回但维护者已给方案，是否进 `resolved_pending_archive` | 不自动流转，保留协调员手动处置 | **待确认** |
| CONFLICT-01 | 匿名可提交 + 全量审计 vs 不暴露联系方式 | T-03 最小字段 + T-33 四处出口断言；禁止扩字段 | 已按最小字段收敛 |
| CONFLICT-02 | 48h 首响 vs 72h 已分派无更新 | 拆成两条规则、两个指标、两个开关 | 已在 T-22/T-23 分离 |
| CONFLICT-03 | 成员确认解决 vs 维护者标记解决 | 引入解决来源字段，M-04 只认成员确认 | 已在 T-26 处理 |

拆解过程中新发现、文档未给出答案的问题（不擅自补全，交由产品确认）：

| ID | 问题 | 当前处理 |
|---|---|---|
| Q-NEW-01 | 状态流要求 `pending_review → open_triage` 的「协调员批准」，但 API-01..08 无对应端点 | 暂由 API-02（T-14）承担，标 `[待确认]` |
| Q-NEW-02 | NFR-02 的 `recipientBucket` 划分口径（按角色/按成员/按队列）未定义 | T-20 先以「角色 + 队列」两维实现，配置化可替换 |
| Q-NEW-03 | 重开后 `reopenUntil` 是否重置、是否允许二次归档窗口 | T-27 按「重开即清空窗口、再次解决时重建」实现并写用例，标 `[待确认]` |
| Q-NEW-04 | NFR-01 的 900ms 是否同样约束导出接口（API-08） | 视为仅约束协调员视图，导出单独设定较长超时并在 T-32 记录 |

### 5.3 门控决策清单（不进入开发排期）

| Gate | 触发条件 | 决策问题 | 影响任务 | 默认占位行为 |
|---|---|---|---|---|
| G-01 | T-25 上线后观察到 5 天停留数据 | `needs_info` 超期归属 | T-25, T-31 | 仅统计，不自动流转 |
| G-02 | 需要开放成员侧重开 | 匿名重开身份校验方案 | T-27 | 仅协调员可重开 |
| G-03 | 出现误合并撤销 | 订阅/通知历史拆分、被合并请求重开策略 | T-16, T-17, T-27 | 标记人工修复，不自动拆分 |
| G-04 | 48h 提醒上线后 | 提醒处理归属人 | T-22 | 只发信号，不指派 |
| G-05 | 导出需求变更 | 是否含审计时间线 | T-32, T-36 | 仅状态与公开备注 |
| G-06 | 撤回与已解决并发场景 | 撤回后是否直接进入待归档 | T-29 | 保持人工处置 |

### 5.4 Non-goals / Exclusions（不拆为实施任务）

| Anchor | 排除内容 | 说明 |
|---|---|---|
| OS-01 | 移动端原生推送、设备 token 管理、`MobilePushGateway` | 仅站内通知 + 邮件占位 intent；设计中出现的 `MobilePushGateway` 不落地 |
| OS-02 | 付费 SLA 面板、计费、合同状态、SLA 驱动排序 | 不进入队列排序逻辑 |
| OS-03 | 多租户、跨组织隔离、企业审计导出 | 只支持单社区空间；角色模型止于 ROLE-01、ROLE-02、ROLE-03、ROLE-04 |
| OS-04 | CSV / BI 管道、数据仓库同步 | 导出仅 Markdown 当前筛选结果 |
| SD §13 | `RealtimeWallboard` 实时大屏 | 只做协调员视图 + 后台刷新，不做实时大屏 |
| SD §13 | 真实邮件/短信/CRM/工单系统集成 | 外部触达一律建模为内部事件或占位任务 |
| PRD §12 | 自动化重复合并、自动关闭 | 设计明确只提示，人工确认后合并 |

---

## 6. Optional Mermaid Text

以下均为纯文本 code fence，仅作阅读辅助，不生成图片。

依赖与阶段顺序：

```mermaid
flowchart TD
    subgraph A["阶段 A 地基"]
        T01["T-01 领域模型"]
        T02["T-02 状态机"]
        T03["T-03 隐私与审计基线"]
        T04["T-04 事件契约"]
    end
    subgraph B["阶段 B 进入与指纹"]
        T05["T-05 QueueMapping 与别名"]
        T06["T-06 ComponentProfile"]
        T07["T-07 POST /requests"]
        T08["T-08 匿名分流"]
        T09["T-09 指纹 v1"]
        T10["T-10 候选与阈值"]
    end
    subgraph C["阶段 C 队列视图"]
        T12["T-12 GET /triage/queues"]
        T13["T-13 后台刷新"]
        T14["T-14 PATCH triage"]
    end
    subgraph D["阶段 D 合并"]
        T15["T-15 merge + 审计"]
        T16["T-16 SubscriptionMover"]
        T17["T-17 merge-undo"]
    end
    subgraph E["阶段 E 分派与节流"]
        T18["T-18 AssignmentRouter"]
        T19["T-19 RequestAssigned"]
        T20["T-20 NotificationLimiter"]
        T21["T-21 通知投递"]
        T22["T-22 48h 首响"]
        T23["T-23 72h 无更新"]
    end
    T01 --> T02
    T01 --> T03
    T01 --> T04
    T03 --> T07
    T01 --> T05
    T05 --> T18
    T06 --> T09
    T07 --> T08
    T04 --> T08
    T08 --> T09
    T09 --> T10
    T08 --> T12
    T10 --> T12
    T12 --> T13
    T12 --> T14
    T14 --> T15
    T04 --> T15
    T15 --> T16
    T15 --> T17
    T18 --> T19
    T04 --> T19
    T04 --> T20
    T20 --> T21
    T19 --> T21
    T19 --> T22
    T20 --> T22
    T19 --> T23
    T22 --> T23
```

分派到通知的时序（节流拦截位置）：

```mermaid
sequenceDiagram
    participant C as 协调员
    participant R as AssignmentRouter
    participant A as AssignmentRecord
    participant N as NotificationLimiter
    participant D as 通知投递(站内/邮件占位)
    participant T as TimeoutMonitor
    C->>R: POST /requests/{id}/assign
    R->>R: 校验 componentKey 与 QueueMapping
    alt 无法映射
        R-->>C: 拒绝自动分派，置 needs_manual_mapping
    else 映射成功
        R->>A: 写入 assignmentId 与 assignedAt
        R->>N: 发布 RequestAssigned
        N->>N: 预算检查 requestId + recipientBucket + kind
        alt 未超 24h 上限
            N->>D: 投递站内通知与邮件占位 intent
        else 超限
            N->>N: 发布 NotificationSuppressed
        end
        R->>T: 启动 48h 首响与 72h 无更新计时
    end
```

阶段与门控关系：

```mermaid
flowchart LR
    M0["MVP-0 地基"] --> M1["MVP-1 进入与指纹"]
    M1 --> M2["MVP-2 队列视图"]
    M2 --> M3["MVP-3 合并撤销"]
    M3 --> M4["MVP-4 分派与节流"]
    M4 -->|分派与节流同发布列车| G["阶段 F 状态闭环"]
    G --> H["阶段 G 迁移观测导出"]
    H --> I["阶段 H 增强"]
    P["门控 G-01..G-06"] -.->|决策后解锁| G
    P -.->|决策后解锁| I
```

---

### 附：任务量汇总

| 阶段 | 任务数 | 估算人日 | 关键交付 |
|---|---:|---:|---|
| A 地基 | 4 | 7 | 模型、状态机、隐私基线、事件契约 |
| B 进入与指纹 | 7 | 11.5 | 创建、匿名分流、指纹与候选、懒生成 |
| C 队列视图 | 3 | 5.5 | 五 bucket、后台刷新、triage 编辑 |
| D 合并撤销 | 3 | 6 | 合并审计、订阅迁移、撤销 |
| E 分派与节流 | 7 | 14 | 分派、通知节流、48h/72h 监控、MVP 冒烟 |
| MVP 小计 | 24 | 44 | — |
| F 状态闭环 | 5 | 9.5 | needs_info、解决来源、重开展开、归档、撤回 |
| G 迁移观测导出 | 3 | 5.5 | 旧状态迁移、六项指标、Markdown 导出 |
| H 增强 | 4 | 8.5 | 测试收口、指纹 v2、性能、审计时间线（门控） |

估算不含评审与联调；T-24、T-33 已包含各自的集成/回归缓冲。
