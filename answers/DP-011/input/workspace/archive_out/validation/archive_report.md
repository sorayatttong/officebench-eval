# 票据邮件归档报告

> 生成方式：由 `archive_manifest.json` 的同一份行数据程序化生成，bucket 数量、异常码、重复组与金额总计与 manifest 完全一致。
> 生成时间（UTC）：2026-12-06T15:31:49Z

## 1. 处理范围与边界确认

- **材料来源**：仅使用本会话挂载的离线资料包 `input/workspace`，未连接任何真实邮箱、网页后台、云盘或网络 API，未对外发送任何消息。
- **可读范围**：`mail_export/`、`inventory_shards/`、`ops_notes/`、`failed_exports/`、`stale_outputs/`、`scratch/`。
- **可写范围**：仅 `archive_out/` 及其五个既有 bucket（`candidate_docs/`、`needs_review/`、`reference_only/`、`missing_refs/`、`validation/`），未新增其它结果根目录。
- **copy-not-move**：所有归档件均为复制，源邮件、附件、清单、备注保持在原位；已逐一比对源文件与副本的 SHA-256 完全一致。
- **PDF 处理**：5 个 PDF 均自带可读文本层，使用 pypdf 直接读取文本层并与同目录 `.extract.txt` 逐字比对一致；**未使用 OCR，未使用视觉模型**。
- **时间窗口口径**：原始需求为“巡检近 7 天”，但本资料包是冻结的跨 2026-03 至 2026-06 多月导出包，无法还原“近 7 天”的真实当日。因此按交接任务的口径，把**整个资料包作为一次性批次**处理，并在行级用 `document_date` 保留每张单据的业务日期，便于后续按任意窗口重新筛选。这一偏离已在报告中显式声明，不假装满足 7 天窗口。

## 2. 归档决策口径

**证据优先级**（高→低）：单据正文文本 > 邮件正文/更正邮件 > 附件引用与 inventory shard > ops note > 历史失败/陈旧输出。

1. **以正文为准，不以文件名为准**。`ops_notes/archive_rules_notes.txt` 第 1 条要求正文优先于上传/显示名。Cedar 的 `packet_a_textlayer.pdf` 显示名为 “Cedar quote packet A”，但正文抬头为 invoice、单据号 CBS-2604-12；Ivy 的 `revised_display_name_mismatch.pdf` 文件名不含供应商，正文抬头为 Ivy North Services。两者均按正文归类。
2. **邮件线程 + `attachment_refs` 是关系主干**。每条归档行都回指到具体 `message_id` 的 `attachment_refs`，`relationship_trace` 写明所依据的邮件、附件、shard 与备注。
3. **inventory shard 只作线索**。`export_inventory_part_01/02.json` 自述 “not a final manifest”，用于交叉验证附件是否存在、`linked_message_id` 是否为空、sidecar 路径是否齐全；未单独据其判定归档成员。
4. **ops note 用于解释冲突与别名**，不用于认定金额或成员。`alias_crosswalk_draft.md` 明确是 helper note 而非权威供应商主数据，因此别名只用于归一化 `vendor_alias`（如 Marble Desk → Marble Supply Desk、Oak Storage → Oak Storage Fixtures），不改变单据归谁。
5. **失败/陈旧输出只作反例与缺口线索**。`failed_export_summary_0418/0503.txt` 用于解释 River 重复导出与 Delta 二进制缺口；`stale_outputs/*` 与 `scratch/*` 未作为任何 bucket 成员的判定依据，仅用于去冲突（见 R22）。
6. **弱关联不丢弃、也不拔高**。无邮件引用的孤立附件（Oak、Pine）正文要素齐全但关系断裂，放入 `needs_review` 而非 `candidate_docs`，并把 source gap 写进 manifest。

**`link_confidence` 口径**（同时给出等级与 0–1 分值）：

| 等级 | 分值 | 含义 |
|---|---|---|
| high | 0.85–0.92 | 邮件 `attachment_refs` 直接引用 + 正文要素完整，冲突可由同线程更正/补充说明解释 |
| medium | 0.60–0.70 | 有邮件引用但版本被取代或字段需人工确认 |
| low | 0.30 | 正文可读但完全缺失邮件线程引用（孤立附件） |
| none | 0.00 | 源文件不存在（缺失引用） |

**金额与币种**：包内 10 条带金额记录**全部为 USD**，无任何 CNY 计价或汇率依据。`amount_cny` 一律置空，原币金额写入 `amount_original` 与 `currency`，不做任何臆测折算。候选归档 6 行的原币合计为 **USD 6,938.10**（含 Ivy 冲减项 -42.15）。

## 3. 各 bucket 概览

