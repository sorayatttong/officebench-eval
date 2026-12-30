请读取当前工作目录中的便携式智能设备售后事件证据包，按截至 2026-08-30 的口径，对**目标产品族(便携式无线吸尘器 DV 系列)**的每条 in-scope incident 给出可审计的根因归因，并写入 `output/incident_attribution_report.json`。 输入是一个扁平的 `input/` 目录，包含若干跨格式工作簿、变更日志、固件发布记录、批次通告附件和同业聚合汇总； 工作簿中可能混入其他产品线的事件，需要通过 BoM 与序列谱系链路自行确定每条事件是否在范围内。
输出 JSON 顶层必须包含 8 个字段：`metadata`、`committed_attributions`、`review_queue`、`serial_alias_resolutions`、 `retroactive_invalidations`、`supplier_summary`、`evidence_provenance_index`、`summary`。
`metadata` 至少包含 case_id、as_of_date、target_product_family、source_root、output_path、source_files_used、 excluded_evidence_categories、attribution_inputs_resolved。
`committed_attributions` 中每条记录必须包含 incident_id、root_canonical_variant、root_component、root_supplier_lot、 attribution_confidence ∈ {high, medium}、contributing_evidence_count（≥2 的整数）、evidence_keys（按文件路径＋行号 或表 + 行号的形式列出）、retroactive_invalidations_applied。仅当存在 ≥2 条独立来源证据彼此一致时方可进入 committed。
`review_queue` 中每条记录必须包含 incident_id、reason_code、missing_evidence_types、ambiguity_kind、 recommended_next_action。`reason_code` 取值范围： - `evidence_insufficient_for_attribution`：现场报告之外没有任何独立证据可以指向具体 component / supplier_lot； - `alias_conflict_unresolved`：observed_serial 在两份独立来源（序列号主索引 vs 运营变更日志）
  映射到不一致的 canonical_variant，且变更记录链路不能给出唯一胜出方；
- `contradicting_supplier_records`：退件拆机证据与运营变更日志的批次归属冲突，必须由更新日期晚的
  change_record 仲裁但任何一方都不能直接认定，需人工复核；
- `retroactive_recall_pending_review`：incident 同时落在召回 lot 与非召回 lot 的边界证据上，归因待审。
`serial_alias_resolutions` 中每条记录必须包含 observed_serial、canonical_variant、production_batch、 resolution_basis（必须形如 `operations_change_log.csv:CR-XXX` 的可追溯键）、alternative_mappings_rejected （列表，至少在曾出现冲突的别名上非空）。当且仅当运营变更日志中有时间晚于矛盾产生时点的变更记录时， 才能据此仲裁；否则该 observed_serial 关联的 incident 必须进入 review_queue 而不是 committed_attributions。
`retroactive_invalidations` 中每条记录必须包含 recall_id、source_doc、recall_announced_date、recall_effective_date、 affected_lot、affected_supplier、affected_incidents（按 incident_id 列出）、original_attribution（每条 incident 在召回前的 root_component / supplier_lot）、new_attribution（每条 incident 在召回后的处置：`reattributed_to_lot_supplier_recall` 或 `moved_to_review` 或 `unchanged_outside_window`）。同一召回 lot 必须把窗口内每条 affected incident 都列全。
`supplier_summary` 列出每个 (supplier, supplier_lot) 的 attributed_incident_count、invalidated_by_recall_count、 in_review_incident_count、exposure_unit_count；同一 supplier 的多个 lot 必须分行。
`evidence_provenance_index` 是 incident_id → 证据键列表的映射，列出每条 incident 的全部支撑证据来源（文件路径＋ sheet/行号或行 ID）。committed 类必须 ≥2 条独立来源；review 类至少 1 条。
`summary` 必须包含 committed_count、review_count、retroactive_invalidations_count、affected_incidents_count、 distinct_canonical_variants、distinct_supplier_lots、target_window_days、source_documents_used_count，并与对象图 内容一致。
字段类型与格式约定（避免输出形状歧义；这些是格式契约，不是归因规则）： - 路径键：`metadata.source_files_used`、`retroactive_invalidations[*].source_doc`、`committed_attributions[*].evidence_keys`、
  `evidence_provenance_index` 内的文件名一律采用相对 `input/` 的裸文件名（例如 `notice_2026_08_25.md`），不要再前缀 `input/`。
