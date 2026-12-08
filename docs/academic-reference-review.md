# Academic reference and investment objective review

> Approval update, 2026-12-07: the user approved decisions A/B/C: the five compact ratios with average assets/equity; historical-growth component forecasts with reconciled accounting subtotals; and the documented company DCF/operating-NWC/enterprise-to-equity bridge without reserve, spread, or discretionary adjustments. Routine accounting and approved algebra may proceed. Historical “gap” labels below preserve the audit record and are resolved only for this approved scope. Other ratios and unverified inputs are not approved by this update. Subsequent explicit approval authorizes only the +/-15% numerical recommendation rule; missing inputs still mean unavailable. Historical proposal labels below are retained as audit history, not current approval status.

Review date: 2026-12-07. Documentation milestone only; no material model change implemented. Private sources remain local and read-only. Source facts about the example company are academic examples, not verified current market evidence.

## Complete reference review

Reviewed all six formula-sheet pages (extracted text and page images), all 37 slideshow pages (PowerPoint-rendered images), all available speaker notes, and the two embedded Excel workbooks. Extracted artifacts remain ignored locally. No reference was edited. The sheet governs calculation authority; the slideshow governs depth and communication within that limit. Course notes cannot independently authorize an extension.

| Reference coverage | Methods actually demonstrated |
|---|---|
| Formula sheet p.1 | Discounting, annuities, perpetuities, growing cash flows, growth-rate rearrangements, periodic/effective rates |
| p.2 | Bond pricing and YTM, dividend stock valuation including nonconstant growth |
| p.3 | NPV, IRR, payback, incremental project cash flow, EBIT-based project taxes, depreciation, NWC = CA - CL, capital spending and disposal taxes |
| p.4 | Dollar/percentage returns, arithmetic means, compound growth, inflation, historical variance and standard deviation |
| p.5 | Expected returns and risk, portfolio weights/beta, CAPM, after-tax YTM, market-value WACC |
| p.6 | Timing, precision, annual rates, constant discount rates, market value, r > g, arithmetic means |
| Slides 1-4 | Company context, management strategy, two-year results, growth and import/tariff uncertainty |
| Slide 5 and embedded forecast sheets | Five-year projections using each line item's arithmetic mean of four annual growth rates; next amount = previous amount × (1 + mean growth) |
| Slides 6-8 | Five-year stock-price chart alongside revenue/net-income trends; visual comparison, no demonstrated causal model |
| Slides 9-13 | Industry trends, business drivers, innovation, competition/regulatory risk; narrative reasoning without scores |
| Slides 14-23 | Two competitors, statements, market-capitalization/price charts, revenue, purported assets, and net income comparisons |
| Slides 24-27 | Historical revenue and net-income trend interpretation. Embedded Time Series Analysis also computes changes, annual growth and four-period CAGR |
| Slides 28-35 | Net profit margin, asset turnover, equity multiplier, ROE, and qualitative DuPont decomposition into profitability, efficiency, leverage |
| Slide 36 | BUY based on revenue growth, profitability, performance, growth opportunities, scale; competition, legislation and financing risks listed |
| Slide 37 | Closing; no additional method |

Embedded forecast references: company Growth Rate sheets B5:E11 calculate annual changes and F5:F11 arithmetic averages; Forecasted IS Accts B5:G11 carry the mean forward for five years. This is verified formula content, not a guess from the slide image. Embedded ratio template cells are blank; chart labels and slide 4 values indicate ending-balance ratios. They do not establish average-balance conventions. Market capitalization and price comparison slides do not supply a reproducible valuation calculation, valuation date, or an intrinsic-value-to-price decision rule. No WACC/DCF, terminal growth, probabilities, numerical BUY/HOLD/SELL thresholds, or weighted qualitative scoring is demonstrated.

## Discrepancies and financial safeguards

