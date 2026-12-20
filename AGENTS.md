# Apple Financial Statement Analysis and Valuation — Version 2.0

## Governing objective and academic limits (latest user instructions)

On 2026-12-16 the user delegated selection of terminal growth. The model uses 2% nominal annual FCFF growth after year five, assuming constant purchasing power at the [Federal Reserve's longer-run PCE inflation objective](https://www.federalreserve.gov/faqs/economy_14400.htm). The Fed sets an inflation objective and makes no forecast of Apple cash flow. Apple's global costs, prices and investment needs can diverge from US inflation. This choice supersedes the pending 0% proposal. The approved pre-tax borrowing cost is 5.05%, the issue-value-weighted yield of [Apple's five fixed-rate notes priced November 5, 2026](https://www.sec.gov/Archives/edgar/data/320193/000114036126042173/ny20084621x3_fwp.htm). The model retains full precision. This dated proxy excludes older debt and floating-rate notes. WACC applies the tax adjustment once. The offering size cannot stand in for total debt market value.

Use the approved latest annual effective tax rate for FCFF and the WACC tax adjustment at full precision. FY2026 tax expense of $27,062 million divided by pretax income of $159,237 million gives 16.9948% displayed. Future effective rates may differ.

Use Yahoo Finance's AAPL Beta (5Y Monthly) for CAPM. Store each verified retrieval in local DuckDB beta_history with its timestamp, basis and URL. The retrieval timestamp records when the estimate was seen. Do not backdate it to an earnings release.

Keep annual ERP observations in DuckDB and the CSV export. Show only the premium and period on Assumptions and explain the calculation in README.md. Use the arithmetic mean of all complete calendar years of S&P 500 total returns including dividends less matching annual US ten-year Treasury bond returns, beginning in 1928. Update annually. Never replace historical bond returns with the current Treasury yield.

For FY2026 WACC, use $64.0 billion of notes at fair value plus $1.997 billion of short-term commercial paper at carrying value as a market-value proxy. The $65.997 billion estimate applies to September 26, 2026 only. Keep the $80.111 billion reported borrowing balance separate for the equity bridge.

The approved FCFF model adds back PPE depreciation only and subtracts PPE purchases and the increase in operating NWC. It assumes reinvestment outside PPE and working capital offsets the remaining D&A. Current license balances stay in NWC. This approximation can overstate cash flow if investment exceeds the assumed offset. The user will write the investment conclusion. Wait for their wording before adding it to README.md.

The December 18 workbook instructions supersede all earlier requirements for a Summary or investment analysis worksheet. Keep seven sheets ending in Forecast and DCF. Keep commentary, notes, citations, and the investment summary in README.md. Preserve native gridlines, AutoFit, dates, units and financial labels. The user supplies the conclusion.

### Current operating forecast

Forecast cost of sales, R&D and SG&A as the latest annual shares of revenue. For FY2026 these are 51.21%, 9.56% and 6.22%. Revenue grows at the arithmetic mean of the four historical growth rates (5.18%). Forecast tax expense equals pretax income times the same effective tax rate used for FCFF and WACC. This supersedes independent cost and tax growth.

### December 2026 forecast revision

The December 2026 snapshot uses [NYU Stern's December 1 implied ERP](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/home.htm) of 4.62%, the first published trailing 12-month estimate with adjusted payout. This is an externally estimated input. Its original Treasury rate was 4.96%. The model uses the December 15 Treasury observation of 4.84% with that monthly premium and a beta of 1.07. Cost of equity is 4.84% + 1.07 × 4.62% = 9.7834%. The rate dates differ. Recheck the published monthly estimate before using another month. The pipeline withholds WACC for quotes outside December 2026. The annual historical series remains a comparison. Keep the historical figure in B17 and active implied premium in G17. Other income changed sign three times. The 0% growth override holds other income at FY2026's $1.174 billion annually. Forecast net income rises from $138.97 billion to $169.84 billion across FY2027–31. The override does not affect EBIT or FCFF.

### Approved decisions — 2026-12-07

The user explicitly approved the three documented methodology decisions. These approvals resolve the corresponding gaps below and in the earlier review:
- Use the compact set: net profit margin, asset turnover, ROE, current ratio, and interest-bearing borrowing/equity. Use average opening/closing assets for turnover and average opening/closing equity for ROE. Additional ratios require decision-relevant justification; do not add them routinely.
- Forecast independent financial statement components using straightforward historical growth. Calculate dependent subtotals from standard accounting relationships so statements reconcile. Routine accounting calculations and algebraic rearrangements of approved formulas do not require renewed approval.
- Implement the documented company DCF with operating NWC as defined in the register and a simple bridge: enterprise value plus reported nonoperating cash and applicable marketable securities, less outstanding interest-bearing debt. Match the cash-flow and asset perimeter; prevent double counting. No operating cash reserve, arbitrary spread or additional discretionary adjustment.
- Source missing inputs from observable market data, reported information and straightforward academically supported calculations. Do not fabricate values. Approval of methodology does not approve unverified numerical inputs.
- Correct the mislabeled asset chart in the new project using actual reported assets; never alter the academic reference. The slideshow caps analytical and assumption complexity but does not require copying errors.
- Primary objective remains an evidence-based BUY/HOLD/SELL recommendation. Propose one simple numerical threshold for approval; no weighted scores or additional recommendation methods. The user approved +/-15% boundaries: BUY when intrinsic value / observed price - 1 >= 0.15; SELL when <= -0.15; HOLD strictly between. This is a judgment allowance for valuation uncertainty, not a course-derived fact. Apply no other numeric scoring or recommendation rule. Missing essential valuation inputs mean recommendation unavailable, not HOLD.


This block supersedes conflicting earlier requirements below, including earlier financial interpretations of Section 22. Preserve the original 23 sections for continuity. The primary objective is an evidence-based BUY, HOLD, or SELL assessment of Apple. Statements, ratios, forecasting, valuation, Excel, Power BI, Python, and DuckDB support that decision.

The provided six-page formula sheet is the primary authority and strict upper limit for financial formulas AND methodologies, assumptions, adjustments, and analytical reasoning. Use its notation and definitions. Basic algebraic rearrangements and combinations are permitted. ACCT 303 and FNAN 303 notes clarify approved formulas; they cannot expand the permitted methods. The academic slideshow is the primary benchmark for analytical depth, forecasting rationale, ratio interpretation, business drivers, risks, thesis, valuation interpretation, and recommendation communication. Read both references in full before development. A formula in the slideshow but absent from the formula sheet is an unresolved authority gap, not automatic permission. Request clarification before implementing material conflicts or off-sheet methods.

Prioritize observable data and historical evidence. Minimize discretionary assumptions. No arbitrary credit spreads, operating cash reserves, risk adjustments, qualitative scoring, subjective weighting, or additional valuation adjustments. Do not adopt a method simply because professionals use it. Cost of debt must be supported by disclosed borrowing information and approved methodology; the sheet uses bond YTM. A disclosed rate range, its midpoint, or a commercial-paper-only rate is not an aggregate debt yield. Do not invent missing inputs. Propose the simplest financially sound correction when necessary; never knowingly reproduce an incorrect calculation for compliance. Preserve original methods where financially correct and authorized. Any enterprise-to-equity bridge requires explicit authority and must not introduce an operating cash reserve.

Maintain docs/formula-register.md with calculation, formula-sheet page/reference, inputs, workbook location, and authorization status. Maintain the assumptions review there with formula, source, justification, and coursework support. No pending calculation or assumption may feed a released valuation or recommendation. Existing draft code and earlier audit conclusions do not confer authorization. Unavailable evidence must be disclosed; missing valuation is not automatically HOLD.

Answer seven questions: historical performance; financial health; future drivers; downside risks; intrinsic value; comparison with dated observed market price; and whether quantitative and qualitative evidence supports BUY/HOLD/SELL. Connect every material finding to investment implications. Separate reported facts, calculated metrics, assumptions, and interpretations. Build a concise thesis covering performance, profitability, financial health, revenue/cash-flow growth, growth drivers, competitive advantages, risks, intrinsic value, and market-price comparison. Include evidence, counterarguments, uncertainty, and conditions that invalidate the thesis. Never force a predetermined conclusion.

Excel is the transparent model; its final worksheet consolidates thesis, intrinsic valuation, observed price comparison, risks, and recommendation. Power BI communicates the evidence on no more than the three already specified pages. Python and DuckDB provide local automated data infrastructure. README explains process, methods, findings, limitations, and recommendation. Keep minimal formatting and existing technical scope/privacy/storage/Git restrictions. Financial complexity limits do not prohibit necessary technical automation, but do not authorize unnecessary infrastructure.

Review existing work for contribution to the investment decision. Retain valid work, simplify unnecessary analysis, and do not restart. Before material changes, present a brief reference-governance summary and resolve the approval gaps in docs/academic-reference-review.md. Continue independent authorized work when possible. Read this block, the checklist, and both review documents after session changes or context compaction.

## Role and objective

Act as a senior financial analyst, financial model developer, data engineer, Python developer, Power BI developer, and technical documentation specialist.

Reorient the existing Apple analysis into a simple, reproducible equity investment analysis supporting an evidence-based BUY, HOLD, or SELL recommendation. Preserve useful work; the governing block above controls any conflicting legacy requirements.

This is a finance portfolio project intended to demonstrate my understanding of accounting, corporate finance, equity valuation, financial modeling, Python, SQL, Power BI, data engineering, and process automation.

Do not simply create an unrelated valuation model. Reconstruct, audit, improve, and expand my existing work.

## 1. Environment and project locations

Local repository:

`<repository-root>`

Private reference folder:

`<private-reference-directory>`

Remote GitHub repository:

`<configured-origin-remote>`

Python executable:

`<explicit-python-3.12-executable>`

GitHub CLI executable:

`<explicit-github-cli-executable>`

Use the findings from your completed environment readiness audit.

Use Python 3.12 explicitly rather than relying on the WindowsApps alias or Python launcher.

Create a dedicated `.venv` inside the repository and use its interpreter for project execution.

Microsoft Excel and Power BI Desktop are installed. Use computer-use capabilities where appropriate to develop, inspect, recalculate, save, and validate deliverables.

All project storage must remain local. Do not introduce OneDrive or other cloud-storage dependencies.

Request narrowly scoped permissions when necessary for network access, Git operations, desktop interaction, dependency installation, and scheduled task registration.

Do not unnecessarily modify global Windows settings.

## 2. Reference materials

Read and analyze the original eight files plus the two controlling academic references in the private reference folder:

- AFSAV.xlsx
- Apple Financial Statement Analysis and Valuation - Backup before corrections 2026-10-13.xlsx
- Apple Financial Statement Analysis and Valuation - Final Audited Copy.xlsx
- FSADCFVAL rough draft.xlsx
- ACCT 303.docx
- FNAN 303.docx
- README.md
- Step by step walk through.docx
- formulas and notes 2026 spring-1.pdf (strict financial-methodology authority)
- Analytics Group Project.pptx (academic investment-analysis benchmark)

Treat these files as read-only.

Compare all four Excel workbooks at the worksheet, cell, formula, assumption, and output levels.

Determine which workbook represents the most complete and financially accurate version. Do not assume the filename alone establishes accuracy.

Identify the evolution of the original model and any corrections made between versions.

Use the original README and walkthrough to understand my analytical reasoning and intended methodology.

Use ACCT 303 and FNAN 303 as the primary benchmarks for financial formula complexity, terminology, and conceptual understanding.

Do not publish my private course documents or unpublished backup workbooks to GitHub.

## 3. Financial complexity requirements

Keep the financial model understandable to an undergraduate finance student who has completed introductory financial accounting and corporate finance.

Use conventional financial concepts, including:

- Financial statement analysis
- Accounting identities
- Horizontal and vertical analysis
- Financial ratios
- Time value of money
- Present value
- Net present value
- Capital Asset Pricing Model
- Weighted average cost of capital
- Free cash flow
- Discounted cash flow valuation
- Growing perpetuity
- Sensitivity analysis

Do not introduce unnecessary machine learning, advanced econometric models, Monte Carlo simulations, or overly complex forecasting techniques.

Technical implementation may be sophisticated, but financial calculations must remain transparent and explainable.

If a necessary financial concept extends beyond the course materials, explain it in plain English and document why it is necessary.

Avoid unsupported assumptions and false precision.

## 4. GitHub preservation and development workflow

Preserve the existing repository and its original commit history.

Before development:

- Inspect the current Git status and repository history.
- Confirm the remote repository.
- Inspect branch protection and applicable repository rules where possible.
- Preserve the original project with a Git tag named `v1.0-manual-valuation`.
- Create a development branch named `v2-automated-valuation`.

Request approval for the Git operations where required.

Do not delete the original project history.

Do not force-push, rewrite commit history, expose credentials, or merge into `main` without my explicit approval.

Make meaningful Git commits throughout development as actual components are completed and validated.

Push completed milestones to the development branch after obtaining any required permission.

Do not fabricate commits, backdate commits, or artificially generate development activity.

Update the README alongside implementation rather than waiting until the entire project is complete.

## 5. Repository structure

Use a logical repository structure similar to:

```text
Apple-Financial-Statement-Analysis/
├── archive/
│   └── v1/
├── data/
│   ├── raw/
│   ├── processed/
│   └── snapshots/
├── src/
├── models/
├── powerbi/
├── automation/
├── tests/
├── docs/
├── README.md
├── AGENTS.md
├── requirements.txt
├── config.example.yaml
└── .gitignore
```

Adapt the structure when technically necessary and document significant changes.

Exclude credentials, virtual environments, temporary files, private references, unnecessary raw data, and oversized generated databases from Git tracking.

Preserve the original publicly available workbook and documentation through the existing Git history, tag, and archive where appropriate.

Create an AGENTS.md file containing the permanent development requirements for this project.

## 6. Audit the existing financial model

Conduct a comprehensive financial and technical audit before reconstructing the valuation.

Review:

- Historical financial statement accuracy
- Fiscal-year alignment
- Accounting identities
- Statement continuity
- Formula correctness
- Cell references
- Hardcoded assumptions
- Units and scaling
- Cash flow definitions
- Debt and equity classifications
- Ratio calculations
- WACC methodology
- Terminal value
- Enterprise-to-equity value conversion
- Shares outstanding
- Intrinsic share price
- Valuation conclusion

Specifically investigate the following potential methodological issues identified in the original documentation:

- Book-value rather than market-value capital structure weights in WACC.
- Potential inconsistency between the free cash flow definition and discount rate.
- Missing enterprise-value-to-equity-value reconciliation.
- Use of ending rather than average balances for return and turnover ratios.
- Classification of total liabilities divided by equity as debt-to-equity.
- Cost of debt estimated from the midpoint of an interest-rate range.
- Fixed historical and forecast periods.
- Confusion between market-price premium to intrinsic value and potential investment upside or downside.

Determine whether the latest audited workbook already corrects any of these issues.

Produce a documented audit report explaining each issue, its financial significance, the proposed correction, and its effect on the valuation.

Do not silently change the original financial methodology.

## 7. Automated SEC EDGAR data extraction

Build a Python pipeline that retrieves Apple's financial data directly from SEC EDGAR.

Apple CIK: `0000320193`.

Use official SEC submissions and company facts APIs as primary data sources.

Retrieve and process annual 10-K and quarterly 10-Q data where applicable.

Implement:

- A properly identifying SEC User-Agent with an application name and contact email supplied by me.
- Conservative request rate limiting.
- Local caching.
- Request timeouts.
- Retry logic with exponential backoff.
- Error handling.
- Filing accession tracking.
- Filing dates and fiscal-period identification.
- Source URLs.
- Data retrieval timestamps.
- XBRL tag mapping.
- Financial data validation.

Request the contact information needed for the SEC User-Agent before making production retrieval requests.

Do not attempt to bypass access restrictions or website protections.

If SEC archive access remains restricted, use available official API data and document any unavailable disclosures.

Avoid mixing quarterly, year-to-date, annual, and trailing-twelve-month values.

Handle amended filings, restatements, duplicate observations, fiscal-year differences, missing values, and inconsistent units.

Preserve source provenance for every material financial figure.

Use the latest available verified fiscal-year data rather than permanently anchoring the model to FY2025.

Retain FY2023–FY2025 for comparison with the original valuation.

## 8. Local financial database

Use DuckDB as the primary local structured financial database.

Create clearly documented tables for:

- SEC filing metadata
- Raw financial observations
- Normalized financial statements
- Market data
- Historical financial ratios
- Forecast assumptions
- Financial forecasts
- Valuation results
- Valuation snapshots
- Data validation results

Keep the database structure simple and reproducible.

Export standardized Excel or CSV tables for consumption by Excel and Power BI.

Ensure repeated pipeline execution does not create duplicate financial observations.

Preserve historical valuation snapshots so changes in intrinsic value can be analyzed over time.

## 9. Financial statement reconstruction

Reconstruct the Excel model using verified financial data.

Include:

- Income Statement
- Balance Sheet
- Statement of Stockholders' Equity
- Statement of Cash Flows
- Horizontal Analysis
- Vertical Analysis
- Ratio Analysis

Maintain the original workbook's recognizable financial organization while improving readability, consistency, and accuracy.

Distinguish reported financial data from calculated values.

Include fiscal years, units, source references, and retrieval dates.

Use consistent formatting for currency, percentages, ratios, and negative values.

Validate the accounting equation:

Total Assets = Total Liabilities + Shareholders' Equity

Verify statement continuity and cash flow reconciliations wherever the underlying disclosures permit.

Do not invent missing financial data.

## 10. Ratio analysis

Calculate and explain relevant liquidity, profitability, leverage, and efficiency ratios.

Include, where supported:

- Current ratio
- Quick ratio
- Gross margin
- Operating margin
- Net margin
- Return on assets
- Return on equity
- Debt-to-equity
- Liabilities-to-equity
- Interest coverage
- Asset turnover
- Inventory turnover
- Free cash flow margin

Use average balance sheet values for ratios comparing period-based income or revenue against balance sheet accounts where appropriate.

Distinguish interest-bearing debt from total liabilities.

Explain Apple's unusually high ROE in the context of its share repurchase activity and equity base.

Do not fabricate interest expense or other unavailable inputs.

Document unavailable ratios and their limitations.

## 11. Financial forecasting

Build a rolling five-year financial forecast.

The forecast horizon must advance automatically when a new annual filing becomes available.

For example, if FY2026 is the latest verified completed fiscal year, forecast FY2027 through FY2031.

Do not permanently hardcode forecast years.

Use simple and explainable assumptions based on historical financial performance.

Forecast relevant components such as:

- Revenue growth
- Operating margin
- Operating income
- Effective tax rate
- Depreciation and amortization
- Capital expenditures
- Operating working capital
- Free cash flow

Use historical averages, growth rates, and clearly documented manual overrides where appropriate.

Distinguish actual financial results from forecasts.

Quarterly data may inform assumptions and directional analysis but must not be mistaken for completed annual financial results.

Create a dedicated assumptions worksheet with editable inputs and explanations.

Include base, optimistic, and pessimistic scenarios without unnecessarily complicating the model.

## 12. Discounted cash flow valuation

Construct a financially consistent enterprise DCF valuation using free cash flow to the firm.

Use the conventional relationship:

FCFF = EBIT × (1 − Tax Rate) + Depreciation and Amortization − Capital Expenditures − Increase in Operating Net Working Capital

Clearly define operating net working capital and exclude financing-related items.

Maintain consistency between cash flow definitions and the discount rate.

Calculate the cost of equity using CAPM:

Cost of Equity = Risk-Free Rate + Beta × Equity Risk Premium

Calculate WACC using appropriate market-value capital structure weights, a defensible cost of debt, and the tax adjustment.

Explain and document any necessary approximations.

Use a five-year explicit forecast and the Gordon Growth Model for terminal value.

Require WACC to exceed the terminal growth rate.

Calculate:

- Present value of forecast cash flows
- Terminal value
- Present value of terminal value
- Enterprise value
- Equity value
- Intrinsic value per share

Include a transparent enterprise-to-equity value reconciliation using appropriate debt, cash, non-operating assets, and other relevant adjustments.

Avoid double-counting financial assets or liabilities.

Use a defensible shares-outstanding figure consistent with the valuation date and document its source.

Maintain consistent units throughout the calculation.

Create a WACC-versus-terminal-growth sensitivity table.

Show the proportion of enterprise value attributable to terminal value and explain the associated sensitivity.

## 13. Market data integration

Retrieve and validate Apple's market price and other necessary valuation inputs.

Use reliable, legally accessible data sources.

Potential inputs include:

- AAPL share price
- Market capitalization
- Beta
- US Treasury risk-free rate
- Equity risk premium

Use appropriate official or reputable sources, such as US Treasury or FRED data and Damodaran's published equity risk premium data.

Use Yahoo Finance only where accessible and reliable.

Do not depend on Stooq's tested endpoint unless its usability is subsequently verified.

Record the source, observation date, retrieval date, and units for each input.

Do not silently substitute stale market data.

If a source becomes unavailable, retain the last verified observation, clearly flag its age, and identify the valuation as stale or incomplete where appropriate.

Do not produce a misleading current recommendation from outdated data.

## 14. Buy, hold, and sell analysis

Create a dedicated investment analysis worksheet at the end of the Excel workbook.

Compare the calculated intrinsic share price with the observed market price.

Calculate implied investment upside or downside:

(Intrinsic Value Per Share / Market Price) − 1

Separately identify the market-price premium or discount to intrinsic value when useful.

Use an editable decision threshold, initially proposed at 15%.

Initial decision rules:

- BUY: implied upside is at least 15%.
- HOLD: implied upside or downside falls between the two thresholds.
- SELL: implied downside is at least 15%.

Treat these as configurable analytical conventions, not universally established investment rules.

Evaluate the recommendation across base, optimistic, and pessimistic scenarios.

Include qualitative analysis addressing:

- Revenue and profitability trends
- Cash flow generation
- Services segment growth
- Product segment performance
- Competitive advantages
- Capital allocation
- Share repurchases
- Business risks
- Growth prospects
- Valuation sensitivity
- Factors that could invalidate the investment thesis

Ground qualitative statements in dated company filings and reliable sources.

Distinguish verified facts from analytical interpretations.

Explain why the model produces its recommendation rather than simply displaying a BUY, HOLD, or SELL label.

Flag conflicting scenario results and low-confidence conclusions.

The recommendation is for educational financial analysis, not automated trade execution.

## 15. Excel workbook requirements

Create a polished, professional, recruiter-ready Excel workbook.

Suggested worksheet order:

1. Executive Summary
2. Income Statement
3. Balance Sheet
4. Statement of Stockholders' Equity
5. Statement of Cash Flows
6. Horizontal Analysis
7. Vertical Analysis
8. Ratio Analysis
9. Assumptions
10. Financial Forecast
11. WACC
12. DCF Valuation
13. Sensitivity Analysis
14. Investment Analysis

Add supporting data or validation worksheets if necessary.

Use Excel formulas for material financial calculations so users can inspect and understand the model.

Avoid replacing the entire financial model with hardcoded Python-generated outputs.

Ensure editable assumptions propagate through the workbook.

Use appropriate charts, conditional formatting, consistent styling, and clear explanations.

Use Microsoft Excel to recalculate and validate the final workbook where possible.

Check for formula errors, broken references, incorrect cached values, and inconsistent outputs.

Ensure Python, Excel, and Power BI valuation results reconcile.

Preserve user-entered assumption overrides during automated data refreshes.

## 16. Power BI dashboard

Create a professional local Power BI dashboard using the standardized financial exports.

Do not require OneDrive, Power BI Service, or an authenticated Power BI account.

Use Power Query and DAX where appropriate.

Create dashboard pages covering:

### Executive overview

- Revenue
- Net income
- Free cash flow
- Intrinsic share price
- Market share price
- Implied upside or downside
- Investment signal
- Latest data and valuation dates

### Historical financial performance

- Revenue and earnings trends
- Margin trends
- Cash flow trends
- Financial statement composition

### Ratio analysis

- Liquidity
- Profitability
- Leverage
- Efficiency

### Forecast and valuation

- Historical versus forecast performance
- Five-year free cash flow projections
- WACC
- Enterprise value
- Equity value
- Intrinsic share price
- Scenario comparison
- Sensitivity analysis

### Investment analysis

- Buy, hold, or sell signal
- Valuation history
- Key growth drivers
- Risks and investment thesis

Use consistent visual styling and clearly distinguish historical results from forecasts.

Use computer-use capabilities to build and verify the report where necessary.

Save the completed report locally as a `.pbix` file if supported.

Include Power Query definitions, DAX measures, and dashboard construction documentation in the repository.

If full graphical dashboard construction proves impossible, deliver the underlying data model, measures, queries, report specification, and precise completion instructions. Do not claim the dashboard is complete unless it has actually been built and verified.

## 17. Automated refresh and Windows Task Scheduler

Develop a single documented pipeline entry point that:

1. Checks for new SEC filings.
2. Retrieves new financial and market data.
3. Normalizes and validates the data.
4. Updates DuckDB.
5. Updates historical financial statements.
6. Recalculates financial ratios.
7. Advances forecasts when appropriate.
8. Updates the DCF valuation.
9. Updates the investment analysis.
10. Exports updated data for Excel and Power BI.
11. Records a valuation snapshot.
12. Generates execution and validation logs.

Create a Windows Task Scheduler configuration that runs the pipeline locally.

Propose a daily refresh schedule and obtain my approval before registering the task.

Use the project virtual environment and explicit paths.

Prevent simultaneous executions and handle locked Excel files safely.

Preserve the last successfully validated outputs if a refresh fails.

Do not overwrite valid financial data with incomplete or invalid results.

Validate scheduled task registration and execution under the intended Windows account.

Document that Power BI Desktop may require a separate refresh action after its underlying data changes.

Do not assume an open Power BI report automatically refreshes.

Do not configure unattended GitHub pushes of changing financial data without my separate approval.

## 18. Testing and quality assurance

Implement automated tests for:

- Financial data completeness
- Accounting equation reconciliation
- Cash flow reconciliation
- Fiscal-period alignment
- Duplicate financial observations
- Ratio accuracy
- Forecast-year advancement
- Forecast calculations
- WACC calculations
- Terminal growth constraints
- Enterprise-to-equity value reconciliation
- Shares-outstanding unit conversion
- Intrinsic share price
- Investment decision thresholds
- Missing or stale market data
- Scenario consistency
- Repeated pipeline execution
- Failed refresh recovery
- Excel formula integrity
- Reconciliation across Python, Excel, and Power BI

Use independent calculations and source comparisons where practical.

Do not consider a test passed unless it was actually executed successfully.

Document unresolved discrepancies.

## 19. README and project documentation

Create a comprehensive GitHub README that explains the project in a professional but understandable manner.

Include:

- Project overview
- Project objectives
- Evolution from Version 1.0 to Version 2.0
- System architecture
- Repository structure
- Data sources
- Installation and setup
- Automated data pipeline
- Financial statement methodology
- Ratio formulas and significance
- Forecasting methodology
- WACC methodology
- DCF methodology
- Sensitivity analysis
- Investment analysis methodology
- Power BI dashboard
- Automated refresh instructions
- Validation and testing
- Limitations
- Reproduction instructions
- Future improvements

For each material financial formula, explain what it measures, why it matters, and how it contributes to the valuation.

Include source links, relevant screenshots, and verified example outputs.

Do not include private course documents, personal credentials, or unnecessary identifying information.

Clearly distinguish original student work from subsequent AI-assisted development.

Do not imply that I independently wrote code or performed analyses that were actually generated by AI.

Make the documentation suitable for a recruiter or interviewer who wants to understand the project.

## 20. Development milestones

Execute the project in the following order:

Phase 1: Reference-file comparison and financial model audit.

Phase 2: Git preservation, development branch, repository restructuring, and dependency setup.

Phase 3: SEC EDGAR extraction, normalization, validation, and DuckDB implementation.

Phase 4: Historical financial statement reconstruction and ratio analysis.

Phase 5: Rolling financial forecasts, WACC, DCF, and sensitivity analysis.

Phase 6: Market data integration and investment analysis.

Phase 7: Excel formatting, recalculation, and verification.

Phase 8: Power BI development and reconciliation.

Phase 9: Automated refresh and Windows Task Scheduler.

Phase 10: Comprehensive testing, documentation, and final review.

Make meaningful commits after completed and validated milestones.

Continue through the phases without requiring unnecessary manual intervention, except where permissions, missing inputs, significant financial methodology decisions, or irreversible actions require my approval.

Maintain a development log recording completed work, decisions, test results, limitations, and outstanding tasks.

## 21. Final acceptance criteria

The project is complete when:

- The original project and Git history are preserved.
- Historical financial data is traceable to verified sources.
- Financial statements and calculations reconcile.
- The model automatically incorporates new verified filings.
- Forecast years roll forward automatically.
- The Excel workbook remains transparent and editable.
- The DCF methodology is financially consistent.
- The investment analysis provides a supported conclusion.
- The Power BI dashboard is functional or its remaining limitations are explicitly documented.
- The local automation pipeline runs successfully.
- Scheduled execution is validated if authorized.
- The repository contains reproducible setup instructions.
- Meaningful incremental Git commits exist.
- All completed deliverables are documented.
- Unresolved issues and limitations are disclosed.

Do not merge into the main branch until I have reviewed and approved the completed project.

## Begin development

Start with Phase 1.

Inspect all reference materials and produce the initial financial and technical audit. Present your findings, identify the primary workbook, explain the proposed methodological corrections, and provide the implementation plan.

After the initial audit, proceed with development according to these requirements, obtaining approval where necessary.

# 22. Strict Complexity and Formatting Constraints

These requirements take precedence over any conflicting instructions in the preceding sections.

## General philosophy

Prioritize simplicity, accuracy, functionality, reproducibility, and educational value over sophistication or visual appeal.

The completed project should resemble a well-executed undergraduate finance portfolio project, not an institutional investment banking model or enterprise-grade financial analytics platform.

Do not introduce additional features merely because they are technically possible.

Before introducing a new feature, formula, dependency, worksheet, or visualization, determine whether it materially contributes to the project's stated objective. If it does not, exclude it.

## Financial modeling complexity

- Strictly use ACCT 303 and FNAN 303 as the primary financial complexity benchmarks.
- Prioritize formulas and methodologies that I can independently explain during an interview.
- Preserve my original analytical approach wherever it is financially sound.
- Correct methodological errors without unnecessarily expanding the scope.
- Use straightforward historical averages and growth rates for forecasting.
- Avoid unnecessarily granular financial projections.
- Keep scenario analysis limited to adjustments to a small number of material assumptions.
- Avoid advanced statistical forecasting, machine learning, Monte Carlo simulations, and complex financial modeling techniques.
- Obtain my approval before introducing material financial concepts beyond my coursework.
- Do not sacrifice financial accuracy for simplicity.

## Excel formatting constraints

Keep native gridlines visible on every worksheet. Put citations and source links in README.md only for workbook users. Preserve dates, input explanations and underlying pipeline provenance.

Use my original Excel workbooks as the primary visual and structural reference.

- Preserve the original workbook's general appearance wherever practical.
- Use a standard Excel font such as Aptos or Calibri.
- Use black text and predominantly white backgrounds.
- Limit formatting to one restrained accent color, bold headings, subtle borders, and appropriate number formats.
- Use consistent currency, percentage, decimal, and accounting formats.
- Distinguish editable assumptions from calculated cells using a simple, consistent convention.
- Avoid excessive conditional formatting.
- Avoid decorative banners, large title blocks, icons, gradients, shadows, and elaborate color schemes.
- Avoid unnecessary merged cells.
- Avoid excessive charts within Excel because Power BI will serve as the primary visualization platform.
- Avoid creating additional worksheets when the information can logically fit within an existing worksheet.
- Use straightforward Excel formulas and cell references.
- Avoid VBA, macros, complex nested formulas, and unnecessary advanced Excel functions.
- Do not add decorative elements solely to make the workbook appear more professional.

The workbook should prioritize financial analysis over presentation.

## Power BI visualization constraints

Create a minimalist, analytical dashboard rather than a highly stylized presentation.

- Use a white or neutral background.
- Use a consistent, restrained color palette with no more than three primary data colors.
- Use standard Power BI visuals.
- Avoid custom visual packages unless explicitly approved.
- Prioritize line charts, bar charts, column charts, tables, matrices, and basic KPI cards.
- Avoid decorative icons, illustrations, background images, gradients, and unnecessary shapes.
- Avoid gauges, animated visuals, and unnecessarily complex chart types.
- Limit each dashboard page to approximately four to six meaningful visualizations.
- Consolidate dashboard pages where practical.
- Use slicers only when they provide meaningful analytical functionality.
- Clearly distinguish actual financial results from forecasts.
- Use straightforward DAX measures that I can understand and explain.
- Avoid unnecessary bookmarks, drill-through pages, custom tooltips, and complex navigation systems.

Every visualization must answer a meaningful financial question.

## Technical complexity constraints

- Use the minimum number of dependencies necessary.
- Use straightforward Python functions and readable SQL queries.
- Avoid unnecessary object-oriented abstractions and design patterns.
- Avoid excessive fragmentation of Python scripts.
- Do not introduce Docker, Kubernetes, cloud infrastructure, web applications, or microservices.
- Do not introduce unnecessary APIs, orchestration frameworks, or additional databases.
- Use DuckDB as the primary local database.
- Use Windows Task Scheduler for automation.
- Maintain one primary pipeline entry point.
- Retain essential error handling, data validation, source tracking, caching, and financial accuracy checks.
- Write code that is understandable to someone developing foundational Python and SQL skills.

## Documentation constraints

- Use direct, understandable language.
- Explain financial formulas without unnecessary academic or technical jargon.
- Avoid decorative badges, excessive emojis, and elaborate README formatting.
- Document essential functionality rather than every minor implementation detail.
- Keep the README comprehensive but avoid unnecessary repetition.

## Scope control

Do not expand the project beyond the established objectives without my approval.

When multiple implementation approaches are available, select the simplest reliable approach.

If a more complex approach is necessary, explain why before implementing it.

Success is measured by financial accuracy, functionality, transparency, reproducibility, and my ability to explain the project—not by the number of features, lines of code, worksheets, or visualizations.

# 23. Instruction Persistence and Scope Management

Consolidate all 23 sections into this local AGENTS.md before substantive development. Exclude private information, credentials, personal file paths, and other sensitive details from any publicly committed version.

These instructions govern development across new sessions and context compaction. Read AGENTS.md and DEVELOPMENT_CHECKLIST.md before resuming work. Section 22 takes precedence over earlier requirements concerning complexity, formatting, visualization, and technical architecture.

Maintain a concise development checklist tracking completed phases, remaining tasks, validation results, and unresolved issues. Do not independently expand scope or introduce unnecessary complexity.

Consolidate Power BI into a maximum of three pages:
1. Historical Financial Performance
2. Financial Ratio Analysis
3. Valuation and Investment Analysis

Fold the earlier executive overview, forecast, and investment requirements into these three pages rather than adding pages.

When a milestone is completed, validate the work, update relevant documentation, create a meaningful Git commit, push to the development branch with required permissions, and continue unless approval is necessary. Do not stop development solely to provide progress updates.

Prioritize a simple, functional, financially accurate project over optional enhancements.

## Operational interpretation

Keep machine-specific paths and the SEC contact email outside tracked documentation and configuration. Obtain missing private setup information from the user when it is unavailable in the current session; never invent it. Use placeholders in public examples.

Phase 1 is a read-only reference audit. Inspect Git history and rules before substantive implementation; preserve the original baseline with the required tag and development branch before committing any new project files. Phase 2 completes restructuring and dependency setup. Do not merge to main without explicit approval.

The audit's byte-read checks do not substitute for the required financial comparison. Mark a milestone complete only after its deliverables and relevant validations actually succeed. Record blocked items and proceed with independent authorized work.