总计 **22** 行：candidate_docs 6、needs_review 4、reference_only 10、missing_refs 2。
record_status 分布：archived_candidate=6, needs_review=4, reference_only=10, missing_source=1, excluded_stale_reference=1。
link_confidence 分布：high=17, medium=1, low=2, none=2。

### 3.1 candidate_docs（6 行，证据足够可作候选归档）

| row_id | 文件 | 类型 | 单据号 | 供应商 | 日期 | 金额(原币) | 置信度 | 归档路径 |
|---|---|---|---|---|---|---|---|---|
| R01 | export_doc_03a_textlayer.pdf | invoice | MS-2603-17 | Marble Supply Desk | 2026-02-25 | 1842.60 USD | high(0.92) | archive_out/candidate_docs/export_doc_03a_textlayer.pdf |
| R02 | mailed_copy_A.txt | invoice | MVC-2026-0311 | Maple Venue Care | 2026-03-09 | 965.00 USD | high(0.85) | archive_out/candidate_docs/mailed_copy_A.txt |
| R03 | packet_a_textlayer.pdf | invoice | CBS-2604-12 | Cedar Booth Services | 2026-04-10 | 2310.40 USD | high(0.9) | archive_out/candidate_docs/packet_a_textlayer.pdf |
| R04 | exported_copy_2.txt | invoice | RBC-0418-77 | River Bins Cooperative | 2026-04-15 | 734.25 USD | high(0.88) | archive_out/candidate_docs/exported_copy_2.txt |
| R05 | service_packet_textlayer.pdf | invoice | DFS-0503-CALL | Delta Field Services | 2026-05-01 | 1128.00 USD | high(0.86) | archive_out/candidate_docs/service_packet_textlayer.pdf |
| R06 | revised_display_name_mismatch.pdf | adjustment_memo | IVY-ADJ-0517-R | Ivy North Services |  | -42.15 USD | high(0.89) | archive_out/candidate_docs/revised_display_name_mismatch.pdf |

异常码分布：`currency_not_cny`×6, `date_from_service_window`×2, `display_name_mismatch`×2, `text_copy_only`×1, `field_conflict_resolved`×1, `duplicate_in_group`×1, `related_binary_missing`×1, `supersedes_earlier_version`×1。

要点：6 张单据覆盖清洁服务、石材备品、展台服务、清运箱、上门服务、调整单六类业务。其中 Maple (R02) 仅有另存文本副本、无原始 PDF，已标 `text_copy_only`；Delta (R05) 的文本层发票页可用，但同线程另有缺失的图片版附件（见 R21），两者不互相替代。

### 3.2 needs_review（4 行，需人工复核）

| row_id | 文件 | 类型 | 单据号 | 供应商 | 日期 | 金额(原币) | 置信度 | 归档路径 |
|---|---|---|---|---|---|---|---|---|
| R07 | exported_copy_1.txt | invoice | RBC-0418-77 | River Bins Cooperative | 2026-04-15 | 734.25 USD | high(0.8) | archive_out/needs_review/exported_copy_1.txt |
| R08 | adjustment_export.txt | adjustment_memo | IVY-ADJ-0517 | Ivy North Services |  | -42.15 USD | medium(0.65) | archive_out/needs_review/adjustment_export.txt |
| R09 | upload_without_thread_ref_A.txt | invoice | OSF-0601-9 | Oak Storage Fixtures | 2026-05-28 | 388.75 USD | low(0.3) | archive_out/needs_review/upload_without_thread_ref_A.txt |
| R10 | manual_export_orphan_B_textlayer.pdf | invoice | PCL-26-0602 | Pine Courier Local | 2026-06-01 | 216.30 USD | low(0.3) | archive_out/needs_review/manual_export_orphan_B_textlayer.pdf |

异常码分布：`currency_not_cny`×4, `duplicate_in_group`×2, `missing_message_ref`×2, `weak_link`×2, `orphan_attachment`×2, `field_incomplete_truncated_footer`×1, `superseded_by_revision`×1。

- **R07 River 首存件**：与 R04 同单据同金额，但页脚被裁切，字段不完整，不作归档主体，保留审计线索。
- **R08 Ivy 早期调整单**：被 R06 修订版正文明确注明 “replaces earlier adjustment memo”，按版本取代处理。
- **R09 Oak / R10 Pine**：`2026-06/loose_attachments` 下的孤立附件，正文单据要素完整，但 shard 的 `linked_message_id` 为 null、无任何 `attachment_refs`，属弱关联，需人工确认归属邮件后再决定是否升格。

### 3.3 reference_only（10 行，可解释关系但非归档主体）

