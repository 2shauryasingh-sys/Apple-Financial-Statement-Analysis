# Development checklist

Governing requirements: AGENTS.md; Section 22 takes precedence. Maximum three Power BI pages as specified in Section 23.

| Phase | Status | Deliverable / remaining work |
|---|---|---|
| Instruction persistence | Complete | All 23 sections consolidated and personal setup paths replaced with placeholders. |
| Environment audit | Complete with limitations | Repository/reference reads, temporary writes, Python 3.12.10, pip, Git, authenticated GitHub write access, GUI access, and isolated venv verified. |
| 1. Reference comparison and model audit | Initial audit complete | docs/model-audit.md selects the revised reference with evidence; remaining disclosure and native recalculation checks are recorded. |
| 2. Preservation and setup | Complete | Original tag and development branch pushed; Python 3.12.10 .venv created; minimal dependencies pinned; setup documented. |
| 3. SEC and DuckDB | In progress | Extraction, normalization, provenance, validation, idempotent database. |
| 4. Statements and ratios | Pending | Reconstruct statements and validate calculations. |
| 5. Forecast and valuation | Pending | Rolling five-year forecast, scenarios, WACC, FCFF DCF, sensitivity. |
| 6. Market and investment analysis | Pending | Dated inputs, stale-data handling, explained scenario conclusions. |
| 7. Excel | Pending | Minimal original-style formatting, formulas, recalculation, reconciliation. |
| 8. Power BI | Pending | Three pages, simple queries/measures, verified report and reconciliation. |
| 9. Refresh and scheduling | Pending | Single entry point, safe refresh, proposed schedule; registration requires approval. |
| 10. Final review | Pending | Executed tests, documentation, reproducibility, outstanding limitations. |

## Validation and unresolved issues

- Original baseline: 20cea119a63fb5bad17b0315a8da68f76f897a1d. Preservation tag v1.0-manual-valuation and development branch v2-automated-valuation created. Remote rulesets were empty; main protection API reported branch not protected.
- Python and GitHub CLI work by explicit executable paths; current PATH aliases are unreliable.
- Sandbox network DNS is blocked. Approved external checks reached SEC submissions and Yahoo chart JSON; SEC archive returned 403 and Stooq returned a browser challenge.
- Task Scheduler service/connection and ACL checks passed outside sandbox; task registration/execution remain untested and require approval of the proposed schedule.
- Excel and Power BI window activation/capture succeeded; final artifact editing/recalculation has not been validated.
- SEC contact supplied and retained only in ignored local configuration. Company facts and submissions audit downloads succeeded.
- Material concepts beyond coursework require approval after the course-content review.
- No merge to main, history rewrite, force push, private reference publication, or unattended GitHub data pushes authorized.

## Milestone record

- Setup: virtual environment Python and pip executed; pip check passed; DuckDB in-memory SQL and openpyxl imports passed. JSON configuration avoids a YAML dependency. Baseline remains preserved in place and by tag rather than copied redundantly.
- Reference audit in progress: all eight files extracted read-only, all six workbook pairs compared at cell/value/formula/number-format level, and 198 arithmetic checks executed (183 passed; 15 discrepancies across the three older models). Final audited reference passed all 57 checks applied to it; 117 original-period SEC statement comparisons matched. Embedded course images and specific market/disclosure inputs remain unverified.
- Instruction persistence: consolidated the user-provided requirements without removing substantive obligations; replaced personal setup locations and remote identifier with placeholders. Development remains governed by the requested phase order.

- Initial audit: reviewed the financial topics in both course documents and original README/walkthrough. Identified a later FY2025 classification difference requiring coherent filing selection. Report records corrections, limits and phased implementation. Instruction milestone pushed as b27fd47.
