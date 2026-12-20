# Remaining valuation inputs

The December 2026 snapshot uses [NYU Stern's December 1 implied ERP](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/home.htm) of 4.62%, the first published trailing 12-month estimate with adjusted payout. This is an externally estimated input. Its original Treasury rate was 4.96%. The model uses the December 15 Treasury observation of 4.84% with that monthly premium and a beta of 1.07. Cost of equity is 4.84% + 1.07 × 4.62% = 9.7834%. The rate dates differ. Recheck the published monthly estimate before using another month. The pipeline withholds WACC for quotes outside December 2026. The annual historical series remains a comparison.

Review updated 2026-12-17. The three core methodology decisions and +/-15% recommendation rule are approved. The fixed-note borrowing-cost proxy is approved.

| Input | Evidence and disposition |
|---|---|
| Observed AAPL price | Automated Yahoo chart retrieval succeeded; value, exact observation time, retrieval time, currency and source URL are stored in market_data. Latest verified run is local. No analyst price target is substituted for intrinsic value. |
| Risk-free rate | Automated FRED DGS10 retrieval succeeded; quoted percent is divided by 100 once. Only completed dated observations are used. This is the observed 10-year Treasury benchmark, without a default-spread adjustment. |
| Beta | Approved Yahoo Finance five-year monthly beta of 1.07, retrieved December 16, 2026 ET. Historical tracking starts at retrieval. |
| Equity risk premium | Historical comparison of 7.03347% for 1928-2025. Use the arithmetic mean of all complete calendar years of S&P 500 total returns including dividends less matching annual US ten-year Treasury bond returns, beginning in 1928. Update annually. Never replace historical bond returns with the current Treasury yield. |
| Cost of debt | The annual debt note supplies a rate range, not aggregate YTM. No midpoint, arbitrary spread, or CP-only rate is used. The approved issue proxy is calculated below. |
| Terminal growth | 2% nominal after year five. See rationale below. |
| Operating tax | Use the approved latest annual effective tax rate for FCFF and the WACC tax adjustment at full precision. FY2026 tax expense of $27,062 million divided by pretax income of $159,237 million gives 16.9948% displayed. Future effective rates may differ. |
| D&A and capital spending | PPE purchases are directly available. Separately disclosed intangible assets/amortization make full capital-spending coverage a real source-reconciliation issue; do not add back amortization while ignoring its related investment cash flows. Do not use a made-up adjustment to force completeness. |
| Debt market value | For FY2026 WACC, use $64.0 billion of notes at fair value plus $1.997 billion of short-term commercial paper at carrying value as a market-value proxy. The $65.997 billion estimate applies to September 26, 2026 only. Keep the $80.111 billion reported borrowing balance separate for the equity bridge. |
| Bridge dates and securities | Cash, securities and borrowing are reported as of fiscal year-end. Check applicability, operating cash-flow exclusions and subsequent financing before combining with a current price. New debt proceeds cannot be subtracted without accounting for corresponding cash/uses. No operating reserve is introduced. |

## Approved FCFF treatment

Apple's FY2026 Note 6 reports $4.9 billion of intangible amortization and $20.278 billion of noncurrent intangibles, up from $11.093 billion on the comparative basis. The cash-flow statement does not isolate matching intangible purchases. Current licensed assets already enter operating NWC. The amortization schedule for existing assets excludes future additions. Treating PPE purchases as all investment while adding back full D&A could overstate cash available to investors. Approved approximation. Assume spending outside PPE and operating working capital offsets the non-PPE portion of D&A. FY2026 D&A less disclosed PPE depreciation is $4.723 billion, distinct from $4.9 billion of reported intangible amortization. The two disclosures do not fully reconcile. This is a net cash-flow approximation, not a claim about actual license payments. Under this approximation FCFF adds back only depreciation and deducts PPE purchases and the approved working capital change. Current licensed asset movements stay in NWC. Annual PPE depreciation was $8.7B, $8.5B, $8.2B, $8.0B and $8.7B in FY2022-26 (FY2024 and FY2026 property notes). Mean annual growth of 0.12068% implies illustrative FY2027-31 FCFF of $137.66B, $145.91B, $154.02B, $161.87B and $169.34B. Recent noncurrent asset growth means the approximation may understate investment. The user approved the depreciation-only proxy. It is active in Excel and Python.

## Approved borrowing cost

Apple's [November 5, 2026 final pricing sheet](https://www.sec.gov/Archives/edgar/data/320193/000114036126042173/ny20084621x3_fwp.htm) reports five fixed-rate tranches:

| Maturity | Principal (USD millions) | Issue price per 100 | Disclosed yield |
|---|---:|---:|---:|
| 2028 | 1,000 | 99.951 | 4.676% |
| 2029 | 1,000 | 99.889 | 4.790% |
| 2031 | 1,000 | 99.829 | 4.939% |
| 2033 | 1,250 | 99.773 | 5.139% |
| 2036 | 2,000 | 99.816 | 5.374% |

Weight each disclosed yield by principal multiplied by issue price, divided by total issue value. Result: 5.05215808%, displayed as 5.05%. Formula-sheet pp.2/5 support bond yield and value-weighted returns. Selecting these new fixed-rate issues as a borrowing-cost proxy is an economic assumption, not merely algebra, approved by the user on December 16, 2026. It excludes floating-rate issues and legacy borrowing and is dated November 5, not a live December aggregate debt yield. No artificial credit spread is applied.

## Terminal growth selection

On 2026-12-16 the user delegated selection of terminal growth. The model uses 2% nominal annual FCFF growth after year five, assuming constant purchasing power at the [Federal Reserve's longer-run PCE inflation objective](https://www.federalreserve.gov/faqs/economy_14400.htm). The Fed sets an inflation objective and makes no forecast of Apple cash flow. Apple's global costs, prices and investment needs can diverge from US inflation.

Reported operating cash flow was $122.151B, $110.543B, $118.254B, $111.482B and $145.097B in FY2022 through FY2026 respectively (annual 10-K cash-flow statements, Cash Flows row 5). Two declines and a sharp rebound make extrapolation sensitive to the chosen years. Operating cash flow also differs from FCFF. Capital-spending coverage remains unresolved, so a consistent historical FCFF growth rate is unavailable.

At 2% inflation, 0% nominal growth would imply declining purchasing power and the legacy 2.5% would imply continuing real growth. Holding real FCFF flat assumes a mature business can maintain its purchasing power after reinvestment. A loss of pricing power or greater reinvestment needs would weaken that assumption. Use a nominal USD WACC above 2%. A higher growth rate increases terminal value for a given positive final cash flow and WACC.

Source references: [Apple FY2026 10-K, debt and intangible notes](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm), [FRED DGS10](https://fred.stlouisfed.org/series/DGS10), [public beta observation](https://finance.yahoo.com/quote/AAPL/), [ERP source methodology](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html).