1. **Ratios and DuPont:** demonstrated in slides 28-35 but absent from the formula sheet. The existing revised Apple workbook/draft uses average assets and equity; the slideshow's displayed ratios use ending balances. Do not silently choose between them. Proposed simple option: retain average-balance Apple ratios, explicitly approved and labeled, and omit new DuPont unless requested. Ending-balance versions are a possible academic-alignment alternative, with consistent denominators throughout.
2. **Forecast construction:** the embedded example independently grows revenues, costs, gross profit and net income. Independent subtotal forecasts need not reconcile. Preserve historical growth logic but propose forecasting component lines and calculating subtotals, rather than copying this inconsistency. Historical averaging is demonstrated; choosing the history window and applying a forecast remains an assumption requiring clear registration.
3. **Asset chart error:** slide 22/embedded Asset Comparison uses figures matching revenue (for example the same company/year values as its sales table). Do not reproduce a mislabeled asset comparison.
4. **Valuation evidence:** slides 19-20 show market-capitalization/price comparisons without a traceable valuation model. Market capitalization and nominal share-price comparisons do not establish intrinsic cheapness. Do not copy these charts as valuation proof or infer an absent discount rate.
5. **Leverage interpretation:** assets/equity reflects total liabilities relative to equity, not solely interest-bearing borrowing. The slideshow's debt language needs that distinction. ROE is an accounting ratio, not an investor's realized stock return. Correlated price/earnings trends do not establish causation.
6. **Formula-sheet ambiguities:** p.3's relevant-cost line repeats revenue wording; p.4 labels a divided percentage expression as dollar return; p.5's final E/P/D line describes weights despite labeling values. Use the internally consistent general incremental-amount, explicit percentage-return, and explicit WACC definitions; flag any material ambiguity before implementation rather than reproduce a dimensional error.
7. **Company DCF:** project cash-flow formulas are provided, but a company-specific operating NWC definition and enterprise-to-equity cash/securities bridge are not. These need explicit approval; no cash reserve or arbitrary spread is permitted. Bond YTM is provided, but missing aggregate debt-yield evidence cannot be replaced with a discretionary spread or a rate-range midpoint.

## Scope review and deliverable alignment

| Work | Disposition and investment purpose |
|---|---|
| Preserved original, SEC source checks, local Python environment, cache/provenance, DuckDB draft | Retain. Reliable reported evidence supports every recommendation. No restart or new infrastructure needed. |
| Draft statements and 13 ratios | Preserve as unapproved draft. Financial authority review is pending; passing arithmetic tests does not authorize methodology. Component reconciliation is incomplete, including the newly identified noncurrent intangible-asset classification. |
| Historical performance | Show revenue, income and cash-flow trends with explanations and implications for future earning capacity. Avoid duplicating the same evidence in multiple charts. |
| Ratios | Propose a compact subset: net margin, asset turnover, ROE, current ratio and borrowing/equity. Explain profitability, efficiency, liquidity and financing risk. All require off-sheet approval; remaining ratios stay optional, not automatically developed. |
| Forecast/DCF | Retain as a supporting objective, pending approved company cash-flow application and sourced inputs. No automated recommendation from the existing draft results. |
| Spread, cash reserve, risk adjustments, weighted scores | Exclude from proposed model. No numerical substitute invented. |
| Scenario probabilities, broad scenario grids, large sensitivity tables, extra ratios, regression beta, peer valuation models | Defer/omit unless demonstrably necessary and separately approved. A method appearing on the sheet alone is not a reason to add it. |
| Peer context | Use concise verified competitive context where material; do not build a multi-company data platform or duplicate the slideshow's many peer charts. |
| Excel | Keep transparent statements/approved calculations. Final existing Summary worksheet becomes the investment conclusion: thesis, evidence, counterarguments, intrinsic value, dated price, risks, invalidation conditions and recommendation. |
| Power BI | Historical Financial Performance; Financial Ratio Analysis; Valuation and Investment Analysis. At most three pages, restrained standard visuals; each visual must help answer an investment question. |
| README | Explain the decision process and evidence first; methods, reproducibility and limitations support it. Historical Version 1 conclusion remains clearly labeled, not reused as a current recommendation. |

Every material conclusion will distinguish reported fact, calculated metric, assumption, and interpretation. Missing valuation evidence must be labeled unresolved rather than automatically converted into HOLD. The completed recommendation must weigh supporting evidence and counterarguments without arbitrary scores or a predetermined result.

## Decisions needed before financial implementation

- **A — Ratio authority and denominators:** approve the compact subset above, using average assets/equity for turnover/ROE, or clarify that the slideshow's ending balances must govern. DuPont remains omitted unless explicitly authorized.
- **B — Forecast integrity:** approve historical-average growth for selected component lines with calculated, reconciled subtotals, rather than independently projecting totals as the example does. Specify the exact retained drivers/history in the register before execution; no unsupported numeric assumptions are preapproved.
- **C — DCF application:** approve a simple company cash-flow application with explicitly defined operating NWC and equity = enterprise value + nonoperating cash/securities - borrowing, with no reserve. Cost-of-debt evidence and terminal-growth rationale remain unresolved inputs even if this structure is approved. Alternatively clarify a different permitted valuation approach; do not silently switch to dividend valuation merely because it appears on the sheet.

No approval is inferred from silence. This review is the requested governance summary before material changes. Recommendation thresholds and any further discretionary input require separate explicit approval when a concrete proposal is available.

## Decision resolution

The user approved A/B/C and subsequently the +/-15% numerical rule on 2026-12-07. These decisions supersede pending labels in the historical review. The slideshow remains a complexity ceiling, not an instruction to replicate errors. Source exports now separate actual assets from revenue; the final Power BI asset visual must bind only to historical_assets.total_assets_usd. No original academic file was changed.
