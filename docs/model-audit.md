> Superseded for methodology authorization by [the academic review](academic-reference-review.md) and [formula register](formula-register.md). This initial audit records historical arithmetic findings; its preference for the revised reference does not approve off-sheet formulas or discretionary assumptions.

# Initial financial and technical audit

Audit date: December 7, 2026. This is a project model review, not an independent auditor's assurance opinion.

## Primary reference and evidence

Use the supplied Final Audited Copy as the primary methodological reference. This selection is based on inspected formulas and source comparisons, not its filename. Preserve the original public workbook as the Version 1 baseline. Do not publish private reference workbooks or course notes.

The four workbooks were read without saving changes. SHA-256 hashes were unchanged before and after extraction. All six workbook pairs were compared across worksheet names, populated cells, formulas, cached results, and number formats. Private comparison details remain in ignored local audit storage. Cached results were independently checked for selected material relationships; the reference workbooks have not been recalculated in Excel during this audit.

| Reference | Sheets | Formula-like cells | Assessment |
|---|---:|---:|---|
| Rough draft | 7 | 136 | Original cash-flow shortcut and valuation defects; different sheet order and formatting. |
| AFSAV | 7 | 136 | Same core original valuation; statement transcription and date defects remain. |
| Backup before corrections | 7 | 136 | Only five cells differ from AFSAV across value/formula/cache/number-format fields; not a substantive valuation correction. |
| Final Audited Copy | 8 | 392 | Adds Assumptions, corrects statement details, rebuilds FCFF, uses market capital weights and an equity bridge. |

There is no reliable chronological provenance establishing the exact order of the three older files. Their similar calculations support a common earlier methodology, not a claim about who made each edit or when.

## Executed validation

- 198 independent arithmetic checks across the four models: 183 passed, 15 failed. Each older model had the same five failures. All 57 checks applied to the revised reference passed.
- 117 material statement amounts in the revised reference matched exact-period USD facts from their original annual SEC filings. Annual duration filters exclude quarterly and year-to-date observations. These checks do not cover every statement disclosure.
- Fiscal year-end share counts for FY2023–FY2025 matched SEC facts in whole shares after converting the workbook's thousands-of-shares units.
- No cached Excel error values were found in the populated cells. This is not proof that all formulas recalculate correctly.
- FY2023 interest expense of $3,933 million is present in the official company facts. The supplied FY2024/FY2025 interest coverage gaps remain explicit.

