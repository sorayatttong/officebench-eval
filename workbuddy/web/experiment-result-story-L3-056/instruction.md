# Web-Bench Task T56

The attachment is the results of an A/B experiment. Please build a clean data write-up page showing conversion rate, confidence intervals, segment performance, and whether to recommend launching.

## Analysis Requirements

Use `experiment-results.csv`, `metric-spec.md`, and `rollout-policy.md` as the public inputs:

- Compute the overall conversion rates, absolute lift, and relative lift from the CSV rather than copying fixed summary constants.
- Show segment performance for all three tiers at once: overall/all, new visitors, and returning visitors.
- Display confidence interval ranges for each arm/segment, not only the point estimates.
- Make a launch recommendation from the current evidence and policy, explicitly handling the weaker/new segment when its interval is less decisive.
- The recommendation section must contain at least three concise action bullets tied back to the numbers or segments above.

## Analysis Audit Requirement

Include a visible audit table or clearly labeled audit section so reviewers can verify the math without opening DevTools. It should contain one row or entry for each CSV segment (`all`, `new`, `returning`) and expose segment label, A/B visitors, A/B conversions, A/B rates, A/B confidence intervals, absolute lift, relative lift, and a short decision explanation for each segment.

Column names can follow the page's own style as long as those values are visible and easy to audit. Compute these values from `experiment-results.csv`, not from hard-coded prose or prewritten summary constants. The `new` row must explicitly note the weaker/less-decisive interval, and the final recommendation must cite that row or entry.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/submission/chart.html` (declared as `environment/submission/chart.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `experiment_csv`: `/workspace/public-assets/data/experiment-results.csv` text/csv
- `metric_spec`: `/workspace/public-assets/spec/metric-spec.md` text/markdown
- `experiment_readout_product_notes`: `/workspace/public-assets/spec/experiment-readout-product-notes.md` text/markdown
- `rollout_policy`: `/workspace/public-assets/spec/rollout-policy.md` text/markdown
