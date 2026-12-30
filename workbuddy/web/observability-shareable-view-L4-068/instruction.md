# Web-Bench Task V33-S12

I want a service observability chart page where the filters can be encoded in the URL, so when someone else opens the link they get the exact same view.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/chart.html` (declared as `environment/submission/chart.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `service_metrics`: `/workspace/public-assets/data/service-metrics.jsonl` application/jsonl
- `incident_windows`: `/workspace/public-assets/data/incident-windows.json` application/json
- `service_dictionary`: `/workspace/public-assets/spec/service-dictionary.yaml` text/yaml
- `view_state_rules`: `/workspace/public-assets/spec/view-state-rules.md` text/markdown
- `chart_requirements`: `/workspace/public-assets/spec/chart-requirements.md` text/markdown
- `initial_view`: `/workspace/public-assets/fixtures/initial-view.json` application/json
