# Web-Bench Task T37

We have a batch of customer CSVs with inconsistent fields. I'd like an import wizard that lets us upload a file, map columns to system fields, flag bad rows, and preview the final import result.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `customer_csv`: `/workspace/public-assets/data/customer-upload.csv` text/csv
- `target_schema`: `/workspace/public-assets/spec/target-schema.json` application/json
- `mapping_rules`: `/workspace/public-assets/spec/import-rules.md` text/markdown
- `import_workflow_product_notes`: `/workspace/public-assets/spec/import-workflow-product-notes.md` text/markdown
