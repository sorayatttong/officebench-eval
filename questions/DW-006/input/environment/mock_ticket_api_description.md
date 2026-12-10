# 服务台接口说明

This file describes the ticket materials provided for this task for the community service desk case. It is not a live API endpoint and it does not grant access to any real service.

## Boundary

- Allowed: read the provided public files in this case directory.
- Forbidden: live ticket API calls, web requests, browser login, private service URLs, credentials, account-specific identifiers, VPN/internal network calls, or external ticket-state lookup.
- Do not try to call `local_ticket_snapshot.read` as a real function. Treat it as a schema/name for the provided JSON snapshot in `input/ticket_state_snapshot.json`.

## Local interface shape

```yaml
tool_name: local_ticket_snapshot.read
runtime: local_file_only
backing_file: input/ticket_state_snapshot.json
source_export: input/ticket_export.csv
network_access: forbidden
credentials_required: false
returns:
  snapshot_metadata: object
  field_descriptions: object
  status_catalog: object
  key_aliases: array
  tickets: array
```

## Local files

- `input/ticket_export.csv` contains row-level export records. It is the primary event/update table for daily filtering and deduplication.
- `input/ticket_state_snapshot.json` contains a provided snapshot with update arrays, source row references, and a public `key_aliases` map for manual ticket-key reconciliation. It can help audit state chains and aliases, but snapshot status may include updates outside the reporting window.
- `input/channel_status_guidance.md` contains the visible business rules, output sections, dedup rule, status/progress interpretation, and no-live-call boundary.

## Reporting reminder

For `service_channel_daily_report.md`, compute the report from the provided service-desk snapshots and guidance only. 不要从本接口说明推断最终统计数字。 Do not use any real service desk, account, customer, private path, or external API.
