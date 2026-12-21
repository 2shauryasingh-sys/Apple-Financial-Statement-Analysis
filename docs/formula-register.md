# Formula register and assumptions review

> Approval update, 2026-12-07: the user approved decisions A/B/C: the five compact ratios with average assets/equity; historical-growth component forecasts with reconciled accounting subtotals; and the documented company DCF/operating-NWC/enterprise-to-equity bridge without reserve, spread, or discretionary adjustments. Routine accounting and approved algebra may proceed. Historical “gap” labels below preserve the audit record and are resolved only for this approved scope. Other ratios, unverified inputs, and the proposed numerical recommendation threshold are not approved by this update.

Status: authority audit, 2026-12-07. No Version 2 Excel workbook has been authored. Locations below refer to the revised private reference workbook (R), the original workbook family (O), or proposed sections explicitly marked unbuilt. Repeated year/scenario cells share the same calculation definition. Source page references are to the six-page formula sheet, not invented equation numbers. Course support does not establish input reliability.

**Supported** means the mathematical formula appears on the sheet or is basic algebra from it; it does not automatically approve an economic assumption or company-specific application. **Gap** requires explicit approval. **Reject** means a known incorrect or prohibited treatment. The private cell inventory remains local; this public register does not reproduce private workbooks or course material.

## Financial calculations