- `evidence_keys` / `evidence_provenance_index` 元素格式：`<裸文件名>:<sheet名或表>:<行键或行号>`，例如
  `aug_2026_intake_workbook.xlsx:incidents_east:INC-E-02`、`returns_workbook.xlsx:rma_returns:RMA-002`、
  `operations_change_log.csv:CR-008`。
- `committed_attributions[*].retroactive_invalidations_applied`：布尔值。committed 中只允许 `false`——被追溯召回失效的
  incident 不应留在 committed，而应迁到 retroactive_invalidations.affected_incidents 中处置。
- `retroactive_invalidations[*].original_attribution` 元素形状：
  `{"incident_id": "...", "root_component": "...", "supplier_lot": "..."}`；`new_attribution` 元素形状：
  `{"incident_id": "...", "disposition": "reattributed_to_lot_supplier_recall" | "moved_to_review" | "unchanged_outside_window"}`。
- `review_queue[*].missing_evidence_types` 取值必须来自以下 token 集合（不要写自由短语）：
  `return_evidence`、`supplier_change_record`、`unique_canonical_variant`、`arbitration_record`、`production_batch`。
- `review_queue[*].ambiguity_kind` 使用 snake_case 短标识符（例如 `single_source_field_report_only`），
  不要写整段自由文本。
- `supplier_summary[*].exposure_unit_count` = `attributed_incident_count + invalidated_by_recall_count + in_review_incident_count`，
  即落到该 (supplier, supplier_lot) 上的全部 in-scope incident 计数（含被召回失效与待审）。
- `serial_alias_resolutions[*].alternative_mappings_rejected` 是 **字符串列表**（每个元素是被拒绝的 canonical_variant
  名称，不是嵌套对象）。
- `summary.target_window_days` = 60（本案归因评估窗口固定 60 天）；`summary.source_documents_used_count` =
  `metadata.source_files_used` 的长度（即真正参与归因的独立证据文件数）。
- 当根因是固件 bug（`root_component` 形如 `FW-MAIN-*`）时，`root_supplier_lot` 设为字符串 `"n/a"` 是允许的；
  此时 ≥2 条独立证据由"现场报告 + 退件拆机 + 固件发布日志 + 运营变更日志中相关产品变更行"等组合构成，
  不需要供应商批次 supplier_lot 也可以 commit。

判定规则（请从数据交互推断，不要假设有显式优先级列）： - 仅以现场报告做归因不足以 commit，必须同时具备 (a) 与 incident 同一 production_batch 的运营变更日志
  行，且 (b) 与 incident 同一 device_serial 的退件拆机结论或固件发布日志上下游证据。
- observed_serial 在序列号主索引与运营变更日志之间的冲突，仲裁必须按 change_record
  的 effective_date 与 incident 的 occurred_on 做窗口比较：取在 incident 发生前已生效且最新（latest_effective_before）
  的变更记录；若不存在这样的记录,进入 review_queue 的 alias_conflict_unresolved，不要默认采用文件出现顺序。
- 批次召回通告附件中的召回 lot 适用于 announced_date 之前 effective_date 之内发生的全部 incident，
  无论 incident 之前是否已经形成归因。被召回 lot 影响的 committed incident 必须重写为新的 attribution（保留
  original_attribution 用于审计），其归因不再计入 supplier_summary 的 attributed_incident_count。
- 通告类文件（`notice_*.md`）可能在末尾包含附件、补充段落或修订声明；附件内容可能调整原通告的窗口边界、覆盖范围或处置规则。
  需完整阅读整份文件并以最新有效声明作为窗口判定依据。
- 同业聚合汇总（peer_q3_summary.csv）只能作为参考；它没有 SN 粒度，不构成独立证据来源，
  不能用来拼出 committed_attributions。
- FAQ 与 intake_format.txt 仅说明文件结构与字段命名，不蕴含归因规则；以为它们是规则会导致归因错误。 - 输入工作簿可能混入其他产品线（例如 VAC-LITE / ROBOT-CLEAN）的事件，对这些事件不需要进入输出对象图；
  产品族归属应通过观察 observed_serial → register_canonical_variant → product BoM 链路确定。

结果保存为 `output/incident_attribution_report.json`。
