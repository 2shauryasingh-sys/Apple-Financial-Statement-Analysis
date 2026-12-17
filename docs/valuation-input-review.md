# Remaining valuation inputs

Review updated 2026-12-16. The three core methodology decisions and +/-15% recommendation rule are approved. The borrowing-cost proposal remains pending.

| Input | Evidence and disposition |
|---|---|
| Observed AAPL price | Automated Yahoo chart retrieval succeeded; value, exact observation time, retrieval time, currency and source URL are stored in market_data. Latest verified run is local. No analyst price target is substituted for intrinsic value. |
| Risk-free rate | Automated FRED DGS10 retrieval succeeded; quoted percent is divided by 100 once. Only completed dated observations are used. This is the observed 10-year Treasury benchmark, without a default-spread adjustment. |
| Beta | A public quote page reports 1.07, but provider basis and observation provenance still need completion before inclusion. Do not mix a different provider's beta silently. |
| Equity risk premium | The legacy number has not been carried forward. The current Damodaran country-risk page describes sovereign-spread and other adjustments; do not silently import those methods under the formula-sheet cap. A simple academically supported estimate/source remains to be resolved. |
| Cost of debt | The annual debt note supplies a rate range, not aggregate YTM. No midpoint, arbitrary spread, or CP-only rate is used. A concrete disclosed-issue proxy is proposed below. |
| Terminal growth | 2% nominal after year five. See rationale below. |
| Operating tax | Reported tax/pretax information is available. The choice of forecast operating tax treatment must remain explicit and consistent with the approved cash-flow model; independently projected accounting tax expense is not automatically an operating tax rate. |
| D&A and capital spending | PPE purchases are directly available. Separately disclosed intangible assets/amortization make full capital-spending coverage a real source-reconciliation issue; do not add back amortization while ignoring its related investment cash flows. Do not use a made-up adjustment to force completeness. |
| Bridge dates and securities | Cash, securities and borrowing are reported as of fiscal year-end. Check applicability, operating cash-flow exclusions and subsequent financing before combining with a current price. New debt proceeds cannot be subtracted without accounting for corresponding cash/uses. No operating reserve is introduced. |

## Disclosed borrowing-cost proposal (not implemented)

Apple's [November 5, 2026 final pricing sheet](https://www.sec.gov/Archives/edgar/data/320193/000114036126042173/ny20084621x3_fwp.htm) reports five fixed-rate tranches:

| Maturity | Principal (USD millions) | Issue price per 100 | Disclosed yield |
|---|---:|---:|---:|
| 2028 | 1,000 | 99.951 | 4.676% |
| 2029 | 1,000 | 99.889 | 4.790% |
| 2031 | 1,000 | 99.829 | 4.939% |
| 2033 | 1,250 | 99.773 | 5.139% |
| 2036 | 2,000 | 99.816 | 5.374% |

Proposal: weight each disclosed yield by principal multiplied by issue price, divided by total issue value. Result: 5.05215808%, displayed as 5.05%. Formula-sheet pp.2/5 support bond yield and value-weighted returns. Selecting these new fixed-rate issues as a borrowing-cost proxy is an economic assumption, not merely algebra, so user approval was requested. It excludes floating-rate issues and legacy borrowing and is dated November 5, not a live December aggregate debt yield. No artificial credit spread is applied.

## Terminal growth selection

On 2026-12-16 the user delegated selection of terminal growth. The model uses 2% nominal annual FCFF growth after year five, assuming constant purchasing power at the [Federal Reserve's longer-run PCE inflation objective](https://www.federalreserve.gov/faqs/economy_14400.htm). The Fed sets an inflation objective and makes no forecast of Apple cash flow. Apple's global costs, prices and investment needs can diverge from US inflation.

Reported operating cash flow was $122.151B, $110.543B, $118.254B, $111.482B and $145.097B in FY2022 through FY2026 respectively (annual 10-K cash-flow statements, Cash Flows row 5). Two declines and a sharp rebound make extrapolation sensitive to the chosen years. Operating cash flow also differs from FCFF. Capital-spending coverage remains unresolved, so a consistent historical FCFF growth rate is unavailable.

At 2% inflation, 0% nominal growth would imply declining purchasing power and the legacy 2.5% would imply continuing real growth. Holding real FCFF flat assumes a mature business can maintain its purchasing power after reinvestment. A loss of pricing power or greater reinvestment needs would weaken that assumption. Use a nominal USD WACC above 2%. A higher growth rate increases terminal value for a given positive final cash flow and WACC.

Source references: [Apple FY2026 10-K, debt and intangible notes](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm), [FRED DGS10](https://fred.stlouisfed.org/series/DGS10), [public beta observation](https://stockanalysis.com/stocks/aapl/), [ERP source methodology](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ctryprem.html).
