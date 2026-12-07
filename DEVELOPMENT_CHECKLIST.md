# Development checklist

Governing requirements: AGENTS.md latest objective/academic-limit block overrides conflicting legacy methodology; Section 22 formatting and technical restrictions remain. Maximum three Power BI pages as specified in Section 23.

| Phase | Status | Deliverable / remaining work |
|---|---|---|
| Academic objective and authority review | Complete; decisions pending | All six formula pages and 37 slides, notes and embedded sheets reviewed; docs/academic-reference-review.md and docs/formula-register.md record conflicts and proposed corrections. |
| Instruction persistence | Updated | All 23 sections consolidated and personal setup paths replaced with placeholders. |
| Environment audit | Complete with limitations | Repository/reference reads, temporary writes, Python 3.12.10, pip, Git, authenticated GitHub write access, GUI access, and isolated venv verified. |
| 1. Reference comparison and model audit | Initial audit complete | docs/model-audit.md selects the revised reference with evidence; remaining disclosure and native recalculation checks are recorded. |
| 2. Preservation and setup | Complete | Original tag and development branch pushed; Python 3.12.10 .venv created; minimal dependencies pinned; setup documented. |
| 3. SEC and DuckDB | Draft retained | Local extraction/cache/provenance/database draft retained. Component reconciliation incomplete; existing outputs provisional. |
| 4. Statements and ratios | Pending | Reconstruct statements; approve compact decision-relevant ratios and denominator convention first. |
| 5. Forecast and valuation | Pending | Five-year reconciled forecast and supporting valuation; financial implementation awaits authority decisions. Broad scenarios/sensitivity deferred. |
| 6. Market and investment analysis | Pending | Primary objective across all phases: dated price, supported thesis, counterarguments, risks, invalidation conditions, evidence-based BUY/HOLD/SELL. |
| 7. Excel | Pending | Transparent approved formulas, minimal formatting, recalculation; final Summary worksheet consolidates investment decision. |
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

## Current review validation and unresolved decisions

- Read-only review completed: six formula-sheet pages, all 37 rendered slides, speaker notes and both embedded workbooks. Private extraction/rendering remains ignored locally.
- Identified slideshow/formula conflicts: off-sheet ratios/DuPont, ending versus average balances; independent forecast subtotals; revenue mislabeled as assets; no reproducible intrinsic valuation or numeric recommendation rule.
- Approval required for compact ratios/denominators, reconciled forecast application, and company DCF/operating-NWC/equity bridge. No spread, cash reserve, qualitative score or arbitrary decision threshold authorized. Cost-of-debt evidence and terminal growth remain unresolved.
- Existing draft src/ and tests/ remain uncommitted and unapproved for financial release; no material calculation changes made in this documentation milestone. Four prior draft arithmetic tests passed, but do not establish academic authority or full financial validity.
- Keep source infrastructure; omit unnecessary ratio proliferation, duplicate charts, peer-model expansion and discretionary adjustments from planned work. No restart.
- Next: obtain explicit decisions listed in the academic review, update formula authority/status, then implement only approved methods and validate before release.

## Approved methodology implementation

- User approved all three decisions on 2026-12-07: compact ratios with average assets/equity; historical-growth component forecasts with accounting subtotals; simple company DCF and reported cash/securities/debt bridge. Earlier approval-pending labels are historical, resolved for this scope.
- Implementing: compact ratio outputs, reconciled forecasts and valuation functions with missing-input handling. Correct new asset visuals to use reported assets, never the academic revenue series.
- Approved by user: sole numerical recommendation rule at +/-15% intrinsic-value/market-price gap; missing essential inputs produce recommendation unavailable.

## Validated implementation milestone

- SEC/DuckDB and compact ratios: latest online refresh and cached rerun succeeded. Five annual filings, 24,632 raw observations, 357 normalized observations and 64 passed accounting/source checks. Company-specific noncurrent intangibles are extracted from original inline XBRL rather than invented or mixed with later filings.
- Forecasts: rolling FY2027-FY2031 component growth and reconciled subtotal exports implemented. Other income changes sign and remains unavailable; dependent pretax/net-income projections are visibly incomplete.
- Valuation: approved FCFF/WACC/DCF/bridge functions and +/-15% rule implemented with no default market or terminal inputs. No production intrinsic value or recommendation released.
- Executed 13 tests: periods, filing selection, averages/debt definitions, missing data, duplicate facts, custom XBRL scaling, idempotent database refresh, asset/revenue separation, failure recovery, forecast reconciliation, DCF bridge and recommendation boundaries passed.
- Next: transparent workbook authoring; current market-input sourcing, full capital-spending coverage, graphical asset-chart correction, Power BI and scheduler remain pending. Separate 0% terminal-growth proposal awaits explicit user response.

## Workbook development milestone

- Eight-sheet development workbook authored with visible Excel formulas, final Summary worksheet and one editable reported-assets chart. Chart now uses actual assets; the academic file is unchanged.
- All sheets rendered and inspected. Native Excel recalculation: zero formula errors, balance-sheet checks passed, revenue override propagated, missing inputs left the recommendation unavailable. Python/Excel reconciliation: 25 ratio cells and 55 forecast cells matched.
- This is a development model, not a completed valuation. Source-complete WACC/FCFF, final investment thesis, full equity/cash-flow detail and automated workbook refresh remain pending. Do not present incomplete model outputs as an investment recommendation.
