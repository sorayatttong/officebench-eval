# Web-Bench Task V33-S11

The attachment is a weekly content moderation SLA report. Please turn it into a chart page where you can switch between queues and view the anomaly notes.

Make the queue switcher and anomaly detail interactions observable, not just visually implied. A reviewer should be able to activate every queue with mouse or keyboard controls, read the active queue state from the DOM, and open an anomaly detail that clearly belongs to the selected queue.

The page should behave like an operations review tool. Switching queues must recompute the KPI summary, chart series, SLA target reference, anomaly markers/list, and active queue state from the supplied data rather than swapping only a label. If an anomaly detail is open, switching to another queue should replace or clear that detail so it cannot describe the previous queue. Preserve a shareable or restorable state for the selected queue and opened anomaly through the URL hash/query or browser storage so a reviewer can reload the page and land back on the same queue context.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/chart.html` (declared as `environment/submission/chart.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `weekly_report`: `/workspace/public-assets/report/weekly-report.md` text/markdown
- `queue_metrics`: `/workspace/public-assets/data/queue-metrics.json` application/json
- `queue_metrics_csv`: `/workspace/public-assets/data/queue-metrics.csv` text/csv
- `anomaly_notes`: `/workspace/public-assets/data/anomaly-notes.jsonl` application/jsonl
- `metric_dictionary`: `/workspace/public-assets/spec/metric-dictionary.yaml` text/yaml
- `chart_brief`: `/workspace/public-assets/spec/chart-brief.md` text/markdown