| ID / calculation | Formula and inputs | Sheet authority / decision | Excel location / draft location |
|---|---|---|---|
| F01 Statement totals and reconciliation | Assets - liabilities - equity; revenue - costs - gross profit; pretax - tax - net income; CFO + CFI + CFF - cash change; equity - contributed capital - retained earnings - OCI | Basic reported-statement checks, not valuation assumptions; accounting identities absent from sheet. Retain source reconciliation; do not mistake missing components or FX for zero | R/O statement worksheets; src/financials.py validate_year |
| F02 Annual growth | X(t)/X(t-1) - 1 | p.1 growth rearrangement, supported for positive comparable values; do not silently apply across zero/sign changes | R DCF C32:D32, C51:D51; O growth rows (original reversed signs rejected) |
| F03 Multi-year growth | (X(end)/X(start))^(1/n) - 1 | p.1 growth; p.4 compound growth, supported with valid domain | Proposed historical analysis, unbuilt; slideshow embedded Time Series Analysis B22:D24 |
| F04 Historical mean growth | Sum of annual growth / count | p.4 arithmetic mean, p.6 mean convention; forecasting use/history window is an assumption | R Assumptions B18; slideshow Growth Rate F5:F11 |
| F05 Future amounts | X(t) = X(t-1) × (1+g) | p.1 growth, supported arithmetic; g selection and independent subtotal forecasts not automatically approved | R DCF forecast columns E:I; slideshow Forecasted IS Accts C5:G11 |
| F06 Current ratio | CA / CL | Gap: no ratio formula on sheet | R/O Ratio Analysis B3:D3; draft current_ratio |
| F07 Quick ratio | (cash + current securities + trade receivables) / CL | Gap: definition not on sheet; omit from compact proposal unless needed | R Ratio Analysis B4:D4; draft quick_ratio |
| F08 Gross margin | Gross profit / revenue | Gap | R Ratio Analysis B7:D7; draft gross_margin |
| F09 Operating margin | EBIT / revenue | Gap; also forecast-driver assumption | R Ratio Analysis B8:D8; DCF row33; draft operating_margin |
| F10 Net profit margin | Net income / revenue | Gap, although slideshow 28 demonstrates it | R Ratio Analysis B9:D9; draft net_margin |
| F11 ROA | Net income / average assets | Gap; average = (opening + closing)/2 | R Ratio Analysis B10:D10; draft return_on_assets |
| F12 ROE | Net income / average equity | Gap; slideshow 31 uses ending-balance presentation | R Ratio Analysis B11:D11; draft return_on_equity |
| F13 Borrowing/equity | (commercial paper + current term debt + noncurrent term debt) / equity | Gap; do not label liabilities/equity as borrowing/equity | R Ratio Analysis B14:D14; draft debt_to_equity |
| F14 Liabilities/equity | Total liabilities / equity | Gap; redundant for compact proposal, omit from intended outputs | O debt-label issue; draft liabilities_to_equity |
| F15 Interest coverage | EBIT / interest expense | Gap; missing current interest expense means unavailable, not zero | R Ratio Analysis B15:D15; Assumptions B57:B58; draft interest_coverage |
| F16 Asset turnover | Revenue / average assets | Gap; slideshow 29 uses revenue/assets, ending balance | R Ratio Analysis B18:D18; draft asset_turnover |
| F17 Inventory turnover | Cost of sales / average inventory | Gap; omit from compact proposal unless decision-relevant | R Ratio Analysis B19:D19; draft inventory_turnover |
| F18 Equity multiplier / DuPont | Assets/equity; ROE = (NI/revenue) × (revenue/assets) × (assets/equity), with consistent balance convention | Gap: slideshow 30-35, absent from sheet; do not add automatically | No Apple implementation; proposed only |
| F19 Reported cash-flow subtotal | Reported CFO - positive PPE purchases | Gap as a company FCF definition; not the sheet's project OCF. Do not discount this at WACC as though it were unlevered cash flow | R DCF rows48:50; O DCF cash flow; draft free_cash_flow_margin additionally divides by revenue |
| F20 Effective tax rate | Reported tax expense / pretax income | Gap as estimate of future operating tax rate | R Assumptions B19; DCF D12 / row35 |
| F21 Project EBIT / taxes / NI | Revenue - costs - depreciation; taxes = EBIT × Tc; NI = EBIT - taxes | p.3 explicit project formulas, supported; company application must reconcile disclosed EBIT and avoid subtracting D&A twice | R DCF rows34:36 |
| F22 Project operating cash flow | Project NI + depreciation | p.3 supported; company D&A including amortization requires explicit application, not substitution for reported CFO | R DCF rows36:37 feeding row43 |
| F23 NWC and change | CA - CL; ending NWC - opening NWC | p.3 explicit; supported definition | Proposed sheet-faithful NWC; not R's operating NWC |
| F24 Operating NWC | CA - cash - current securities - (CL - CP - current term debt); change year over year | Gap: exclusions change the sheet definition. Simple company application proposed, not implemented | R DCF rows39:40; Assumptions B23, B54 |
| F25 Capital spending | Investment purchases - net asset-sale proceeds | p.3 supported; using PPE purchases alone requires checking material disposals | R DCF row38 |
| F26 Project cash flow / company FCFF | EBIT(1-Tc) + depreciation - change NWC - capital spending | Combination of p.3 formulas. Company scope, D&A and NWC choices are gaps | R DCF rows41,43; no Version 2 implementation |
| F27 D&A/capex/NWC drivers | Historical item / revenue; forecast item = forecast revenue × driver | Gap: percentage-of-sales forecast methodology not stated on sheet; original R proposal, not slideshow's line-growth method | R Assumptions B21:B23; DCF rows37:39 |
| F28 CAPM | RE = Rf + beta × (E(RM)-Rf) | p.5 explicit. Observed input sources/dates and ERP estimation method required | R DCF D11; Assumptions B8:B10,B27 |
| F29 Debt yield and after-tax cost | Solve bond PV for periodic r; RD = r × payments/year; after-tax RD = RD(1-Tc) | pp.2,5 supported. Rf + arbitrary spread, rate-range midpoint, interest/average debt proxy not approved | R Assumptions B11,B26; DCF D10 |
| F30 Market values and weights | E = shares × price; V = E+P+D; weights E/V,P/V,D/V | p.5 WACC and p.6 market-value convention, supported; avoid sheet's mislabeled final weight line | R Assumptions B28:B30; DCF D5:D9 |
| F31 WACC | (E/V)RE + (P/V)RP + (D/V)RD(1-Tc) | p.5 explicit; omit preferred term only if no preferred capital | R DCF D13; reject O book-equity weighting |
| F32 Cash-flow discounting | PVt = Ct/(1+r)^t; sum PVs | pp.1,3 supported; matched rate/cash-flow basis required | R DCF rows44:46,D16; reject O D16 summing undiscounted flows |
| F33 Terminal value and its PV | C(n+1)/(r-g), then discount by (1+r)^n | p.1 supported, p.6 r > g; numeric g is not provided by formula | R DCF D14:D17, terminal column J |
| F34 Enterprise value | Sum forecast PV + terminal PV | p.1 sum of cash-flow PVs; company cash-flow scope must be approved | R DCF D18 |
| F35 Equity bridge | EV + nonoperating cash/securities - borrowing | Gap: not on sheet; propose no reserve, consistent asset/CF perimeter and dates | R DCF D23:D26; reject reserve assumption D25 |
| F36 Per-share value | Equity value / outstanding common shares | Algebra of p.5 market value; equity bridge remains gap, use consistent units | R DCF D19:D20; reject O enterprise value divided directly by shares |
| F37 Value/price comparison | Intrinsic value / observed price - 1; distinguish price/value - 1 | Basic comparison; p.4 return formula is not authorization to call same-date valuation gap a realized/expected total return. Approve labeling/application | R DCF D21,D27:D28; Summary |
| F38 Recommendation rule | Evidence-based BUY/HOLD/SELL; no numeric rule implemented | Slideshow 36 supports narrative conclusion, not a 15% band, score or probability | Proposed final Summary, unbuilt; config.example.json decision_threshold remains legacy/unapproved |
| F39 Scenarios/sensitivity | Re-evaluate approved formulas with documented alternate inputs | No authority for arbitrary shocks/probabilities. Defer expansive scenario grids | Proposed only, unbuilt |
| F40 Presentation/unit arithmetic | USD to millions, shares to millions, links and totals | Basic scaling, not added financial methodology; preserve full internal precision p.6 | Statement/DCF/Assumptions conversion cells and Summary links |

