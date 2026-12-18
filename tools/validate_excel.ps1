param([string]$WorkbookPath = (Join-Path $PSScriptRoot '..\models\Apple_Investment_Analysis.xlsx'))
$ErrorActionPreference = 'Stop'
$resolvedWorkbook = (Resolve-Path -LiteralPath $WorkbookPath).Path
$excelAudit = New-Object -ComObject Excel.Application
$excelAudit.Visible = $false
$excelAudit.DisplayAlerts = $false
$bookAudit = $null
try {
    $bookAudit = $excelAudit.Workbooks.Open($resolvedWorkbook, 0, $false)
    $excelAudit.CalculateFullRebuild()
    $formulaErrors = @()
    foreach ($sheetAudit in $bookAudit.Worksheets) {
        $errorCells = $null
        try { $errorCells = $sheetAudit.UsedRange.SpecialCells(-4123, 16) } catch {}
        if ($null -ne $errorCells) { $formulaErrors += $sheetAudit.Name + ':' + $errorCells.Address() }
    }
    if ($formulaErrors.Count -gt 0) { throw ('Excel formula errors: ' + ($formulaErrors -join ', ')) }
    $balanceAudit = $bookAudit.Worksheets.Item('Balance Sheet')
    foreach ($columnAudit in 2..6) {
        if ([math]::Abs([double]$balanceAudit.Cells.Item(33,$columnAudit).Value2) -gt 0.000001) {
            throw 'Balance-sheet reconciliation failed'
        }
    }
    if ($bookAudit.Worksheets.Item($bookAudit.Worksheets.Count).Name -ne 'Summary') {
        throw 'Investment summary is not the final worksheet'
    }
    $bookAudit.RemovePersonalInformation = $true
    $bookAudit.Save() # Save native Excel calculation results before disposable in-memory tests.
    $assumptionAudit = $bookAudit.Worksheets.Item('Assumptions')
    $forecastAudit = $bookAudit.Worksheets.Item('Forecast and DCF')
    $debtRate = [double]$assumptionAudit.Range('B18').Value2
    if ([math]::Abs($debtRate - 0.050521580833702915) -gt 1e-12) { throw 'Debt yield mismatch' }
    $assumptionAudit.Range('G5').Value2 = 0.10
    $excelAudit.CalculateFullRebuild()
    $expectedRevenue = [double]$bookAudit.Worksheets.Item('Income Statement').Range('F5').Value2 * 1.10
    if ([math]::Abs([double]$forecastAudit.Range('B5').Value2 - $expectedRevenue) -gt 0.000001) {
        throw 'Revenue override failed to propagate'
    }
    $assumptionAudit.Range('G5').ClearContents()
    $excelAudit.CalculateFullRebuild()
    if ($bookAudit.Worksheets.Item('Summary').Range('B8').Value2 -ne 'unavailable') {
        throw 'Missing valuation inputs produced an investment signal'
    }
    if ($assumptionAudit.Range('B20').Value2 -ne 0.02) { throw 'Unexpected terminal growth' }
    $assumptionAudit.Range('B15').Value2 = 0.04
    $assumptionAudit.Range('B17').Value2 = 0.05
    $excelAudit.CalculateFullRebuild()
    $expectedCost = 0.04 + 0.05 * $assumptionAudit.Range('B16').Value2
    if ([math]::Abs($forecastAudit.Range('B29').Value2 - $expectedCost) -gt 1e-12) { throw 'CAPM beta mismatch' }
    $forecastAudit.Range('B29').Value2 = 0.10
    $forecastAudit.Range('B30').Value2 = 800.0
    $forecastAudit.Range('B31').Value2 = 200.0
    $assumptionAudit.Range('B19').Value2 = 0.25
    $excelAudit.CalculateFullRebuild()
    if ([math]::Abs([double]$forecastAudit.Range('B33').Value2 - (0.08 + 0.15 * $debtRate)) -gt 1e-12) { throw 'WACC mismatch' }
    $forecastAudit.Range('F24').Value2 = 100.0
    $forecastAudit.Range('B33').Value2 = 0.08
    $excelAudit.CalculateFullRebuild()
    if ([math]::Abs([double]$forecastAudit.Range('B36').Value2 - 1700) -gt 0.000001) { throw 'Terminal value mismatch' }
    $forecastAudit.Range('B33').Value2 = 0.02
    $excelAudit.CalculateFullRebuild()
    if ($forecastAudit.Range('B36').Value2 -ne 'n.a.') { throw 'WACC guard failed' }
    $bookAudit.Worksheets.Item('Summary').Range('B10').Value2 = 'Verified'
    $assumptionAudit.Range('B22').Value2 = 100.0
    foreach ($boundaryCase in @(@(115.0,'BUY'),@(114.99,'HOLD'),@(85.01,'HOLD'),@(85.0,'SELL'))) {
        $forecastAudit.Range('B43').Value2 = [double]$boundaryCase[0]
        $excelAudit.CalculateFullRebuild()
        if ($bookAudit.Worksheets.Item('Summary').Range('B8').Value2 -ne $boundaryCase[1]) {
            throw ('Recommendation boundary failed at ' + $boundaryCase[0])
        }
    }
    [pscustomobject]@{
        NativeRecalculation = 'passed'
        FormulaErrors = $formulaErrors.Count
        BalanceSheetReconciliation = 'passed'
        ForecastInputPropagation = 'passed'
        MissingValuationSignal = 'unavailable'
        RecommendationBoundaries = 'passed'
        TerminalValueAndGrowthGuard = 'passed'
        ChartCount = $balanceAudit.ChartObjects().Count
    } | ConvertTo-Json
} finally {
    if ($null -ne $bookAudit) { $bookAudit.Close($false) }
    $excelAudit.Quit()
    [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($excelAudit)
}
