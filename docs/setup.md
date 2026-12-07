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
