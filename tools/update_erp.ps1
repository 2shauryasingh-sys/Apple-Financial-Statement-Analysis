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
    if ($sheet.Range('D17').Value2 -notmatch '^1928-([0-9]{4})$') { throw 'Unexpected ERP period' }
    $end = [int]$Matches[1]
    $sum = 0.0
    foreach ($i in 0..($rows.Count-1)) {
        $row = $rows[$i]
        if ([int]$row.year -ne 1928+$i) { throw 'Invalid calendar year sequence' }
        $sum += [double]$row.stock_return - [double]$row.treasury_return
        if ([int]$row.year -eq $end -and [math]::Abs($sum/($i+1) - [double]$sheet.Range('B17').Value2) -gt 1e-12) {
            throw 'Existing premium differs from matching history. Check for manual override or source revision.'
        }
    }
    if ($end -lt 1928 -or $end -gt [int]$rows[-1].year -or [math]::Abs($sum/$rows.Count - [double]$erp.value) -gt 1e-12) {
        throw 'ERP history mismatch'
    }
    $sheet.Range('B17').Value2 = [double]$erp.value
    $sheet.Range('B17').NumberFormat = '0.00%'
    $sheet.Range('D17').Value2 = "1928-$($rows[-1].year)"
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