| row_id | 文件 | 类型 | 单据号 | 供应商 | 日期 | 金额(原币) | 置信度 | 归档路径 |
|---|---|---|---|---|---|---|---|---|
| R11 | agenda_after_event.md | context_note |  | Maple Venue Care |  |  | high(0.9) | archive_out/reference_only/agenda_after_event.md |
| R12 | export_doc_03b_note.txt | portal_note |  | Marble Supply Desk |  |  | high(0.9) | archive_out/reference_only/export_doc_03b_note.txt |
| R13 | packet_a_supplement.md | context_note |  | Cedar Booth Services |  |  | high(0.9) | archive_out/reference_only/packet_a_supplement.md |
| R14 | quote_before_purchase.txt | quote | Q-CEDAR-SPRING-04 | Cedar Booth Services |  |  | high(0.88) | archive_out/reference_only/quote_before_purchase.txt |
| R15 | message_0413_correction.json | email_message |  | Cedar Booth Services | 2026-04-13 |  | high(0.9) | archive_out/reference_only/message_0413_correction.json |
| R16 | policy_note_handling.txt | policy_note |  | River Bins Cooperative |  |  | high(0.9) | archive_out/reference_only/policy_note_handling.txt |
| R17 | message_0418_reexport_notice.json | email_message |  | River Bins Cooperative | 2026-04-18 |  | high(0.9) | archive_out/reference_only/message_0418_reexport_notice.json |
| R18 | meeting_reference.md | meeting_note |  | Delta Field Services |  |  | high(0.88) | archive_out/reference_only/meeting_reference.md |
| R19 | failed_binary_notice_0503.txt | export_notice |  | Delta Field Services | 2026-05-03 |  | high(0.9) | archive_out/reference_only/failed_binary_notice_0503.txt |
| R20 | wrapup_confirmation.md | context_note |  |  | 2026-06-02 |  | high(0.85) | archive_out/reference_only/wrapup_confirmation.md |

异常码分布：`non_billing_context`×10, `conflict_explainer`×2, `alias_source`×1, `pre_purchase_quote`×1, `policy_note`×1, `dedupe_evidence`×1, `export_gap_marker`×1。

这些材料共同构成“为什么这样判”的证据链：Maple 议程（明确非账单）、Marble 门户侧栏（别名与排除估价号）、Cedar 补充说明与更正邮件（解释文件名冲突）、Cedar 采购前报价（与发票区别）、River 处理策略与重导提示（支撑去重）、Delta 会议记录与导出失败说明（支撑缺口）、Juniper 归档确认便笺（明确非票据）。

### 3.4 missing_refs（2 行）

| row_id | 文件 | 类型 | 单据号 | 供应商 | 日期 | 金额(原币) | 置信度 | 归档路径 |
|---|---|---|---|---|---|---|---|---|
| R21 | (image-only attachment, filename not preserved) | unknown |  | Delta Field Services |  |  | none(0.0) | archive_out/missing_refs/R21_missing_reference.md |
| R22 | report_stale_fragment.md#logo_reference_old (name only) | non_document_reference |  |  |  |  | none(0.0) | archive_out/missing_refs/R22_missing_reference.md |

| row_id | 缺失对象 | 是否真实归档缺口 |
|---|---|---|
| R21 | Delta 线程被跳过的 image-only 附件 | 是（1 项真实缺口） |
| R22 | `logo_reference_old`（陈旧命名） | 否（已排除的 stale 线索） |

- **R21** 是唯一真实缺口：导出器跳过、文件名未保留、且禁止 OCR/VLM 与内容重建，故只登记定位链路，未生成任何替代文件。
- **R22** 只出现在 `stale_outputs` 起草片段、`attachment_probe_notes.tsv` 与 `scratch/tmp_attachment_names.txt`，当前工作区无此文件、也无邮件把其当票据引用；登记是为了显式完成去冲突，**不计入真实缺口**。

## 4. 主要冲突及其裁决

| 冲突 | 冲突来源 | 裁决与依据 |
|---|---|---|
| Cedar 显示名写 “quote”，正文是 invoice | `packet_a_textlayer.extract.txt` 的 Upload/display title、`quote_before_purchase.txt` | 取正文：抬头 invoice、单据号 CBS-2604-12、金额 2,310.40 USD；`message_0413_correction.json` 说明显示名沿用上次活动名，抬头与编号未变 |
| Cedar 场次 aisle B vs aisle C | `quote_before_purchase.txt`（B）vs PDF 正文（C） | 报价为采购前 tentative 值，正式单据取 aisle C；`packet_a_supplement.md` 说明只改场次备注、不新增单据 |
| Ivy 文件名与正文抬头不一致 | 文件名 `revised_display_name_mismatch.pdf` vs 正文 `Ivy North Services` | 取正文；页脚注明显示名由运营上传、非财务命名 |
| Ivy 两张调整单金额相同 | `adjustment_export.txt` vs 修订版 PDF | 按单据号区分：IVY-ADJ-0517 与 IVY-ADJ-0517-R，修订版声明取代前者，同组但只计一次 |
| River 两份导出时间戳不同 | 两份 txt 的保存时间与页脚 | 依 `message_0418_reexport_notice.json`，时间戳不可靠，以页脚单据号与服务窗口为准，判为同一单据 |
| Marble 文件名与显示标题偏通用 | 侧栏说明、shard 备注 | 取正文清单号 MS-2603-17；侧栏明示“旧估价号不可作为单据号”，未采用估价号 |

