# Web-Bench Task V33-S04

On this expense reimbursement page, if you go back and change the amount, the confirmation page miscalculates and then gets stuck in an error state. Please fix it following the repro steps in the attachments.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `broken_expense_wizard`: `/workspace/public-assets/starter/expense-wizard-starter/` text/directory
- `expense_fixture`: `/workspace/public-assets/data/expense-fixture.json` application/json
- `bug_workflow_trace`: `/workspace/public-assets/replay/bug-workflow-trace.jsonl` application/jsonl
- `validation_rules`: `/workspace/public-assets/spec/validation-rules.md` text/markdown