## Assumptions: retained candidates and disposition

No legacy numerical forecast or market assumption is approved merely because it appears below. Reported facts are retained only with their dates, units and verified provenance.

| Input or assumption | Formula/source and location | Justification and coursework support | Disposition |
|---|---|---|---|
| Five forecast years, annual end-period discounting | User scope; slideshow 5; p.1 timing; R DCF E:I | Simple demonstrated horizon; timing must match cash flows | Retain horizon, not arbitrary growth inputs |
| Revenue growth | Mean historical annual growth, R Assumptions B18 (legacy 4.22375%) | pp.1,4 arithmetic and slideshow embedded growth sheets support calculation; period selection affects outcome | Candidate; refresh history and approve forecast application |
| Operating margin | Latest EBIT/revenue, R B20 (legacy 31.9708%) | Observable historical ratio but constant forecast margin not on sheet or established by slideshow | Pending; compare simplest reconciled component-growth proposal |
| Tax rate | Latest tax/pretax, R B19 (legacy 15.6100%) | Historical evidence, but not necessarily future operating tax rate; p.3 permits a given Tc, not this estimator | Pending; disclose unusual tax years without inventing normalization |
| D&A, capex, operating NWC/revenue | Latest ratios, R B21:B23 | Observable inputs; constant percentage-of-sales application not sheet-authorized | Pending, not retained as approved forecast drivers |
| Risk-free rate | Dated observable government yield; R B8 legacy 4.2% | CAPM p.5 needs Rf; maturity/date selection documented | No carry-forward of unverified value |
| Beta | R B9 legacy 1.05, source not verified | CAPM p.5 uses beta; regression estimation not on sheet | Obtain traceable beta or disclose missing; no new regression model |
| Market premium | E(RM)-Rf; R B10 legacy 4.46% | p.5 permits ERP, not arbitrary calibration | Missing reliable sourced basis; do not invent |
| Debt cost | Bond YTM pp.2,5; R B26 legacy Rf + 0.5% | Disclosed borrowing data alone must cover actual instruments; a range is insufficient | Reject spread and midpoint. Aggregate usable YTM still unresolved |
| Debt market value | Disclosed term fair value + CP, R B28:B29 | p.5 market weights; CP carrying value proxy must be disclosed/approved if market value unavailable | Conditional on consistent date and proxy authority |
| Equity value and shares | Price × period-appropriate shares, R B30 / DCF D19 | p.5 algebra; distinguish point-in-time shares from weighted-average EPS shares | Retain observed inputs when sourced and dates aligned |
| Terminal growth | R B14 legacy 2.5% | p.1 permits g, p.6 requires r > g; neither sets 2.5% | Not approved; historical growth cannot automatically continue forever |
| Cash/securities bridge | Disclosed balances, R DCF D23:D26 | Simple proposed reconciliation; no sheet formula for scope adjustment | Approval gap; verify no double counting |
| Operating cash reserve | R B15 / DCF D25 legacy zero | Separate reserve assumption prohibited by user | Remove from intended design, rather than estimate a reserve |
| SBC/lease/risk adjustments | No new adjustments implemented | No sheet authority or demonstrated need | Do not add discretionary adjustments |
| Forecast scenarios, 15% decision band | Earlier scope/configuration | Neither reference establishes values or a numerical decision rule | Defer; threshold not authorized for recommendation |
| Freshness/timeouts/cache windows | Local pipeline configuration | Technical reliability settings, not financial assumptions | Retain within existing minimal infrastructure scope |

