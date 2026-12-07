# Local setup

Use Python 3.12 explicitly. From the repository root in PowerShell:

```powershell
& '<your-python-3.12-executable>' -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item config.example.json config.local.json
```

Enter a real application/contact User-Agent in the ignored `config.local.json`. Never commit that file. An existing local configuration must be preserved rather than replaced with the example.

Configuration uses JSON instead of the illustrative YAML layout in the requirements. Python reads JSON without an additional dependency. DuckDB is the only database; openpyxl supports read-only reference inspection. Keep the dependency list minimal.

Private reference comparisons can be reproduced locally:

```powershell
& .\.venv\Scripts\python.exe tools/audit_references.py '<private-reference-directory>' .local/audit
& .\.venv\Scripts\python.exe tools/compare_models.py
```

The source-verification tool additionally expects official SEC company facts saved as `.local/audit/companyfacts.json`. All extracted course notes, source snapshots and comparison details are ignored. Do not add them to Git.

Windows sandbox permissions and operating-system permissions are separate. Network, Git metadata writes, and scheduled-task registration may require scoped execution approval in the development assistant. Ordinary project files and the virtual environment stay local.

The original workbook and README remain at the repository root and in Git history, tagged `v1.0-manual-valuation`. No duplicate archive copy is needed. Work proceeds on `v2-automated-valuation`; merging to `main` requires explicit review and approval.

## Local pipeline

Run `.\.venv\Scripts\python.exe src/pipeline.py` from the repository root. The pipeline obtains Company Facts, submissions and the original annual filing documents, then verifies consolidated custom facts, statement components and the five approved ratios. Use `--offline` for a repeatable cached run. No private contact configuration is published.

Outputs live under ignored `data/processed/runs/`; `current.json` points to the latest completed run. Each run contains a local DuckDB database and CSV exports for statements, ratios, source filings, checks, forecast assumptions, component forecasts and actual assets. A failed refresh retains the previous completed pointer. `historical_assets` is a database view restricted to the reported assets metric, correcting the example's revenue/asset labeling error at the data layer. The final Power BI visual is still pending.

Forecasts use the available consecutive historical years and arithmetic mean annual component growth. Missing, zero or sign-changing history is not extrapolated. Subtotals propagate missing components. DCF calculation functions exist, but no current valuation is released while required inputs and capital-spending coverage remain unresolved. Run `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` to validate calculation behavior.
