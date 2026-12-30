请读取 `input/subscription_credit_source.xlsx`，对 2026-04 的订阅服务 incident credit 进行对账，输出 `output/subscription_credit_reconciliation.xlsx`。

来源 workbook 是中英混杂的 billing、ops、contract 和 finance 导出。请自行识别每个来源 sheet 的实际数据区域、表头、说明行和字段含义，忽略标题、说明、空白或非客户生产结算证据的数据。

请依据 workbook 中的 invoice line、account alias、contract terms、incident status、incident event、credit memo 和 source-environment 信息，判断每条候选 invoice line 的补偿状态、需人工复核的冲突、可计入 incident、已入账补偿和应排除证据。

每个 invoice line 必须且只能进入一个分类 sheet：`credit_due`、`already_credited`、`not_eligible`、`manual_review`。

分类 sheet 需要包含以下列：

- invoice_line_id
- canonical_account_id
- service_month
- classification_reason_code
- eligible_incident_ids
- existing_credit_memo_ids
- recommended_credit_amount
- evidence_note

`summary` sheet 需要包含以下列：

- classification
- line_count
- total_recommended_credit

请保留足够的 evidence_note 说明关键合同、事件、贷项或复核依据，避免把 draft/voided/duplicate/monitoring/sandbox/near-match account 等非结算证据算入 eligible_incident_ids。

结果保存为 `output/subscription_credit_reconciliation.xlsx`。