## Audit disposition

The four reference workbooks and existing draft ratio functions have been reviewed at calculation-family level against the sheet. The original errors remain errors: reversed growth signs, undiscounted cash-flow sums, book-equity WACC weights, mixed cash-flow/rate basis, mislabeled leverage, and absent equity reconciliation. The revised workbook fixes some arithmetic but does not authorize its spread, forecast ratios, operating-NWC exclusions, reserve, or terminal growth. No numeric replacement is silently approved.

The 13 draft ratios all lack explicit formula-sheet references; keep them as local draft evidence, not released outputs. Existing technical tests validate arithmetic only. The pipeline's earlier local output is provisional, not an approved valuation or investment recommendation. Source validation and complete accounting component coverage still need work. Preserve the original workbooks; no financial workbook changes made during this review.

Before authoring Version 2, assign exact cells to each approved calculation and input in this register. Keep Summary as the final investment worksheet. Future newly requested calculations must be registered before implementation; a blank authority reference blocks financial release.

## Implemented approval update

The user's explicit approval resolves F06, F10, F12, F13 and F16 for the five-ratio output set. Average assets/equity are used for turnover/ROE; borrowing/equity uses period-end balances. F01 routine accounting reconciliation is authorized. F04/F05 use the arithmetic mean of four annual growth rates from the five available fiscal years for each independent income-statement component. F21 accounting subtotals are calculated from components. Sign-changing other income has no extrapolated value; dependent pretax/net-income forecasts remain unavailable. No averaging-window override, normalized earnings adjustment or fabricated zero was introduced.

F24/F26/F35 company cash-flow application and the simple equity bridge are approved. src/valuation.py implements the formulas but does not supply invented production inputs. Capital-spending coverage, aggregate debt yield, market inputs and terminal growth require source completion before a current intrinsic value can be released. F38 now uses the explicitly approved +/-15% rule: BUY at or above +15%, SELL at or below -15%, HOLD between; missing essential inputs yield unavailable. This judgment threshold is not claimed as a formula-sheet fact.

Technical locations: src/financials.py contains the five ratios and accounting checks; src/valuation.py contains historical growth, reconciled subtotals, operating NWC, FCFF, CAPM/WACC, discounted value and recommendation; src/pipeline.py exports the source-backed statements, ratios, forecast assumptions and component forecasts. Exact Version 2 Excel cells remain unassigned until workbook authoring; no cells are fabricated here.

## Current operating forecast

Forecast cost of sales, R&D and SG&A as the latest annual shares of revenue. For FY2026 these are 51.21%, 9.56% and 6.22%. Revenue grows at the arithmetic mean of the four historical growth rates (5.18%). Forecast tax expense equals pretax income times the same effective tax rate used for FCFF and WACC. This supersedes independent cost and tax growth. Assumptions B6:E8 divides each historical expense by same-year sales. F6:F8 selects the latest year. G6:G8 accepts optional percentage overrides. H6:H8 drives Forecast and DCF rows 6, 9 and 10 multiplied by row 5. Row 16 equals row 15 times Assumptions B19. Row 17 subtracts row 16 from row 15. Rows 20 and 59 retain the EBIT tax basis. These are accounting relationships and the approved tax application on formula sheet pp. 3 and 5. Earlier independent growth and comparison-only descriptions are superseded.

## December 2026 forecast revision

