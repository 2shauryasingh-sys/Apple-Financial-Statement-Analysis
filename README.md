# Apple equity investment analysis — Version 2

The primary objective is an evidence-based **BUY, HOLD, or SELL** assessment of Apple. Historical performance, financial health, growth drivers, risks, and intrinsic valuation will support comparison with a dated observed market price. No current Version 2 recommendation has been established.

The [academic reference review](docs/academic-reference-review.md) explains the permitted analytical depth, conflicts and proposed simplifications. The [formula register and assumptions review](docs/formula-register.md) distinguishes supported formulas from approval gaps. The formula sheet is the strict financial-methodology limit; the academic slideshow guides interpretation and communication. The compact ratios, reconciled historical-growth forecasts and simple company DCF bridge are approved. Implementation is continuing; missing valuation inputs remain unresolved. The user-approved numerical rule is BUY at a valuation gap of +15% or more, SELL at -15% or less, and HOLD between; missing essential inputs produce no recommendation.

## Investment summary

The seven-sheet Excel model ends with Forecast and DCF. The December 16, 2026 snapshot estimates $137.83 per share against an observed $326.57, a gap of −57.79%. This preliminary comparison uses fiscal year-end balances and later market observations. Financing changes and securities eligibility remain under review.

Net margin measures profit per sales dollar. Asset turnover measures sales per dollar of average assets. FY2026 ROE was 142.3%, down from 171.4% in FY2025. Buybacks reduce equity relative to what it would otherwise be, magnifying ROE. Actual year-end equity rose from $73.733 billion to $112.093 billion, so ROE alone cannot establish operating strength. The current ratio compares short-term assets and obligations. Borrowing to equity includes interest-bearing debt only.

## Model and data

The equity worksheet reconciles ending balances. A complete roll-forward is pending. A missing separate intangible asset line does not imply a zero balance. Shaded assumption inputs allow overrides. The fixed-note proxy excludes floating-rate and older debt. Power BI will communicate evidence on three pages. Local Python and DuckDB will provide reproducible data and source tracking. Findings will distinguish facts, calculations, assumptions and interpretations, include counterarguments, and state conditions that invalidate the thesis. Private academic materials are not published.

The [development workbook](models/Apple_Investment_Analysis.xlsx) contains historical statements, the five approved ratios, component forecasts, and transparent DCF formulas with missing inputs exposed. Its reported-assets chart corrects the academic example's mislabeled series. Native Excel recalculation and Python reconciliation passed. Financing dates and securities eligibility remain under review.

