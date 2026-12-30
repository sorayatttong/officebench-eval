请读取当前工作目录下的 SOP 受控文件包，按截至 2026-07-15、适用区域“华东二仓”的口径，
重建 QS-SOP-034《来料接收与质量放行》的当前有效 SOP 状态，并写入
`output/effective_sop.json`。输入文件夹中包含基础 SOP、签署版区域附录、监管通知、FAQ、
附录表、归档旧版、未签署草案和说明文件；不能只摘录某一份文件，必须按来源权限、
生效状态、适用区域和附件绑定关系合并为可审计的 SOP 对象图。

输出 JSON 顶层必须包含 `metadata`、`effective_sections`、`inactive_steps`、
`appendix_bindings`、`summary` 五个字段。

`metadata` 至少包含：
- `case_id`："case_effective_sop_reconstruction_034"
- `as_of_date`："2026-07-15"
- `target_region`："华东二仓"
- `source_root`："input"
- `source_files_count`：输入业务文件数量
- `output_path`："output/effective_sop.json"
- `authority_order`：按高到低列出 regulator_notice / signed_addendum / base_sop / faq_clarification
- `excluded_statuses`：列出 archive / draft
- `current_sop_code`："QS-SOP-034"
- `source_docs_used`：实际进入当前有效状态判断的相对路径列表

`effective_sections` 是数组，每个元素代表一个当前有效 SOP section，字段必须包含：
- `section_id`
- `title`
- `steps`：数组；每个 step 至少包含 `step_id`、`text`、`source_doc`、`authority_level`
- `warnings`：数组；每个 warning 至少包含 `warning_id`、`text`、`source_doc`
- `tables`：本 section 绑定的 appendix/table id 数组
- `source_doc`：决定该 section 当前有效状态的主要来源相对路径
- `authority_level`：regulator_notice / signed_addendum / base_sop / faq_clarification 之一
- `applicable_region`
- `replaced_steps`：被当前 section 规则取代但仍需追溯的 step_id 数组

`inactive_steps` 是数组，每项至少包含：
- `step_id`
- `original_section`
- `inactive_reason`
- `replaced_by`：替代它的当前有效 step_id；无直接替代时为 null
- `source_doc`

`appendix_bindings` 是数组，每项至少包含：
- `table_id`
- `title`
- `bound_sections`
- `source_doc`
- `authority_level`
- `binding_status`
- `required_rows`
- `binding_notes`

`summary` 至少包含：`section_count`、`active_step_count`、`warning_count`、
`section_table_reference_count`、`appendix_binding_count`、`inactive_step_count`、
`notice_overridden_step_count`、`faq_clarification_count`、`archive_or_draft_excluded_count`、
`source_documents_used_count`。

判定规则：
1. 来源权限顺序为：监管通知 > 已签署区域附录 > 基础 SOP > FAQ。FAQ 只能澄清记录格式或术语，
   不能覆盖硬性规则；归档旧版和未签署草案不得成为当前有效步骤。
2. 基础 SOP 提供全国默认 section 结构；华东二仓签署附录只在其适用区域内覆盖对应步骤和附件要求。
3. 监管通知 NQI-2026-19 在截至日期前已生效，凡与基础 SOP、签署附录或 FAQ 冲突时，均以监管通知为准。
4. 被取代的基础步骤、区域附录步骤、FAQ 旧口径、归档旧版步骤和未签署草案建议不能被丢弃；必须进入
   `inactive_steps`，并说明 inactive_reason、source_doc 与 replaced_by。
5. warning boxes 与 appendix/table 绑定是 SOP 对象的一部分，不能只输出纯文本步骤。
6. APP-B 中的旧 FAQ 示例行不得作为当前温控断点阈值；低温来料温控阈值应采用监管通知后的 20 分钟规则。
7. APP-D 只适用于华东二仓冷链交接字段，不能错误绑定到温控隔离判定；APP-C 用于异常等级与升级时限。
8. 输出中的 `source_doc` 均使用相对输入根目录的路径，不要只写文件名。
