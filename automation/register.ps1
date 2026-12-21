# Run only after approval of the 19:00 local schedule.
[CmdletBinding(SupportsShouldProcess)]
param()
$ErrorActionPreference='Stop'
$root=(Resolve-Path "$PSScriptRoot/..").Path
$python=(Resolve-Path "$root/.venv/Scripts/python.exe").Path
$action=New-ScheduledTaskAction -Execute $python -Argument '"src/pipeline.py" --reports' -WorkingDirectory $root
$trigger=New-ScheduledTaskTrigger -Daily -At '19:00'
$options=New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -StartWhenAvailable
$user=New-ScheduledTaskPrincipal -UserId ([Security.Principal.WindowsIdentity]::GetCurrent().Name) -LogonType Interactive -RunLevel Limited
$name='Apple investment analysis refresh'
if($PSCmdlet.ShouldProcess($name,'Register daily refresh at 19:00')){
 Register-ScheduledTask -TaskName $name -Principal $user -Trigger $trigger -Action $action -Settings $options
}
