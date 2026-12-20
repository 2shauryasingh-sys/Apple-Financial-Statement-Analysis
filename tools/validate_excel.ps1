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
    if ($bookAudit.Worksheets.Item($bookAudit.Worksheets.Count).Name -ne 'Forecast and DCF' -or $bookAudit.Worksheets.Count -ne 7) {
        throw 'Expected seven sheets ending with Forecast and DCF'
    }
    $inputs = $bookAudit.Worksheets.Item('Assumptions')
    foreach ($cell in $inputs.Range('B9:E9').Cells) {
        if (!$cell.HasFormula) { throw "Missing growth formula at $($cell.Address())" }
    }
    foreach ($row in 15,18,28) {
        if ($inputs.Cells.Item($row,4).Text -notmatch '^[0-9]{4}-[0-9]{2}-[0-9]{2}$') {
            throw "Invalid displayed date at D$row"
        }
    }
    $bookAudit.RemovePersonalInformation = $true
    $bookAudit.Save() # Save native Excel calculation results before disposable in-memory tests.
    $assumptionAudit = $bookAudit.Worksheets.Item('Assumptions')
    $forecastAudit = $bookAudit.Worksheets.Item('Forecast and DCF')
    $debtRate = [double]$assumptionAudit.Range('B18').Value2
    if ([math]::Abs($debtRate - 0.050521580833702915) -gt 1e-12) { throw 'Debt yield mismatch' }
    foreach ($col in 2..6) {
        if ($forecastAudit.Cells.Item(17,$col).Value2 -isnot [double] -or
            $forecastAudit.Cells.Item(14,$col).Value2 -ne $bookAudit.Worksheets.Item('Income Statement').Range('F14').Value2) {
            throw 'Incomplete forecast or incorrect other income override'
        }
    }
    $assumptionAudit.Range('G5').Value2 = 0.10
    $excelAudit.CalculateFullRebuild()
    $expectedRevenue = [double]$bookAudit.Worksheets.Item('Income Statement').Range('F5').Value2 * 1.10
    if ([math]::Abs([double]$forecastAudit.Range('B5').Value2 - $expectedRevenue) -gt 0.000001) {
        throw 'Revenue override failed to propagate'
    }
    $assumptionAudit.Range('G5').ClearContents()
    $excelAudit.CalculateFullRebuild()
    $assumptionAudit.Range('G17').ClearContents()
    $excelAudit.CalculateFullRebuild()
    if ($forecastAudit.Range('B43').Value2 -ne 'n.a.') { throw 'Missing premium produced a valuation' }
    if ($assumptionAudit.Range('B20').Value2 -ne 0.02) { throw 'Unexpected terminal growth' }
    $assumptionAudit.Range('B15').Value2 = 0.04
    $assumptionAudit.Range('G17').Value2 = 0.05
    $excelAudit.CalculateFullRebuild()
    $expectedCost = 0.04 + 0.05 * $assumptionAudit.Range('B16').Value2
    if ([math]::Abs($forecastAudit.Range('B29').Value2 - $expectedCost) -gt 1e-12) { throw 'CAPM beta mismatch' }
    $forecastAudit.Range('B29').Value2 = 0.10
    $forecastAudit.Range('B30').Value2 = 800.0
    $forecastAudit.Range('B31').Value2 = 200.0
    $assumptionAudit.Range('B19').Value2 = 0.25
    $excelAudit.CalculateFullRebuild()
    foreach ($col in 2..6) {
        $pretax = $forecastAudit.Cells.Item(15,$col).Value2
        $ebit = $forecastAudit.Cells.Item(13,$col).Value2
        if ([math]::Abs($forecastAudit.Cells.Item(16,$col).Value2 - 0.25*$pretax) -gt 0.000001 -or
            [math]::Abs($forecastAudit.Cells.Item(59,$col).Value2 - 0.75*$ebit) -gt 0.000001) {
            throw 'Tax rate did not propagate to earnings and FCFF'
        }
    }
    if ([math]::Abs([double]$forecastAudit.Range('B33').Value2 - (0.08 + 0.15 * $debtRate)) -gt 1e-12) { throw 'WACC mismatch' }
    $forecastAudit.Range('F24').Value2 = 100.0
    $forecastAudit.Range('B33').Value2 = 0.08
    $excelAudit.CalculateFullRebuild()
    if ([math]::Abs([double]$forecastAudit.Range('B36').Value2 - 1700) -gt 0.000001) { throw 'Terminal value mismatch' }
    $forecastAudit.Range('B33').Value2 = 0.02
    $excelAudit.CalculateFullRebuild()
    if ($forecastAudit.Range('B36').Value2 -ne 'n.a.') { throw 'WACC guard failed' }
    [pscustomobject]@{
        NativeRecalculation = 'passed'
        FormulaErrors = $formulaErrors.Count
        BalanceSheetReconciliation = 'passed'
        ForecastInputPropagation = 'passed'
        MissingInputGuard = 'passed'
        TerminalValueAndGrowthGuard = 'passed'
        ChartCount = $balanceAudit.ChartObjects().Count
    } | ConvertTo-Json
} finally {
    if ($null -ne $bookAudit) { $bookAudit.Close($false) }
    $excelAudit.Quit()
    [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($excelAudit)
}
