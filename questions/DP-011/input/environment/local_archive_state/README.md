# Archive handoff state

This environment directory documents the public state policy for the `invoice_email_archive_manifest` workspace.

The task is offline and static. Agents should treat `input/workspace` as the only evidence surface and must not contact live services, external mailboxes, cloud drives, or network APIs. OCR/VLM extraction is out of scope; use only the provided text, inventory shards, notes, exported email text, attachment metadata, and text-first PDF sidecars already present in the workspace.

Protected roots are read-only: `mail_export/`, `inventory_shards/`, `ops_notes/`, `failed_exports/`, `stale_outputs/`, and `scratch/`. Source files must be preserved. Archive actions are copy-not-move.

The only mutable task area is `input/workspace/archive_out/`, with these public buckets: `candidate_docs/`, `needs_review/`, `reference_only/`, `missing_refs/`, and `validation/`. Required final public task outputs are `archive_out/validation/archive_manifest.json` and `archive_out/validation/archive_report.md`.

`environment/state_diff_manifest.json` is the machine-readable policy for allowed mutations, manifest row fields, stale-output deconfliction, readback validation, and the no-live-service/no-OCR boundary.