The December 2026 snapshot uses [NYU Stern's December 1 implied ERP](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/home.htm) of 4.62%, the first published trailing 12-month estimate with adjusted payout. This is an externally estimated input. Its original Treasury rate was 4.96%. The model uses the December 15 Treasury observation of 4.84% with that monthly premium and a beta of 1.07. Cost of equity is 4.84% + 1.07 × 4.62% = 9.7834%. The rate dates differ. Recheck the published monthly estimate before using another month. The pipeline withholds WACC for quotes outside December 2026. The annual historical series remains a comparison. Assumptions G17 and H17 hold the premium and publication date. Forecast and DCF B29 applies CAPM (sheet p. 5), B33 weights the cost and B43 links the result to valuation. The published monthly estimate supersedes B17 as the active premium. No implied-return model was introduced.

Other income changed sign three times. The 0% growth override holds other income at FY2026's $1.174 billion annually. Forecast net income rises from $138.97 billion to $169.84 billion across FY2027–31. The override does not affect EBIT or FCFF. Assumptions G9 overrides the unavailable historical mean in F9. H9 supplies Forecast and DCF B14:F14. Rows 15 and 17 calculate accounting subtotals. The flat assumption uses the latest reported amount without extrapolating sign flips. This supersedes earlier pending and unavailable entries.

## Approved FCFF implementation, 2026-12-17

The approved FCFF model adds back PPE depreciation only and subtracts PPE purchases and the increase in operating NWC. It assumes reinvestment outside PPE and working capital offsets the remaining D&A. Current license balances stay in NWC. This approximation can overstate cash flow if investment exceeds the assumed offset. This supersedes the provisional D&A and additional investment entries below. Cash Flows B20:F20 holds annual us-gaap:Depreciation from the PPE notes. Forecast and DCF row 47 links those values. Assumptions B49:F49 computes growth and its mean of 0.120678%. Forecast and DCF rows 54 and 55 feed rows 21 and 22. Row 24 = row 59 + row 21 − row 22 − row 23 (formula sheet p. 3). No separate amortization adjustment enters row 60. Rows 35–43 provide an indicative DCF. The December 18 revision moves the price comparison and summary to README.md. Earlier Summary cell references are historical. The recommendation rule remains in Python.

## Five-year operating cash flow drivers, 2026-12-17

The FY2027-2031 model uses the mean of four annual growth rates from FY2022-2026 for D&A (5.01%), PPE purchases (-1.44%), operating current assets (8.26%) and operating current liabilities (4.93%). The last two exclude cash, current securities and financing balances under the approved NWC definition. Subtract liabilities from assets, then subtract prior-year NWC to determine the cash investment. Rising NWC uses cash even while its balance remains negative.

The approved component method uses formula sheet pp. 1 and 4 and the course forecast example. Forecast and DCF B46:F51 links Cash Flows rows 14-15 and Balance Sheet rows 5, 6, 11, 22, 23 and 24. Assumptions B49:E52 computes year-over-year changes and F49:F52 their means. Forecast and DCF B54:F57 grows each component from the preceding year. Row 58 calculates NWC. Row 23 measures its change, starting from F51. Row 59 calculates EBIT after tax under p. 3. Row 21 links D&A. Row 22 requires PPE purchases plus investment outside PPE and NWC from row 60. Row 24 requires every component before computing FCFF. Missing investment remains unavailable.

Apple's FY2026 Note 6 reports $4.9 billion of intangible amortization and $20.278 billion of noncurrent intangibles, up from $11.093 billion on the comparative basis. The cash-flow statement does not isolate matching intangible purchases. Current licensed assets already enter operating NWC. The amortization schedule for existing assets excludes future additions. Treating PPE purchases as all investment while adding back full D&A could overstate cash available to investors.

## Approved debt market value, 2026-12-17

For FY2026 WACC, use $64.0 billion of notes at fair value plus $1.997 billion of short-term commercial paper at carrying value as a market-value proxy. The $65.997 billion estimate applies to September 26, 2026 only. Keep the $80.111 billion reported borrowing balance separate for the equity bridge. Apple FY2026 10-K Note 10 and balance sheet supply Assumptions B28 and Balance Sheet F22. Assumptions B27 adds the two in USD millions. Forecast and DCF B31 links B27. B33 applies formula sheet p. 5 market weights to B29 and after-tax debt cost using B30 and B31. Short maturity supports the approved commercial paper approximation. B41 remains linked to reported borrowing. Mixed observation dates limit interpretation.

## Approved equity risk premium, 2026-12-17

Use the arithmetic mean of all complete calendar years of S&P 500 total returns including dividends less matching annual US ten-year Treasury bond returns, beginning in 1928. Update annually. Never replace historical bond returns with the current Treasury yield. Formula sheet pp. 4 and 5 cover arithmetic means, returns and CAPM. The user approved the full NYU Stern history to avoid selecting a favorable starting year. Python calculates each annual difference and its arithmetic mean. DuckDB annual_returns retains all observations. Assumptions B17 holds the unrounded mean and D17 shows the period. The endpoint advances with new complete years. Forecast and DCF B29 uses the unrounded premium. Past excess returns may differ from future expectations. This supersedes earlier unresolved premium entries.

## Approved beta, 2026-12-16

Use Yahoo Finance's AAPL Beta (5Y Monthly) for CAPM. Store each verified retrieval in local DuckDB beta_history with its timestamp, basis and URL. The retrieval timestamp records when the estimate was seen. Do not backdate it to an earnings release. Assumptions B16 holds 1.07 as observed December 16 ET. Forecast and DCF B29 = B15 + B16 × B17 using Assumptions inputs for risk-free rate, beta and market premium (formula sheet p. 5). This uses a published estimate of market sensitivity. No additional regression or adjustment is applied.

## Approved operating tax rate, 2026-12-16

Use the approved latest annual effective tax rate for FCFF and the WACC tax adjustment at full precision. FY2026 tax expense of $27,062 million divided by pretax income of $159,237 million gives 16.9948% displayed. Future effective rates may differ. Assumptions B19 divides Income Statement F16 by F15. Forecast and DCF B20:F20 feed B24:F24 and B33 uses B19 directly. Formula sheet pp. 3 and 5 govern the tax applications. The user authorized this estimate for both uses. It supersedes the pending tax entry.

## Cost of debt update, 2026-12-16

The approved pre-tax borrowing cost is 5.05%, the issue-value-weighted yield of [Apple's five fixed-rate notes priced November 5, 2026](https://www.sec.gov/Archives/edgar/data/320193/000114036126042173/ny20084621x3_fwp.htm). The model retains full precision. This dated proxy excludes older debt and floating-rate notes. WACC applies the tax adjustment once. The offering size cannot stand in for total debt market value.

Formula sheet pp. 2 and 5 cover bond yields, value weights and after-tax borrowing cost. Assumptions A38:D42 lists maturity, face value in USD millions, price per $100 and yield. E38:E42 = face × price / 100. F38:F42 = issue value × yield. B18 = sum of F divided by sum of E. Forecast and DCF B33 uses B18 × (1 − B19) for the debt component. The five observable yields provide a recent borrowing benchmark without estimating a spread. Python reads src/fixed_notes.json and exports debt_yield in forecast_assumptions. Reassess this dated proxy before a later valuation. This supersedes earlier pending debt-cost entries.

## Terminal growth update, 2026-12-16

On 2026-12-16 the user delegated selection of terminal growth. The model uses 2% nominal annual FCFF growth after year five, assuming constant purchasing power at the [Federal Reserve's longer-run PCE inflation objective](https://www.federalreserve.gov/faqs/economy_14400.htm). The Fed sets an inflation objective and makes no forecast of Apple cash flow. Apple's global costs, prices and investment needs can diverge from US inflation.

F32-F34 use Assumptions!B20 and Forecast and DCF!F24 and B33. B36 = final FCFF × (1 + g) / (WACC − g). B37 discounts it five periods. Require positive final FCFF and nominal WACC above g. Formula sheet pp. 1 and 6 govern perpetuity and timing, and p. 4 covers inflation. The numerical assumption is a delegated judgment. See [input review](valuation-input-review.md) for alternatives. This supersedes earlier terminal-growth status entries.

## Version 2 workbook locations (development model)

Workbook: models/Apple_Investment_Analysis.xlsx. These locations supersede the earlier unassigned-location note; missing production inputs remain explicit.

| Calculation | Version 2 location |
|---|---|
| F01 income subtotals | Income Statement B7:F7, B11:F11, B13:F17 |
| F01 balance/component reconciliation | Balance Sheet B11:F11, B17:F17, B24:F24, B28:F33; Stockholders Equity B9:F11 |
| F01 cash totals/continuity | Cash Flows B8:F8, B10:F12 |
| F06/F10/F12/F13/F16 compact ratios | Ratio Analysis B5:F9, respectively margin, turnover, ROE, current ratio, borrowing/equity |
| F02/F04 historical growth/mean | Assumptions B5:F9 (growth in rows 5 and 9, cost shares in rows 6–8), G5:G9 overrides, H5:H9 active inputs |
| F05/F21 component forecasts/subtotals | Forecast and DCF B5:F17 |
| F26 company FCFF | Forecast and DCF B20:F24; D&A, spending and NWC inputs visibly pending |
| F28/F30/F31 CAPM/market values/WACC | Forecast and DCF B29:B33; source inputs Assumptions B15:B19, B22:B23, B27 |
| F32/F33/F34 PV/terminal/enterprise value | Forecast and DCF B25:F26, B35:B38; terminal input Assumptions B20 |
| F35/F36 bridge/per-share value | Forecast and DCF B39:B43; Assumptions B23:B26 |
| F37/F38 price comparison/recommendation | README investment summary and src/valuation.py recommendation function. Threshold Assumptions B21 |
| Asset chart correction | Balance Sheet H4:I9; I5:I9 link to reported asset controls B35:F35; chart binds I5:I9 |

Validation: all eight sheets rendered and visually inspected. Native Excel recalculation found zero formula errors. Accounting equation, editable revenue assumption propagation and missing-input recommendation behavior passed. Independently compared 25 ratio cells and 55 forecast cells with Python, including unavailable results; all agreed. Test override was not saved. Full equity roll-forward, detailed cash-flow reconstruction, valuation source completion and final thesis remain unfinished and are labeled accordingly.

## Workbook review scenarios

README comparisons only. F39 varies the CAPM premium to 4.5% as supplied for review and repeats the approved DCF. The cost comparison holds cost of sales, R&D and SG&A at their respective FY2026 amounts divided by FY2026 revenue, multiplied by each forecast year's revenue. Other inputs are unchanged. These illustrative cases have no active workbook cells. Assumptions C9 retains the same sign check as B9, D9 and E9. Zero growth in G9 would retain the last observed amount and requires a decision before adoption.

## Price-implied terminal growth

The README rearranges the growing perpetuity on formula sheet p. 1. Hold the five cash flows, WACC and bridge fixed. Required enterprise value equals price times shares less cash and securities plus borrowing. Subtract the present value of explicit cash flows, then multiply by (1 + WACC)^5 to obtain the required terminal value T at the end of FY2031. Solving T = FCFF5 (1 + g) / (WACC - g) gives g = (T x WACC - FCFF5) / (T + FCFF5).

Inputs are Assumptions B22:B23 and Forecast and DCF B33, B35, B39:B41 and F24. T is $6,547,466 million. The resulting 7.00415% reproduces $326.57 per share and stays below WACC. Assumptions B20 remains 2%. Annualized nominal GDP growth uses (30,861.292 / 10,250.952)^(1/25) - 1 = 4.51% from [BEA annual GDP via FRED](https://fred.stlouisfed.org/data/GDPA), following the compound growth formula on p. 4.

## Reconciliation and refresh

Basic accounting identities use signed annual 10-K rows in USD millions. Stockholders Equity rows 13 onward add each component's opening balance to its changes and compare to rows 5 through 7. Cash Flows rows 22 onward sum operating, investing and financing activity separately and compare to rows 5 through 7. B11 uses the reported FY2022 opening cash balance. Row 12 checks opening plus change less ending cash. Blank detail items were not separately presented that year. These are routine accounting checks, outside the investment decision rule.

Refresh copies update Assumptions B15, B16 and B22 and their observation dates. The [Treasury daily par yield curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates) 10 Yr column supplies the latest completed date before retrieval, divided by 100. CAPM, WACC and the 15% thresholds are unchanged.
