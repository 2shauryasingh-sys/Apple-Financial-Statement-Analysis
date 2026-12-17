param([Parameter(Mandatory)][string]$RunFolder)
$ErrorActionPreference = 'Stop'
$rows = @(Import-Csv (Join-Path $RunFolder 'annual_returns.csv'))
$erp = Import-Csv (Join-Path $RunFolder 'market_data.csv') | Where-Object metric -eq 'equity_risk_premium'
if ($erp.status -ne 'available' -or $rows.Count -lt 98) { throw 'Incomplete annual history' }
$file = (Resolve-Path "$PSScriptRoot/../models/Apple_Investment_Analysis.xlsx").Path
$app = New-Object -ComObject Excel.Application
$app.Visible = $false
$app.DisplayAlerts = $false
$book = $null
try {
    $book = $app.Workbooks.Open($file, 0, $false)
    if ($book.ReadOnly) { throw 'Close the locked Excel workbook before retrying' }
    $sheet = $book.Worksheets.Item('Assumptions')
    if ($null -ne $sheet.Range('B17').Value2 -and !$sheet.Range('B17').HasFormula) { throw 'Preserving manual ERP override' }
    $sheet.Range('A47').Value2 = 'Annual equity risk premium'
    $sheet.Range('A48').Value2 = 'Year'
    $sheet.Range('B48').Value2 = 'Stocks'
    $sheet.Range('C48').Value2 = '10Y bonds'
    $sheet.Range('D48').Value2 = 'Difference'
    $sheet.Range('A47:D48').Font.Bold = $true
    $last = 48 + $rows.Count
    $data = [object[,]]::new($rows.Count,3)
    for ($i=0; $i -lt $rows.Count; $i++) {
        if ([int]$rows[$i].year -ne 1928+$i) { throw 'Invalid calendar year sequence' }
        $data[$i,0] = [double]$rows[$i].year
        $data[$i,1] = [double]$rows[$i].stock_return
        $data[$i,2] = [double]$rows[$i].treasury_return
    }
    $sheet.Range("A49:C$last").Value2 = $data
    $sheet.Range("D49:D$last").FormulaR1C1 = '=IF(COUNT(RC[-2]:RC[-1])=2,RC[-2]-RC[-1],"n.a.")'
    $sheet.Range("B49:D$last").NumberFormat = '0.00%'
    $sheet.Range('B17').Formula = ('=IF(COUNT(D49:D{0})={1},AVERAGE(D49:D{0}),"n.a.")' -f $last,$rows.Count)
    $sheet.Range('B17').NumberFormat = '0.0000%'
    $sheet.Range('B17').Interior.Pattern = -4142
    $sheet.Range('D17').Value2 = "1928-$($rows[-1].year) annual average"
    $summary = $book.Worksheets.Item('Summary')
    if ($summary.Range('B28').Value2 -eq 'Market premium, debt value and capital spending coverage.') {
        $summary.Range('B28').Value2 = 'Debt market value and capital spending coverage.'
    }
    [void]$sheet.UsedRange.Columns.AutoFit()
    [void]$sheet.UsedRange.Rows.AutoFit()
    $app.CalculateFullRebuild()
    if ([math]::Abs([double]$sheet.Range('B17').Value2 - [double]$erp.value) -gt 1e-12) { throw 'ERP mismatch' }
    $book.RemovePersonalInformation = $true
    $book.Save()
} finally {
    if ($null -ne $book) { $book.Close($false) }
    $app.Quit()
    [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($app)
}