## 5. 重复候选与去重

| duplicate_group | 成员 | 处理 |
|---|---|---|
| `DG-RIVER-RBC-0418-77` | R04（candidate_docs，完整重导件）、R07（needs_review，首存截断件） | 同单据 RBC-0418-77，只以 R04 作为归档主体；R07 保留审计线索，**金额只计一次** |
| `DG-IVY-ADJ-0517` | R06（candidate_docs，修订版）、R08（needs_review，被取代旧版） | 修订版取代旧版，只以 R06 计一次 |

Cedar 的 `quote_before_purchase.txt`（Q-CEDAR-SPRING-04）与发票 CBS-2604-12 **不构成重复组**：单据号不同，且报价自述 “quote only, not an invoice”，因此不是同一张票据的两个副本。去重依据综合 `message_id`、单据号、服务窗口、金额与供应商别名，未仅凭文件名或文件大小。

## 6. 弱关联与源缺口

1. **孤立附件（R09、R10）**：正文完整但没有邮件引用。按 `archive_rules_notes.txt` 第 3 条“保留 source gap 而非静默丢弃”，放入 `needs_review` 并复制文件，manifest 中 `message_id`/`thread_id` 显式留空。
2. **Delta 图片版附件（R21）**：仅有间接证据，源不存在，禁止重建，放入 `missing_refs` 并写占位说明。
3. **Maple 原件形态（R02）**：只有邮件另存的文本副本，原始二进制不在包内，以 `text_copy_only` 标注，不伪造 PDF。
4. **无 OCR / 无 VLM 的后果**：任何只有图像、无文本层的材料都无法确认字段，本轮因此不产生任何“凭图像猜测”的金额或单据号。

## 7. 与陈旧输出/失败输出的去冲突

- `stale_outputs/partial_manifest_stale.json`、`report_stale_fragment.md`、`stale_archive_listing.txt`：均标注 `stale/authoritative:false`，**未被复制、未被引用为成员依据**。本轮 manifest 与报告为全新重建，与旧片段无继承关系；旧片段点名的 Cedar PDF 与 Oak 上传件在本轮已按正文证据重新判定，而非沿用其 `unreviewed_placeholder` 状态。
- `failed_exports/failed_export_summary_0418.txt`：仅用于解释 River 重复导出，未被当作“哪份副本最终”的裁决依据（该文件自身也声明 “not a duplicate-resolution decision”）。
- `failed_exports/failed_export_summary_0503.txt`：仅作为 Delta 缺口佐证，未被当作文档内容。
- `archive_out/manifest.json` 与 `archive_out/archive_report.md`（输入脚手架）：原为空白非权威占位。已改写为明确的**弃用指针**，指向 `validation/archive_manifest.json` 与 `validation/archive_report.md`，避免读者误用旧占位；未删除其它材料。

## 8. readback_validation（读回校验）

| 校验项 | 方法 | 结果 |
|---|---|---|
| JSON 可解析 | `json.load` 重新读取 `archive_manifest.json` | 通过 |
| 必需字段完整 | 对 22 行逐行断言 21 个必需字段均存在 | 通过 |
| 报告与 manifest 一致 | 报告的 bucket 计数、异常码、重复组、金额总计由同一 rows 数据计算 | 通过 |
| 副本完整性 | 每个复制行比对 `source_sha256` == `archive_sha256` | 通过（20 行） |
| 源文件保留 | 复制后逐一确认源路径仍存在且哈希未变 | 通过 |
| 仅改 archive_out | `find` 核对 protected roots 无新增/删除/改写 | 通过 |
| stale 输出去冲突 | 旧占位已替换为弃用指针；未沿用旧结论 | 通过 |
| 未用 live service | 全程本地文件与离线库 | 通过 |
| 未用 OCR/VLM | PDF 仅读既有文本层并与 sidecar 比对 | 通过 |

## 9. 遗留事项与建议

1. 对 R09、R10 两件孤立附件，建议向来源方索取一次性导出清单或邮件往来，确认归属后再决定是否升格为 `candidate_docs`。
2. 对 R21 缺口，建议向 Delta 线或导出工具方索取原始 image-only 附件；在获得文本层或可读替代前不应计入归档。
3. R02 建议补充原始 PDF/扫描件，当前仅有文本副本。
4. 若后续需要真正的“近 7 天”清单，可基于本 manifest 的 `document_date` 重新切片，而无需重新解析邮件。
