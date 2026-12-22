# Run only after approval of the 19:00 Eastern weekday schedule.
[CmdletBinding(SupportsShouldProcess)]
param()
$ErrorActionPreference='Stop'
$root=(Resolve-Path "$PSScriptRoot/..").Path
$python=(Resolve-Path "$root/.venv/Scripts/python.exe").Path
$action=New-ScheduledTaskAction -Execute $python -Argument '"src/pipeline.py" --reports' -WorkingDirectory $root
if ((Get-TimeZone).Id -ne 'Eastern Standard Time') { throw 'Eastern time zone required for this local schedule' }
$trigger=New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At '19:00'
$options=New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
$user=New-ScheduledTaskPrincipal -UserId ([Security.Principal.WindowsIdentity]::GetCurrent().Name) -LogonType Interactive -RunLevel Limited
$name='Apple investment analysis refresh'
if($PSCmdlet.ShouldProcess($name,'Register weekday refresh at 19:00 Eastern')){
 Register-ScheduledTask -TaskName $name -Principal $user -Trigger $trigger -Action $action -Settings $options
}
