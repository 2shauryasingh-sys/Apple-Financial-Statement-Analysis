param([Parameter(Mandatory)][string]$RunFolder,[switch]$Historical)
$ErrorActionPreference='Stop'
$source=(Resolve-Path "$PSScriptRoot/../models/Apple_Investment_Analysis.xlsx").Path
$folder=(Resolve-Path $RunFolder).Path
$target=Join-Path $folder 'Apple_Investment_Analysis.xlsx'
if(Test-Path $target){throw 'Output already exists'}
$meta=Get-Content "$folder/manifest.json" -Raw | ConvertFrom-Json
$market=@{}
Import-Csv "$folder/market_data.csv" | ForEach-Object {$market[$_.metric]=$_}
if($meta.latest_fiscal_year -ne 2026){throw 'Review annual inputs before rolling the Excel model'}
if(!$Historical -and !$meta.indicative_dcf.intrinsic_value){throw 'Incomplete market inputs'}
$rows=Import-Csv "$folder/statement_detail.csv" -Encoding UTF8
if(Test-Path (Join-Path (Split-Path $source) '~$Apple_Investment_Analysis.xlsx')){throw 'Workbook is open'}
$app=New-Object -ComObject Excel.Application
$app.Visible=$false
$app.DisplayAlerts=$false
$book=$null
try{
 $book=$app.Workbooks.Open($source,0,$true)
 $ass=$book.Worksheets.Item('Assumptions')
 if(!$Historical){
  foreach($pair in @{'15'='risk_free_rate';'16'='beta';'22'='market_price'}.GetEnumerator()){
   $m=$market[$pair.Value]
   if($m.status -ne 'available' -or [double]$m.value -le 0){throw 'Missing quote or rate'}
   $ass.Range("B$($pair.Key)").Value2=[double]$m.value
   $ass.Range("D$($pair.Key)").Value2=[double]([DateTimeOffset]::Parse($m.observed_at).UtcDateTime.ToOADate())
   $ass.Range("D$($pair.Key)").NumberFormat='yyyy-mm-dd hh:mm'
  }
 }
 foreach($name in 'Stockholders Equity','Cash Flows'){
  $sheet=$book.Worksheets.Item($name)
  $cash=$name -eq 'Cash Flows'
  $line=if($cash){22}else{13}
  [void]$sheet.Range("A${line}:F60").ClearContents()
  $groups=if($cash){@('Operating','Investing','Financing')}else{@('Common stock','Retained','Accumulated other')}
  $endRows=@()
  $index=0
  foreach($g in $groups){
   $part=@($rows|Where-Object {$_.sheet -eq $name -and ($_.section.StartsWith($g) -or ($g -eq 'Retained' -and $_.section -eq 'Accumulated deficit')) -and $_.label -notmatch '^(Cash |Cash,|Increase|Decrease|Total share|Ending balances)'})
   $sheet.Range("A$line").Value2=$g
   $line++
   $first=$line
   foreach($label in ($part.label|Select-Object -Unique)){
    $sheet.Range("A$line").Value2=$label
    foreach($record in ($part|Where-Object label -eq $label)){
     $col=[int]$record.fiscal_year-2020
     if($col -lt 2 -or $col -gt 6){throw 'Unexpected annual period'}
     $sheet.Cells.Item($line,$col).Value2=[double]$record.millions
    }
    $line++
   }
   $endRows+=$line
   $sheet.Range("A$line").Value2=if($cash){'Calculated cash flow'}else{'Calculated closing balance'}
   $sheet.Range("B$line").Formula="=SUM(B${first}:B$($line-1))"
   $sheet.Range("A$($line+1)").Value2='Difference'
   $sheet.Range("B$($line+1)").Formula="=B${line}-B$($index+5)"
   [void]$sheet.Range("B${line}:F$($line+1)").FillRight()
   $line+=3
   $index++
  }
  if($cash){
   $sheet.Range('B11').Value2=[double]($rows|Where-Object {$_.sheet -eq $name -and $_.section -eq 'Opening' -and $_.fiscal_year -eq '2022'}).millions
   $sheet.Range('B12').Formula='=B11+B8-B10'
  }
  $sheet.Range("B13:F$line").NumberFormat='#,##0;(#,##0);0'
  $app.CalculateFullRebuild()
  foreach($n in $endRows){
   foreach($col in 2..6){if($sheet.Cells.Item(($n+1),$col).Value2 -ne 0){throw "$name difference at $n column $col"}}
  }
 }
 foreach($s in $book.Worksheets){
  [void]$s.UsedRange.Columns.AutoFit()
  [void]$s.UsedRange.Rows.AutoFit()
  $errors=$null
  try{$errors=$s.UsedRange.SpecialCells(-4123,16)}catch{}
  if($null -ne $errors){throw "Formula error on $($s.Name)"}
 }
 $dcf=$book.Worksheets.Item('Forecast and DCF')
 $expected=if($Historical){137.82905711}else{$meta.indicative_dcf.intrinsic_value}
 if([math]::Abs([double]$dcf.Range('B43').Value2-$expected) -gt 0.000001){throw 'DCF mismatch. Check manual overrides.'}
 $book.RemovePersonalInformation=$true
 $book.SaveCopyAs($target)
}finally{
 if($book){$book.Close($false)}
 $app.Quit()
 [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($app)
}
