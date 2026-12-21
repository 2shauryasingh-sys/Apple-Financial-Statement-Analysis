# Apple investment analysis in Power BI

Open the local `Apple_Investment_Analysis.pbix` in Power BI Desktop. From a clone, keep both Apple project folders beside [Apple.pbip](Apple.pbip), open the project and select **Home > Refresh** to populate the three embedded tables. Use **File > Save as** and choose Power BI file (.pbix) for a standalone copy.

| Page | Investment question |
| --- | --- |
| Historical Financial Performance | Did cash flow recover alongside sales and earnings? Compare FY2022 through FY2026 with reported total assets. |
| Financial Ratio Analysis | How did profitability, efficiency, liquidity and leverage change? ROE and turnover begin in FY2023 because opening balances are unavailable for FY2022. |
| Valuation and Investment Analysis | Do the five forecast years justify the observed price? The December 16, 2026 model puts intrinsic value at $137.83 against $326.57. The preliminary SELL remains subject to the financing and securities review. |

## Data and refresh

The [model](Apple.SemanticModel/model.bim) contains the active Power Query tables and DAX measures. History and Outlook each have one row per fiscal year. Valuation has one dated row. The tables stay separate so historical selections cannot change the dated price. SELECTEDVALUE avoids adding ratios across years. Statement and forecast amounts are in USD billions. Prices are USD per share.

The [builder](../tools/build_powerbi.py) reads cached Excel results. The standalone ModelQueries.m and measures.dax describe a separate CSV workflow and are unnecessary for this report. Desktop refresh reloads the embedded snapshot. It does not fetch a new quote or follow pipeline updates.

To regenerate the original project, close it and run `.\.venv\Scripts\python.exe tools/build_powerbi.py` from the repository root. This rewrites report definitions. For a new date, first recalculate the workbook, review the date guard and update the commentary and threshold result. Refresh the reopened project, compare all pages against Excel and the corresponding pipeline exports, then save a new local PBIX. Only the editable project is tracked.

For a new dated local copy use [the integrated refresh](../docs/setup.md#local-report-refresh). The generated project reads the recalculated copy and displays that run's quote date and indicative signal. Open it and choose **Refresh** to load its embedded tables. The original PBIX stays on December 16.
