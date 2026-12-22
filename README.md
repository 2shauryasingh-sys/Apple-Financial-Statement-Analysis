# Apple (AAPL) | Equity investment analysis

**Preliminary SELL as of December 16, 2026**, using September balances. December cash and borrowing after the November issuance remain unconfirmed.

Apple generated $145.1 billion of operating cash flow in FY2026. Even with free cash flow to the firm projected to rise from $135.9 billion in FY2027 to $165.4 billion in FY2031, the model values Apple at less than half its market price.

## Key numbers

| December 16 snapshot | Value |
|---|---:|
| [Market price](https://finance.yahoo.com/quote/AAPL/history/) | $326.57 |
| [DCF value per share](models/Apple_Investment_Analysis.xlsx) | $137.83 |
| Intrinsic value / price − 1 | −57.79% |
| Weighted average cost of capital (WACC) | 9.71% |
| Perpetual cash flow growth | 2.00% |

The decision rule assigns SELL at a valuation gap of −15% or below, BUY at +15% or above, and HOLD in between.

## What drives the gap?

At a 9.71% WACC, matching $326.57 while holding the five-year forecast and equity bridge fixed requires **7.0% annual growth in free cash flow forever** after FY2031. For context, [nominal U.S. GDP](https://fred.stlouisfed.org/data/GDPA) grew 4.51% annually from 2000 through 2025. Sustaining that premium indefinitely would be demanding, even for a global business.

About 71% of enterprise value comes from cash flows after FY2031. Faster near-term growth, stronger margins or a lower required return could narrow the gap without requiring 7% perpetual growth.

## Method in brief

- **Operations.** Revenue grows 5.18% annually, the average of four annual growth rates. FY2026 cost shares capture the latest spending mix, including higher AI infrastructure costs. Holding those shares flat preserves a 48.79% gross margin and R&D at 9.56% of sales.
- **Cash flow.** The model adds equipment and property depreciation to after-tax operating income, then deducts purchases of those assets and increases in operating working capital.
- **Valuation.** The model discounts five years of cash flows and a growing perpetuity at WACC. Adding cash and eligible securities and subtracting borrowing gives equity value, which is divided by shares outstanding.

## Limitations

The [FY2026 balance sheet](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm) predates November borrowing and December market data. The model also assumes reinvestment outside property, equipment and working capital offsets the remaining depreciation and amortization. Higher investment would reduce free cash flow.

[Inputs and sources](docs/valuation-input-review.md) · [Formulas and implied growth](docs/formula-register.md) · [Version 1 archive](docs/v1-readme.md)

## Run the pipeline

Follow the [Python 3.12 setup instructions](docs/setup.md) and set the SEC contact in `config.local.json`. From the repository root in PowerShell, run

```powershell
.\.venv\Scripts\python.exe src/pipeline.py
```

The pipeline writes local DuckDB and CSV outputs. `data/processed/current.json` identifies the latest validated run. Add `--reports` to create a separate recalculated Excel workbook and Power BI project for each validated run. The local Windows task runs at 7 PM Eastern on weekdays while signed in. The portfolio files retain the December 16 snapshot. Later months require updated valuation inputs.

[Open the three-page Power BI report](powerbi/README.md) to explore the historical results, ratios and December 16 valuation.

*Version 2 builds on the original student model with AI assistance in coding, validation and documentation.*
