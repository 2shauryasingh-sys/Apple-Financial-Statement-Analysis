# Local Power BI report preparation

Status: queries, measures and report specification prepared. No PBIX or functioning report is claimed. Desktop package 2.160.1233.0 was located, but launch through Computer Use exposed no targetable window; the follow-up window inventory also returned none. M/DAX have been reviewed against the source schema and Microsoft documentation, but have not run in the Power BI engine.

## Import and model

1. Run the local Python pipeline successfully. In Desktop create a text parameter `ProjectRoot` with the local repository folder. Keep that machine-specific value out of public documentation.
2. Add a blank query named `ModelQueries`. Paste ModelQueries.m into Advanced Editor and disable its load.
3. Create six reference queries named Statements, Ratios, Forecasts, MarketData, Years and RunStatus. Each expression is `= ModelQueries[Statements]`, substituting its corresponding record field.
4. Enable load for these six queries and Close & Apply. Create one-to-many, single-direction relationships from Years[fiscal_year] to Statements[fiscal_year], Ratios[fiscal_year] and Forecasts[fiscal_year]. Leave MarketData and RunStatus disconnected.
5. Add measures.dax definitions individually as measures. Years is unique per fiscal year. Statements is one row per fiscal year/metric (opening rows excluded). Ratios is one row per year/approved ratio. Forecasts is one row per base-case year/metric. MarketData is one current-or-cached observation per metric. RunStatus is one completed pipeline run.
6. Use fiscal_year as an integer categorical year, not an automatic calendar hierarchy. Ratios and balance-sheet amounts must not be summed across years. Measures return blank for multiple-year totals. Show null as unavailable, never zero. Amounts in source CSV are USD; measures divide by one million once.

## Three pages only

| Page | Standard visuals and bindings | Investment question |
|---|---|---|
| Historical Financial Performance | Revenue/net-income line chart; operating-cash-flow line chart; reported-assets line chart; statement matrix by fiscal year | Is operating performance improving, and what resources support it? |
| Financial Ratio Analysis | Five small line charts: net margin, turnover, ROE, current ratio, borrowing/equity | What do profitability, asset use, liquidity and borrowing imply for financial health? |
| Valuation and Investment Analysis | Dated market-price card/table; forecast revenue/operating-income line chart; valuation-status card; concise thesis/risks text area | Does intrinsic value and business evidence support an investment decision? |

Sort all fiscal-year axes ascending. Label forecasts explicitly; do not blend them with actual values without distinct series labels. Use a white background, standard font, restrained blue/grey palette and no decorative visuals. Ratio charts share years but retain separate percentage/multiple axes. Use at most one useful year slicer. Price is a separately dated observation and must not appear to change with the fiscal-year selection.

The asset chart must bind `Total assets (USD millions)`, whose filter is `Statements[metric] = "assets"`. Do not bind revenue. This corrects the academic example's mislabeled asset series. The same correction is already implemented and verified in the development Excel chart.

Keep the valuation-status card visible while source inputs are unresolved. Do not create an intrinsic-value card showing zero, infer HOLD from missing results, or substitute an analyst consensus rating. The eventual recommendation uses only the approved +/-15% rule, alongside the documented evidence and uncertainty. Add completed valuation fields to this page when the pipeline produces validated results; no extra page is needed.

## Required engine validation before calling the report complete

- Confirm source row counts and key uniqueness against the current run. A year filter must reach all three yearly tables without multiplying rows.
- Compare all five ratios with the Excel Ratio Analysis sheet. Verify missing opening balances remain blank.
- Verify assets against Balance Sheet reported-total controls, not sales; FY2026 is 404,548 USD millions in the verified current run.
- Compare source and forecast values for first/middle/last years. Multi-year totals must not add ratios or balance-sheet snapshots.
- Verify stale price data produces a blank numeric card with its status shown in a companion table. Retain observation and retrieval dates.
- Save locally as Apple_Investment_Analysis.pbix only after successful loading and visual checks. Desktop refresh is separate from Python refresh; no cloud service or sign-in is required by this design.

Sources for implementation syntax: [Csv.Document](https://learn.microsoft.com/en-us/powerquery-m/csv-document), [Json.Document](https://learn.microsoft.com/en-us/powerquery-m/json-document), [SELECTEDVALUE](https://learn.microsoft.com/en-us/dax/selectedvalue-function-dax), [CALCULATE](https://learn.microsoft.com/en-us/dax/calculate-function-dax). These references verify syntax concepts, not execution in the user's report.