Primary machine-readable sources: [SEC company facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json) and [SEC submissions](https://data.sec.gov/submissions/CIK0000320193.json). Original annual accessions include `0000320193-23-000106`, `0000320193-24-000123`, and `0000320193-25-000079`. Detailed local verification records retain each selected observation's accession, filing date, period, unit, and value.

## Findings and corrections

| Issue | Earlier model | Revised reference and Version 2 treatment | Financial significance |
|---|---|---|---|
| FY2023 current assets | Balance Sheet B10 is 143,556; detail sums to 143,566, in USD millions. | Revised B10 sums the components and matches SEC. Retain verified reported total and independently check components. | Corrects current ratio and statement consistency. A matching top-level accounting equation alone did not detect this error. |
| FY2023 cash-flow transcription | Operating receivables change is -1,680 instead of -1,688; financing total is -108,468 instead of -108,488. | Revised cash-flow B11 and B35 correct the discrepancies. | Older operating detail differs by $8 million; financing detail and cash bridge differ by $20 million. |
| Fiscal dates | Some balance-sheet headers swap the FY2024 and FY2025 day. | Correct dates are September 28, 2024 and September 27, 2025. Use filing metadata. | Prevents misleading period labels and incorrect annual/quarterly joins. |
| Cash-flow growth | DCF B3/C3 reverse the direction of growth. Average is described as compounded despite being arithmetic. | Revised formulas use current/prior minus one. Forecast revenue uses a transparent arithmetic average. | Correct growth sign; avoid claiming CAGR when using a simple mean. |
| Explicit cash-flow discounting | DCF D16 is SUM(E2:I2), an undiscounted sum. | Revised D16 sums individually discounted FCFF. | Old model overstates explicit-flow PV by $72,882.34 million. Correcting only this error reduces its $203.23 result to $198.29 per share, holding all other flawed choices fixed. |
| Cash-flow/discount-rate mismatch | Operating cash flow less capital spending is discounted at WACC without establishing FCFF consistency. | Revised DCF rows 31–43 build EBIT after tax plus D&A less capital spending and change in noncash operating working capital. | Separates reported OCF-minus-capex from modeled unlevered FCFF. Keep stock compensation as an operating expense. |
| WACC weights | Book equity and term debt imply 55.15% debt weight. Commercial paper is omitted. | Revised market equity and debt fair value plus commercial paper imply 2.29% debt weight. | Original WACC is 5.57%; revised assumption set gives 8.77%. These differ in more than weights, so do not attribute the entire change to one factor. |
| Cost of debt | Midpoint of an interest-rate range. | Revised Treasury rate plus an illustrative 0.50% spread is explicitly an assumption. | A midpoint is not a weighted borrowing cost or marginal market yield. Validate a dated borrowing-cost input, or disclose an approved proxy. |
| Enterprise/equity bridge | Enterprise value divided directly by shares. | Revised equity value = EV + cash and securities − debt − operating cash reserve. | Revised net adjustment is +$44,041 million, or about $2.98/share. A zero operating cash reserve assumes all financial assets are excess; disclose and permit override. |
| Return/turnover ratios | Ending balances used. | Revised ROA, ROE, asset turnover and inventory turnover use averages, including FY2022 openings. | Better matches period income with capital employed through the period. |
| Debt-to-equity label | Total liabilities/equity labeled debt/equity. | Revised borrowings/equity includes commercial paper and term debt. Version 2 shows both separately. | FY2025 liabilities/equity is 3.87x; borrowings/equity is 1.34x. They answer different questions. |
| Interest coverage | All years shown unavailable. | FY2023 is supported but revised cell links to a fixed 29.06 input. | Version 2 should calculate operating income/verified interest expense; reference-file claims of prior user instructions do not override current formula requirements. Do not infer missing interest from net other income. |
| Units and shares | Monetary millions and share thousands require an implicit conversion. | Revised shares are explicitly in millions. | The conversion is correct; use an observed share count consistent with the valuation date, not weighted-average EPS shares. |
| Terminal value | Constant final cash-flow growth with no WACC/g guard. | Revised terminal-year operating build, followed by terminal FCFF/(WACC−g), with WACC > g. | Terminal working-capital investment must reflect terminal growth. Revised terminal PV is 74.84% of EV, making sensitivity material. |
| Price comparison | Market premium described in ways that can be confused with investment downside. | Revised premium and downside are separate formulas. | Revised cached value is $137.38 versus a historical $255.46 price: 85.95% market premium and 46.22% modeled downside. These are retrospective outputs, not a current recommendation. |
| Fixed years | FY2023–FY2025 history and FY2026–FY2030 forecasts fixed. | Revised year controls are centralized but still entered manually. | Version 2 must derive the five forecast years from the latest validated annual filing. |
| Documentation | README says forecast flows are discounted while its stated result matches an undiscounted sum. Walkthrough leaves turnover formulas unfinished. | Update explanations together with corrected implementation. | Documentation cannot substitute for executable formulas. Preserve the original description in history, clearly label the new AI-assisted work. |

The revised $137.38 result differs from the original $203.23 through simultaneous changes in forecast construction, discounting, weights, market inputs and the equity bridge. It is not a controlled estimate of the effect of any single correction. It remains sensitive to assumptions and is not independently certified as fair value.

## Source and methodology limitations

The SEC submissions response lists an FY2026 10-K, period ended September 26, 2026, filed November 3, 2026, accession `0000320193-26-000026`. Version 2 must validate that filing's statement coverage before promoting it as the current annual baseline. If validated, the explicit forecast becomes FY2027–FY2031; preserve FY2023–FY2025 for comparison.

Later filings change the FY2025 `OtherAssetsNoncurrent` observation from $83,727 million to $72,634 million. The original annual observation matches the reference. This difference requires a classification/recast investigation, not a silent replacement. Never select each balance-sheet line independently from different filing presentations and then assume the resulting statement is coherent.

The revised model explicitly identifies beta 1.05 and ERP 4.46% as unverified retained assumptions, the credit spread as illustrative, and operating cash reserve as zero. Debt fair value, price, Treasury yield and qualitative statements need their specific dated source checks. Do not describe these inputs as live, fully verified market observations.

The working-capital definition subtracts cash and current securities from current assets and excludes current borrowings from current liabilities. It is understandable but aggregates other current items and omits separate noncurrent operating balances. Document this approximation. A permanent negative working-capital ratio produces funding as revenue grows; show its contribution rather than hiding it.

Operating leases remain in operating costs and are not additionally capitalized in the DCF. Keep the debt definition consistent with this treatment. Avoid double-counting lease obligations or cash assets.

## Course alignment and implementation plan

The supplied accounting notes cover statements, accounting identities, accruals, stockholders' equity, cash flows, current ratio, profit margins, average-asset turnover, and source reliability. The finance notes cover present value, growing perpetuities, capital budgeting, operating cash flow, working capital, market-value WACC, CAPM, and arithmetic versus compound averages. These support the requested model without advanced forecasting or valuation methods. The notes contain shorthand and occasional errors; use them as complexity benchmarks, not authority to reproduce incorrect formulas. Embedded course figures have not received a complete visual review.

1. Preserve the baseline and use the specified development branch. These actions are complete; do not merge to main.
2. Create the local Python 3.12 environment with minimal dependencies. Use ordinary functions, DuckDB and one pipeline entry point. Keep personal settings and reference extracts ignored.
3. Retrieve/cache official facts and filings with identifying User-Agent, conservative pacing, timeout/backoff, accession tracking and explicit fiscal-period selection. Preserve original and later observations. Validate statement components before accepting a filing.
4. Rebuild statements and ratios using verified observations and average opening/closing balances. Export flat, documented CSV tables for Power BI.
5. Implement one transparent five-year operating forecast and consistent FCFF/WACC DCF. Limit scenarios to growth and margin changes. Keep editable documented assumptions and simple sensitivity formulas.
6. Integrate dated market inputs; flag unavailable or stale inputs rather than issuing a misleading current signal.
7. Preserve the reference workbook's recognizable structure and restrained formatting. Recalculate the delivered workbook in Excel and test assumption propagation.
8. Build at most three Power BI pages: Historical Financial Performance; Financial Ratio Analysis; Valuation and Investment Analysis. Use four to six standard, meaningful visuals per page.
9. Add safe refresh and a proposed daily Task Scheduler configuration; seek approval before registration. Keep prior valid outputs on failure.
10. Execute the required financial, refresh and cross-tool tests; document limitations and commit/push each completed milestone.

The initial audit identifies a primary reference and the material corrections. Remaining disclosure verification, classification investigation, market input validation and native Excel recalculation are implementation validation tasks, not completed checks.
