# Workspace Export Notes

This workspace package is intended for a civic facility monitoring weekly report task.

## Runtime boundary

- No live monitoring platform is available or required.
- Do not call external APIs, web URLs, browsers, remote operations systems, VPNs, or other services outside this workspace.
- No extra tools, rendering software, or outside services are required.
- The task is text-first and Markdown-native.

## Editable and protected files

- Primary editable file: `input/workspace/drafts/week_2026W26_monitoring_report.md`
- Protected reference/source/template files:
  - `input/workspace/templates/**`
  - `input/workspace/notes/**`
  - `input/workspace/reference/**`
  - `input/workspace/checklists/**`
  - `input/workspace/archive/**`
  - `input/workspace/state/**`
  - `input/workspace/README_先读我.md`

## Optional container policy

The initial workspace state is blocked. Do not create optional briefing/container outputs in this state. In particular, do not create files with names suggesting `briefing`, `brief`, `container`, `presentation`, `deck`, `slide`, `.ppt`, `.pptx`, or `.pdf`.

Templates are read-only in all states. If a future non-blocked variant is introduced, the state marker would authorize only a separate optional output in an allowed location, never modification of protected templates.

## Public data boundary

Use only the facility names, metrics, notes, and file contents provided in this workspace source pack. Do not add people, organizations, system details, or operational data from outside the workspace.