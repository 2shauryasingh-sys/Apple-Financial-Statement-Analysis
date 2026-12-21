# Development checklist

Updated 2026-12-16. AGENTS.md's latest governing block and explicit approvals control; legacy scope does not authorize additional financial methods.

| Phase | Current status | Remaining work |
|---|---|---|
| Reference/environment audit | Complete with documented limitations | Original eight files, six formula pages, 37 slides/notes/embedded workbooks reviewed; private references remain read-only. |
| Preservation/setup | Complete | Original tag v1.0-manual-valuation and development branch preserved; Python 3.12.10 environment pinned. No main merge. |
| SEC/DuckDB | Implemented and tested | 24,632 raw and 362 normalized observations; 64 checks passed. Further statement detail/continuity coverage remains. |
| Statements and compact ratios | Development workbook verified | Five approved ratios, average assets/equity; finish full equity roll-forward and detailed cash-flow presentation. |
| Forecast and DCF | Formula engine implemented; valuation incomplete | Component forecasts reconcile. Review the approved reinvestment approximation, reconcile financing dates. |
| Market/investment analysis | Price, Treasury and Yahoo beta history implemented | Dated bridge consistency and final supported thesis/recommendation remain. |
| Excel | Seven-sheet model ending in Forecast and DCF | Formula transparency, native recalculation and corrected asset chart passed. Complete valuation/thesis and automatic refresh preserving overrides. |
| Power BI | Complete | Three pages refreshed and inspected in Desktop. Local PBIX saved and editable PBIP included. |
| Scheduling | Not registered | Complete pipeline first, then propose schedule and obtain registration approval. |
| Final acceptance | Not complete | No final intrinsic value or investment recommendation until required evidence is resolved. |

## Approved decisions

- Latest annual effective tax rate for FCFF and WACC linked and checked in all five Excel forecast years. FY2026 displays 16.9948%.

- Compact ratios: net margin, asset turnover, ROE, current ratio and borrowing/equity. Average opening/closing assets/equity for relevant ratios.
- Historical-growth forecasts of independent components; calculate dependent accounting subtotals.
- Company FCFF with documented operating NWC and simple cash/securities/debt bridge; no operating reserve, arbitrary spread or discretionary valuation adjustment.
- BUY at valuation gap >=15%; SELL <=-15%; HOLD between. Missing essential inputs mean unavailable.

## Validation

- Verified all five PPE depreciation disclosures against Apple’s FY2024 and FY2026 Note 5. Clarified the two debt measures and documented the FY2026 cost mix. Excel recalculation and comparison confirmed unchanged formulas and numeric results.

- Linked forecast taxes to B19 and costs to FY2026 sales shares. All 23 tests, 64 refresh checks, native Excel tax propagation and 50 Excel/Python comparisons passed. Indicative value $137.83 per share.


- December 2026 update uses 4.62% implied ERP and 0% other-income growth. Verified 20 Excel/Python forecast outputs and the same-price DCF. All 22 tests and native Excel checks passed. Refresh the dated implied premium before the next month.


- Restored Assumptions C9 and corrected D15, D18 and D28 date formats. Excel checks passed. Confirmed depreciation, R&D and intangibles against filings. Reproduced the hypothetical 4.5% ERP and fixed cost-share cases in README. No change to approved valuation inputs.

- Simplified Assumptions to 52 rows. Verified all retained numeric results against the previous workbook after native Excel refresh. The 98 annual returns remain available in DuckDB and CSV.

- December 18 workbook revision removes Summary and worksheet commentary. The investment summary is in README.md. The author will supply the conclusion.

- Approved depreciation-only FCFF implemented. All 25 forecast and five DCF comparisons matched at the workbook inputs. Native Excel checks, 22 Python tests and 64 source checks passed. Earlier missing-FCFF entries are superseded. Await the user’s conclusion for README.md.

- Five-year D&A, PPE purchases, operating current assets and liabilities, NWC, NWC change and after-tax EBIT matched in all 35 Excel/Python comparisons. All 22 tests and 64 refresh checks passed. Additional investment remains unresolved and all five FCFF cells are unavailable.

- FY2026 debt proxy approved. Excel and Python agreed on the same price inputs, with 12.25% indicative WACC. All 21 automated tests and 64 refresh checks passed. Financing dates remain unresolved.

- 2026-12-17 historical ERP approved and implemented. All 98 annual rows matched DuckDB and Excel. CAPM verified at 12.36581%. All 20 Python tests and 64 data checks passed, including separate tests of annual rollover and delayed publication. Excel refresh uses --update-erp.

- Yahoo beta 1.07 retrieved December 16 ET. All 18 tests and 64 refresh checks passed. Native Excel CAPM propagation passed on a copy. The first dated observation is stored locally.

- Applied Excel AutoFit to used columns and rows on all eight sheets. Verified unchanged cell contents, visible gridlines and retained asset chart.

- Restored native gridlines on all eight sheets and moved workbook citations to README.md. Verified formula and numeric input parity with the preceding commit.

- 17 automated tests executed successfully: accounting/period/source selection, duplicates, missing inputs, average ratios, inline-XBRL scaling, repeated database refresh, failure recovery, forecast arithmetic, WACC/DCF/bridge, recommendation boundaries and stale/future market data and nonfinite observation rejection. Offline refresh on 2026-12-08 again passed all 64 source/accounting checks.
- Native Excel: zero formula errors; balance reconciliation and assumption propagation passed. All eight sheets rendered/inspected. 25 ratio cells and 55 forecast cells matched Python. Exact +/-15% boundaries verified in Excel; test changes not saved.
- Corrected asset chart binds reported assets and remains editable. Personal document metadata removal enabled on native saves; private references/configuration remain excluded.
- Matched all historical and forecast measures to the validated CSV exports, including the two unavailable FY2022 ratios. Verified the four valuation cards against Excel and checked PBIX archive integrity and 21 visual containers.

## Pending explicit decisions and evidence

- Terminal growth resolved under delegated selection. Excel and the pipeline use 2% nominal after year five. The offline refresh passed 64 checks and all 17 Python tests passed.
- Approved 5.05% borrowing proxy implemented in Excel and the pipeline. Five fixed issues checked against the SEC pricing sheet. DuckDB and Excel agreed. Controlled WACC checks passed in Python and Excel with one tax adjustment. All 17 tests and 64 refresh checks passed. See docs/valuation-input-review.md.
- Other financial input gaps in that review remain unresolved; no invented values.
- Original baseline 20cea119a63fb5bad17b0315a8da68f76f897a1d. Completed milestones pushed: b27fd47 instructions; 843fbbe audit; fa26c0a environment; b14332f academic review; 410b089 pipeline/calculations; 3ee0aea development workbook.

## Editorial and decision history

- The project owner delegated terminal growth selection and approved the 15% thresholds, cost and tax assumptions, debt proxies and reinvestment treatment. The preliminary SELL label applies the numerical rule to the December 16 snapshot. The final author conclusion and financing review remain pending.
- [Power BI](powerbi/README.md) uses the December 16 workbook snapshot. Rebuild and review the narrative when valuation inputs change. Financing and securities review remains open.
- The README retains a short authorship disclosure. Version 1 moved to docs/v1-readme.md. The price-implied growth calculation reproduced $326.57 at 7.00415% without changing the workbook.
