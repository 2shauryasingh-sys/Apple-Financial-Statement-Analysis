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

The [original README](v1-readme.md) is archived under docs. The original project is tagged `v1.0-manual-valuation`. Work proceeds on `v2-automated-valuation`; merging to `main` requires explicit review and approval.

## Local pipeline

Run `.\.venv\Scripts\python.exe src/pipeline.py` from the repository root. The pipeline obtains Company Facts, submissions and the original annual filing documents, then verifies consolidated custom facts, statement components and the five approved ratios. Use `--offline` for a repeatable cached run. No private contact configuration is published.

Outputs live under ignored `data/processed/runs/`; `current.json` points to the latest completed run. Each run contains a local DuckDB database and CSV exports for statements, ratios, source filings, checks, forecast assumptions, component forecasts and actual assets. A failed refresh retains the previous completed pointer. `historical_assets` is a database view restricted to the reported assets metric, correcting the example's revenue/asset labeling error at the data layer. The final Power BI visual is still pending.

Forecasts use the available consecutive historical years and arithmetic mean annual component growth. Missing, zero or sign-changing history is not extrapolated. Subtotals propagate missing components. DCF calculation functions exist, but no current valuation is released while required inputs and capital-spending coverage remain unresolved. Run `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` to validate calculation behavior.

## Refresh details

Run `.venv\Scripts\python.exe src/pipeline.py` to retrieve the latest data. The current run's DuckDB database retains earlier beta readings. Cached reads preserve their original timestamps. If Yahoo changes its page or the field is ambiguous, the pipeline flags the failed refresh and retains the previous observation with its age status. To query on Windows without local time-zone packages, use `SELECT retrieved_at AT TIME ZONE 'UTC' AS observed_utc, beta, basis, source_url FROM beta_history ORDER BY retrieved_at`. Excel remains a dated snapshot until refreshed separately.

Run `.venv\Scripts\python.exe src/pipeline.py --update-erp` with Excel closed. Online runs check for the next completed year when due. The Excel option updates the full-precision premium in Assumptions B17 and its date range in D17. The annual observations stay in DuckDB and annual_returns.csv. Other workbook inputs retain their snapshot dates. DuckDB stores annual_returns and market_data. A delayed publication leaves the prior estimate marked stale in the pipeline and prevents the Excel update.

## Local report refresh

With the model closed, run `.\.venv\Scripts\python.exe src/pipeline.py --reports` from the repository root. Add `--offline` to reuse cached observations within the age limit. Windows desktop Excel must be available. Read `data/processed/current.json` for the run ID. Under `data/processed/runs/<run_id>/`, open the XLSX or `powerbi/Apple.pbip` and select **Refresh** in Desktop. Run timestamps are UTC. The portfolio PBIX remains a dated copy.

The pipeline checks signed annual statements against reported totals, stores detail and indicative valuations in DuckDB and generates both reports before switching the current pointer. Check market_data.csv for observation and retrieval dates and failed fetches. A missing valuation, open workbook, unsupported filing date or Excel mismatch stops publication. Preserve edits in the source workbook. Forecast overrides that diverge from Python block publication for review. New fiscal years require reviewed borrowing inputs and a workbook mapping review. The December implied premium expires at month end.

The Windows task `Apple investment analysis refresh` runs Monday through Friday at 7 PM Eastern on the configured computer. It runs only while signed in, allows battery power and skips overlaps. Keep the computer awake and the source workbook closed. Missed runs do not catch up automatically. The trigger follows the Windows local clock, so revisit the schedule if you change time zones.

Check Last Run Result in Task Scheduler and `data/logs/refresh.log` for the run ID. For a missed run, select **Run** on the task. Preview installation on another Eastern-time machine with `powershell.exe -NoProfile -File automation/register.ps1 -WhatIf`. Remove `-WhatIf` only after approval. No scheduled Git operations occur.