On 2026-12-16 the user delegated selection of terminal growth. The model uses 2% nominal annual FCFF growth after year five, assuming constant purchasing power at the [Federal Reserve's longer-run PCE inflation objective](https://www.federalreserve.gov/faqs/economy_14400.htm). The Fed sets an inflation objective and makes no forecast of Apple cash flow. Apple's global costs, prices and investment needs can diverge from US inflation.

The approved pre-tax borrowing cost is 5.05%, the issue-value-weighted yield of [Apple's five fixed-rate notes priced November 5, 2026](https://www.sec.gov/Archives/edgar/data/320193/000114036126042173/ny20084621x3_fwp.htm). The model retains full precision. This dated proxy excludes older debt and floating-rate notes. WACC applies the tax adjustment once. The offering size cannot stand in for total debt market value.

The pipeline now retrieves dated AAPL prices and Treasury yields with missing/stale/future-input checks. [Power BI preparation](powerbi/README.md) contains local queries, measures and the three-page specification; Desktop did not expose a targetable window, so no completed report is claimed. [Remaining valuation inputs](docs/valuation-input-review.md) explains the unresolved evidence and separately pending assumptions.

Use the approved latest annual effective tax rate for FCFF and the WACC tax adjustment at full precision. FY2026 tax expense of $27,062 million divided by pretax income of $159,237 million gives 16.9948% displayed. Future effective rates may differ.

The [Yahoo Finance AAPL quote](https://finance.yahoo.com/quote/AAPL/) showed a five-year monthly beta of 1.07 on December 16, 2026 (Eastern time). CAPM multiplies the market risk premium by beta and adds the risk-free rate. The observation does not establish the beta on November 2.

Run `.venv\Scripts\python.exe src/pipeline.py` to retrieve the latest data. The current run's DuckDB database retains earlier beta readings. Cached reads preserve their original timestamps. If Yahoo changes its page or the field is ambiguous, the pipeline flags the failed refresh and retains the previous observation with its age status. To query on Windows without local time-zone packages, use `SELECT retrieved_at AT TIME ZONE 'UTC' AS observed_utc, beta, basis, source_url FROM beta_history ORDER BY retrieved_at`. Excel remains a dated snapshot until refreshed separately.

## Equity risk premium used in CAPM

The December 2026 snapshot uses [NYU Stern's December 1 implied ERP](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/home.htm) of 4.62%, the first published trailing 12-month estimate with adjusted payout. This is an externally estimated input. Its original Treasury rate was 4.96%. The model uses the December 15 Treasury observation of 4.84% with that monthly premium and a beta of 1.07. Cost of equity is 4.84% + 1.07 × 4.62% = 9.7834%. The rate dates differ. Recheck the published monthly estimate before using another month. The pipeline withholds WACC for quotes outside December 2026. The annual historical series remains a comparison.

## Historical equity risk premium

The [NYU Stern annual returns table](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html) provides stock returns including dividends and ten-year Treasury bond returns. The model subtracts each calendar year's bond return from its stock return and averages all complete years. For example, in 2025 stocks returned 17.78% and Treasury bonds returned 7.80%, a difference of 9.98 percentage points. Each year receives equal weight. Using the full available history reduces dependence on any one market cycle and avoids choosing a start date to favor a result. The 98 annual differences for 1928–2025 average 7.03347% using published percentages. With a 4.84% Treasury yield and 1.07 beta, the historical comparison produces a 12.36581% cost of equity. The current 4.84% yield enters CAPM separately. The historical premium is an estimate of future compensation for market risk. Long-term bond prices fluctuate, so their annual returns can be negative.

Run `.venv\Scripts\python.exe src/pipeline.py --update-erp` with Excel closed. Online runs check for the next completed year when due. The Excel option updates the full-precision premium in Assumptions B17 and its date range in D17. The annual observations stay in DuckDB and annual_returns.csv. Other workbook inputs retain their snapshot dates. DuckDB stores annual_returns and market_data. A delayed publication leaves the prior estimate marked stale in the pipeline and prevents the Excel update. No scheduled job has been registered.

## Operating cash flow forecast

The FY2027-2031 model uses the mean of four annual growth rates from FY2022-2026 for PPE depreciation (0.1207%), PPE purchases (-1.44%), operating current assets (8.26%) and operating current liabilities (4.93%). The last two exclude cash, current securities and financing balances under the approved NWC definition. Subtract liabilities from assets, then subtract prior-year NWC to determine the cash investment. Rising NWC uses cash even while its balance remains negative. The forecast increases annual working capital investment from $1.88 billion to $3.84 billion. The projected decline in equipment and property spending reflects the historical average and could understate future reinvestment.

Apple's FY2026 Note 6 reports $4.9 billion of intangible amortization and $20.278 billion of noncurrent intangibles, up from $11.093 billion on the comparative basis. The cash-flow statement does not isolate matching intangible purchases. Current licensed assets already enter operating NWC. The amortization schedule for existing assets excludes future additions. Treating PPE purchases as all investment while adding back full D&A could overstate cash available to investors. See [Apple FY2026 Form 10-K, cash flows and Note 6](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm). The approved FCFF model adds back PPE depreciation only and subtracts PPE purchases and the increase in operating NWC. It assumes reinvestment outside PPE and working capital offsets the remaining D&A. Current license balances stay in NWC. This approximation can overstate cash flow if investment exceeds the assumed offset.

| USD billions | FY2027 | FY2028 | FY2029 | FY2030 | FY2031 |
|---|---:|---:|---:|---:|---:|
| Forecast FCFF | 135.91 | 142.78 | 149.97 | 157.49 | 165.37 |

The December 16 workbook snapshot discounts these cash flows to $568.88 billion. Discounted terminal value adds $1,377.26 billion at 2% growth. The provisional bridge adds $36.305 billion of cash and $100.630 billion of securities and deducts $80.111 billion of borrowing. Dividing by 14.532259 billion shares gives an indicative $137.83 per share. Financing after year-end and the treatment of securities remain under review. The pipeline uses its own dated quote and can differ slightly from this snapshot.

## What drives the valuation gap?

The model grows revenue from $478.83 billion in FY2026 to $616.29 billion in FY2031 at 5.18% annually. Cost of sales, R&D and SG&A remain at their FY2026 shares of revenue (51.21%, 9.56% and 6.22%). This holds gross margin at 48.79%. The model uses FY2026 because it captures Apple’s latest sales mix and infrastructure spending, which a multiyear average would dilute. This choice carries forward both the lowest cost of sales relative to revenue in the five-year history and the highest R&D share. R&D rose from 6.66% of sales in FY2022 to 8.30% in FY2025 and 9.56% in FY2026. Margins could fall if product costs rebound or rise if R&D spending grows more slowly than revenue.

At the same 9.71% WACC and 2% terminal growth, independent expense growth produced $140.99 per share. Holding expense shares constant lowers that figure by $3.16. Higher cost of sales outweighs the savings in projected operating expenses. Applying the 16.9948% tax rate to pretax income fixes net income but leaves FCFF unchanged because operating income already used that rate.

The $326.57 market price is well above the $137.83 estimate. Stronger or longer growth, higher margins, lower reinvestment needs or a lower required return could support a higher price. The price alone cannot isolate investors' growth expectations. About 71% of enterprise value comes from cash flows after FY2031, so the long-run assumptions matter substantially. At the same 9.71% discount rate, closing the gap through growth alone would require stronger cash flows than the forecast delivers. The $0.97 per-share difference between the two debt measures explains less than 1% of the $188.74 price gap.

[Apple's FY2026 filing](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm) attributes the 32% R&D increase to infrastructure, including AI, and headcount costs. Note 6 shows $20.278 billion of noncurrent intangible assets compared with $11.093 billion for FY2025 on the same presentation. The noncurrent balance does not feed FCFF directly. The separate PPE depreciation amounts in [FY2024 Note 5](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm) and [FY2026 Note 5](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm) are reported to the nearest $0.1 billion. Cash Flows row 20 converts those five observations into millions of dollars. The resulting $8,700M, $8,500M, $8,200M, $8,000M and $8,700M represent PPE depreciation alone. Total D&A also includes amortization.

Other income changed sign three times. The 0% growth override holds other income at FY2026's $1.174 billion annually. Forecast net income rises from $138.97 billion to $169.84 billion across FY2027–31. The override does not affect EBIT or FCFF.

## Indicative WACC

WACC weights financing by market value. The model uses $64.0 billion of notes at fair value plus $1.997 billion of short-term commercial paper at carrying value as a market-value proxy. The $65.997 billion estimate applies to September 26, 2026 only. The equity bridge instead uses the balance sheet carrying amount as a simple approximation of outstanding borrowing. It deducts $80.111 billion once, comprising $1.997 billion of commercial paper, $9.906 billion of current term debt and $68.208 billion of noncurrent term debt. Carrying value can differ from the market value of creditors’ claims, which makes this a valuation approximation. Using $65.997 billion there instead would raise the estimate by $0.97 per share, holding WACC and cash flows fixed. See [Apple's FY2026 balance sheet and Note 10](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm). The workbook's December 16 price of $326.57 and fiscal year-end shares give equity of $4,745.8 billion. Weighting the 9.7834% equity cost and after-tax borrowing cost by market value gives 9.7067%. This combines September balances, November bond yields and December market inputs. Subsequent financing and cash use require reconciliation before a current recommendation. The pipeline uses the price from each refresh and withholds this estimate for a different filing.

## Workbook sources

Annual statements and ratio inputs come from Apple’s Forms 10-K for [FY2022](https://www.sec.gov/Archives/edgar/data/320193/000032019322000108/aapl-20220924.htm), [FY2023](https://www.sec.gov/Archives/edgar/data/320193/000032019323000106/aapl-20230930.htm), [FY2024](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm), [FY2025](https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/aapl-20250927.htm), [FY2026](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm). The workbook snapshot uses the [December 16 AAPL quote](https://finance.yahoo.com/quote/AAPL/history/) and the [December 15 ten-year Treasury yield](https://fred.stlouisfed.org/series/DGS10), both from 2026. The pricing sheet and inflation objective linked above support the two valuation assumptions.

The original model, audit work and local infrastructure are retained. The sections below are the preserved **Version 1 historical description**, not the revised objective or a current investment recommendation.

---

> Version 2 development is in progress on `v2-automated-valuation`. The original manual project is preserved at `v1.0-manual-valuation`. The historical description below describes Version 1 and contains methodology issues documented in the [initial model audit](docs/model-audit.md); its valuation is not a current investment conclusion.
>
> Development follows [AGENTS.md](AGENTS.md), with progress and validation in [DEVELOPMENT_CHECKLIST.md](DEVELOPMENT_CHECKLIST.md). Version 2 is AI-assisted reconstruction and development of the original student project. Private reference files, course documents, and local contact configuration are not included.

# Apple Inc. (AAPL) — Financial Statement Analysis & DCF Valuation

A comprehensive financial statement analysis and intrinsic valuation of Apple Inc. using three fiscal years of SEC 10-K filings (FY2023–FY2025). Built entirely in Microsoft Excel, this project covers historical financial data extraction, ratio analysis, and a discounted cash flow (DCF) valuation model.

---

## Project Objective

To assess Apple's financial health across liquidity, profitability, leverage, and efficiency dimensions, and to derive an intrinsic value per share using a DCF model — comparing the result against Apple's current market price to reach a valuation conclusion.

---

## Repository Contents

| File | Description |
|---|---|
| `AAPL_Financial_Statement_Analysis.xlsx` | Full Excel model with all tabs |

### Workbook Tabs

| Tab | Description |
|---|---|
| Income Statement | Three fiscal years of revenue, expenses, and earnings |
| Balance Sheet | Assets, liabilities, and shareholders' equity |
| Statement of Stockholders' Equity | Changes in equity components across three years |
| Statements of Cash Flows | Operating, investing, and financing cash flows |
| Ratio Analysis | Liquidity, profitability, leverage, and efficiency ratios |
| DCF | Free cash flow projections, WACC, terminal value, and intrinsic value |
| Summary | Executive summary of key findings and valuation conclusion |

---

## Data Sources

All financial figures were sourced directly from Apple's SEC EDGAR filings and verified against independent sources.

| Source | Purpose |
|---|---|
| [Apple FY2025 10-K — SEC EDGAR](https://www.sec.gov/ix?doc=/Archives/edgar/data/0000320193/000032019325000079/aapl-20250927.htm#i719388195b384d85a4e238ad88eba90a_187) | Primary source for FY2023, FY2024, and FY2025 financial statements |
| [Apple FY2024 10-K — SEC EDGAR](https://www.sec.gov/ix?doc=/Archives/edgar/data/0000320193/000032019324000123/aapl-20240928.htm) | FY2024 10-K used for cross-referencing term debt note and tax disclosures |
| [Apple FY2023 10-K — SEC EDGAR](https://www.sec.gov/ix?doc=/Archives/edgar/data/0000320193/000032019323000106/aapl-20230930.htm) | FY2023 10-K used for balance sheet cross-referencing |
| [Yahoo Finance — AAPL](https://finance.yahoo.com/quote/AAPL/) | Source for Apple's Beta (1.05) and closing market price ($319.80 as of September 7, 2026) |
| [Damodaran — Country Risk Premiums](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ctryprem.html) | Source for US Equity Risk Premium (4.46%) |
| [MarketWatch — US 10-Year Treasury](https://www.marketwatch.com/investing/bond/tmubmusd10y?countrycode=bx) | Source for risk-free rate (4.778% as of September 7, 2026) |
| [AlphaQuery — AAPL Debt-to-Equity](https://www.alphaquery.com/stock/AAPL/fundamentals/annual/debt-equity-ratio) | Used to cross-verify Debt-to-Equity ratio (confirmed at 1.34 using total debt methodology) |
| [ValueInvesting.io — AAPL](https://valueinvesting.io/AAPL/overview) | Used for ratio verification and contextual benchmarking |

---

## Formulas & Methodology

### Income Statement

| Metric | Formula | Significance |
|---|---|---|
| Gross Profit | `Revenue − Cost of Goods Sold` | Measures profitability after production costs only; reflects manufacturing and service delivery efficiency |
| Operating Income | `Gross Profit − Operating Expenses` | Measures profitability after R&D and SG&A; reflects core operational efficiency before financing costs and taxes |
| Income Before Tax | `Operating Income + Other Income/(Expense)` | Captures the effect of non-operating items such as interest income and foreign exchange on pre-tax earnings |
| EBITDA | `Operating Income + Depreciation & Amortization` | Non-GAAP metric that removes non-cash charges to approximate cash earnings; widely used in valuation and peer comparison |

---

### Balance Sheet

The balance sheet was verified each year using the fundamental accounting equation:

**Total Assets = Total Liabilities + Shareholders' Equity**

All three fiscal years balance, confirming data integrity.

| Item | Significance |
|---|---|
| Current vs. Non-Current Assets | Distinguishes assets convertible to cash within one year from long-term holdings such as PP&E and non-current marketable securities |
| Term Debt (Current & Non-Current) | Apple's formal long-term borrowings; split by maturity to assess near-term repayment obligations |
| Accumulated Deficit | Apple's retained earnings are negative due to aggressive share buyback programs that exceed cumulative net income; this is a deliberate capital allocation strategy, not a sign of financial distress |
| Marketable Securities | Financial instruments held as investments; Apple holds large amounts on both the current and non-current side to generate returns on its substantial cash reserves |

---

### Statement of Stockholders' Equity

Tracks changes in each equity component across the three fiscal years. Beginning balances of each year equal the ending balances of the prior year, confirming continuity.

| Item | Significance |
|---|---|
| Common Stock Repurchased | Apple's most significant use of capital; buybacks reduce share count and inflate per-share metrics such as EPS and ROE |
| Share-Based Compensation | Non-cash expense that increases paid-in capital; partially offsets the dilutive effect of stock awards |
| Other Comprehensive Income/(Loss) | Captures unrealized gains and losses on investments and foreign currency that bypass the income statement |

---

### Cash Flow Statement

| Metric | Formula | Significance |
|---|---|---|
| Free Cash Flow (FCF) | `Cash Generated by Operating Activities + Capital Expenditures` | The cash a company generates after maintaining and expanding its asset base; the primary input for DCF valuation. CapEx is already negative in the model, so addition yields the correct result |

---

### Ratio Analysis

#### Liquidity Ratios

| Ratio | Formula | Significance |
|---|---|---|
| Current Ratio | `Current Assets / Current Liabilities` | Measures ability to cover short-term obligations with all current assets. Apple's ratio below 1.0 across all years is not a red flag given its consistent and substantial operating cash generation |
| Quick Ratio | `(Cash + Marketable Securities + Accounts Receivable) / Current Liabilities` | More conservative liquidity measure that excludes inventory and other current assets; isolates assets most quickly convertible to cash |

#### Profitability Ratios

| Ratio | Formula | Significance |
|---|---|---|
| Gross Margin | `Gross Profit / Revenue` | Percentage of revenue retained after production costs; measures pricing power and cost efficiency at the product/service level |
| Operating Margin | `Operating Income / Revenue` | Percentage of revenue retained after all operating costs including R&D and SG&A; measures overall operational efficiency |
| Net Margin | `Net Income / Revenue` | Percentage of revenue retained as profit after all expenses, taxes, and interest; the full-picture profitability measure |
| Return on Assets (ROA) | `Net Income / Total Assets` | Measures how efficiently management generates profit from the company's total asset base |
| Return on Equity (ROE) | `Net Income / Total Shareholders' Equity` | Measures return generated for shareholders. Apple's unusually high ROE (150%+) reflects its deliberately small equity base due to aggressive share buybacks, not operational abnormality |

#### Leverage Ratios

| Ratio | Formula | Significance |
|---|---|---|
| Debt-to-Equity | `Total Liabilities / Total Shareholders' Equity` | Measures financial leverage and capital structure risk. This model uses total liabilities (more conservative) rather than interest-bearing debt only, producing a higher ratio than some published sources |
| Interest Coverage | N/A | Apple does not separately disclose interest expense in its 10-K filings; it is netted into Other Income/(Expense), net. Calculation was not possible with available data |

#### Efficiency Ratios

| Ratio | Formula | Significance |
|---|---|---|
| Asset Turnover | `Revenue / Total Assets` | Measures how efficiently Apple generates revenue from its asset base. Apple's moderate ratio (~1.1x) reflects large non-operating asset holdings (marketable securities) that suppress the metric relative to pure-play tech peers |
| Inventory Turnover | `COGS / Inventories` | Measures how many times Apple cycles through its inventory per year. Apple's exceptionally high turnover (29–39x) reflects its lean, demand-driven supply chain model |

---

### DCF Valuation

#### Free Cash Flow Projections

| Input | Value | Source/Rationale |
|---|---|---|
| Historical FCF Growth Rate | −0.02% | Compound average of FY2023–FY2025 historical FCF; reflects flat near-term cash generation at Apple's mature scale |
| Projection Period | FY2026–FY2030 (5 years) | Standard DCF explicit forecast horizon |
| Projected FCF Formula | `Prior Year FCF × (1 + Growth Rate)` | Applied consistently across all five projection years using a single input cell |

#### WACC Components

| Input | Value | Formula/Source |
|---|---|---|
| Total Debt | $90,678M | `Current Term Debt + Non-Current Term Debt` from FY2025 Balance Sheet |
| Total Equity | $73,733M | Total Shareholders' Equity from FY2025 Balance Sheet |
| Total Capital | $164,411M | `Total Debt + Total Equity` |
| Weight of Debt | 55.15% | `Total Debt / Total Capital` |
| Weight of Equity | 44.85% | `Total Equity / Total Capital` |
| Cost of Debt | 2.86% | Midpoint of FY2025 effective interest rate range (0.03%–5.75%) from Apple's Term Debt note in the FY2025 10-K |
| Risk-Free Rate | 4.778% | US 10-Year Treasury yield as of September 7, 2026 — MarketWatch |
| Beta | 1.05 | AAPL Beta sourced from Yahoo Finance |
| Equity Risk Premium | 4.46% | US Equity Risk Premium from Damodaran's Country Risk Premium dataset |
| Cost of Equity | 9.461% | `Risk-Free Rate + Beta × Equity Risk Premium` (CAPM) |
| Effective Tax Rate | 15.61% | `Tax Provisions / Income Before Tax` from FY2025 Income Statement |
| **WACC** | **5.57%** | `(Weight of Equity × Cost of Equity) + (Weight of Debt × Cost of Debt × (1 − ETR))` |

#### Terminal Value

| Input | Value | Rationale |
|---|---|---|
| Terminal Growth Rate | 2.50% | Conservative long-run assumption anchored below US nominal GDP growth consensus; reflects Apple's mature scale and market saturation limits |
| Terminal Value Formula | `FY2030 FCF × (1 + Terminal Growth Rate) / (WACC − Terminal Growth Rate)` | Gordon Growth Model; converts the final projected FCF into a perpetuity representing all cash flows beyond FY2030 |

#### Intrinsic Value Per Share

| Step | Formula | Result |
|---|---|---|
| PV of Projected FCFs | `SUM of FCF / (1 + WACC)^n for n = 1 to 5` | $493,582M |
| PV of Terminal Value | `Terminal Value / (1 + WACC)^5` | $2,508,759M |
| Total Enterprise Value | `PV of Projected FCFs + PV of Terminal Value` | $3,002,340M |
| Shares Outstanding | Sourced from FY2025 Balance Sheet (Apple 10-K, p. 1) | 14,773,260 thousands |
| **Intrinsic Value Per Share** | `(Total Enterprise Value × 1,000,000) / (Shares Outstanding × 1,000)` | **$203.23** |

#### Valuation Conclusion

| Metric | Value |
|---|---|
| Intrinsic Value Per Share | $203.23 |
| Market Price (September 7, 2026) | $319.80 |
| Premium to Intrinsic Value | 57.4% |

**Conclusion:** Under conservative assumptions including a near-zero FCF growth rate derived from historical data and a WACC of 5.57%, Apple's stock appears overvalued by approximately 57% relative to its DCF-derived intrinsic value. This premium is partially explainable by qualitative factors not captured in the model — including Apple's brand equity, ecosystem lock-in, Services segment growth trajectory, and consistent capital return program. A more optimistic FCF growth assumption would narrow the gap materially.

---

## Key Findings

- Apple's gross and operating margins consistently expanded from fiscal years 2023 to 2025, reflecting their pricing power and the growth of Apple's services segment
- Free cash flow remained relatively stable between $98–109 billion across the three fiscal years, indicating consistent cash generation with limited near-term growth acceleration
- Apple's inventory turnover remained high across all three years; fluctuations at this level are not indicative of a lack in structural efficiency
- DCF analysis implies Apple's stock trades at a 57.4% premium to an intrinsic value of $203.23 per share under conservative growth assumptions derived from historical data

## Risks & Limitations

- A conservative FCF growth rate of −0.02% based on historical averages may understate Apple's true long-term growth rate, specifically given the previous conclusion regarding their services branch
- Interest expense is not separately disclosed in Apple's 10-K filings, preventing the calculation of the Interest Coverage ratio
- Valuation conclusions are sensitive to WACC and terminal growth rate assumptions — small changes in either metrics provide vastly different intrinsic value estimates

---

## Tools Used

- Microsoft Excel — financial modeling, ratio analysis, DCF valuation
- SEC EDGAR — primary financial data source
- Damodaran Online — equity risk premium
- MarketWatch — risk-free rate
- Yahoo Finance — Beta and market price

---

## Author

Shaurya  
Finance — Corporate Financial Management  
Virginia Tech, Pamplin College of Business  
Expected Graduation: May 2028
