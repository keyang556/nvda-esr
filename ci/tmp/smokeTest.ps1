param([string]$launcherDir = "output")
$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Windows.Forms
$work = "$env:RUNNER_TEMP\smoke"
New-Item -ItemType Directory -Force "$work\config" | Out-Null
$failed = $false
function ShowLog($path, $pattern) {
	Get-Content -Encoding UTF8 $path | Select-String -Pattern $pattern -Context 0, 14 | Select-Object -First 25 | ForEach-Object { Write-Host $_ }
}
function WaitForLog($path, $pattern, $seconds) {
	for ($i = 0; $i -lt $seconds * 2; $i++) {
		if ((Test-Path $path) -and (Select-String -Path $path -Encoding utf8 -Pattern $pattern -Quiet)) { return $true }
		Start-Sleep -Milliseconds 500
	}
	return $false
}
Write-Host (Get-CimInstance Win32_OperatingSystem).Caption (Get-CimInstance Win32_OperatingSystem).Version
$launcher = (Get-ChildItem "$launcherDir\nvda*.exe")[0].FullName
Write-Host "== Installing $launcher"
$p = Start-Process $launcher -ArgumentList "--install-silent", "--debug-logging", "--log-file", "$work\install.log" -PassThru
if (!$p.WaitForExit(180000)) { Write-Host "The launcher timed out"; $failed = $true } else { Write-Host "Launcher exit code: $($p.ExitCode)" }
ShowLog "$work\install.log" "^(ERROR|CRITICAL|WARNING)"
$nvda = "${env:ProgramFiles(x86)}\NVDA"
Get-ChildItem $nvda | Format-Table Name, Length | Out-String | Write-Host
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zip = [System.IO.Compression.ZipFile]::OpenRead("$nvda\library.zip")
foreach ($m in "utils/security", "utils/__init__", "winAPI/_wtsApi32", "winAPI/sessionTracking", "NVDAObjects/lockscreen", "appModules/notepadPlusPlus", "appModules/notepad++", "appModules/lockapp") {
	$e = $zip.Entries | Where-Object { $_.FullName -match ("^" + [regex]::Escape($m) + "\.py[oc]$") }
	Write-Host "$m : $($e.FullName)"
	if (!$e) { $failed = $true }
}
"schemaVersion = 2`r`n[general]`r`n`tshowWelcomeDialogAtStartup = False`r`n[update]`r`n`tautoCheck = False`r`n" | Out-File -Encoding ascii "$work\config\nvda.ini"
Write-Host "== Starting NVDA"
$log = "$work\nvda.log"
$p = Start-Process "$nvda\nvda.exe" -ArgumentList "--debug-logging", "--log-file", $log, "--config-path", "$work\config" -PassThru
if (!(WaitForLog $log "NVDA initialized" 90)) { Write-Host "NVDA did not start"; $failed = $true }
Start-Sleep 3
function TestEditor($name, $exe, $arguments) {
	Write-Host "== $name"
	$editor = Start-Process $exe -ArgumentList $arguments -PassThru
	if (!(WaitForLog $log "Speaking .*$name" 40)) { Write-Host "$name was not announced"; $script:failed = $true }
	Start-Sleep 3
	foreach ($key in "^{HOME}", "{DOWN}", "{DOWN}", "{RIGHT}") {
		[System.Windows.Forms.SendKeys]::SendWait($key)
		Start-Sleep 1
	}
	foreach ($text in "second line of $name", "third line of $name") {
		if (!(WaitForLog $log "Speaking .*$text" 5)) { Write-Host "'$text' was not read"; $script:failed = $true }
	}
	Stop-Process -Id $editor.Id -Force -ErrorAction SilentlyContinue
	Start-Sleep 2
}
"first line of Notepad`r`nsecond line of Notepad`r`nthird line of Notepad" | Out-File -Encoding ascii "$work\text.txt"
TestEditor "Notepad" "notepad.exe" "$work\text.txt"
choco install notepadplusplus -y --no-progress | Select-Object -Last 4 | Write-Host
$npp = "$env:ProgramFiles\Notepad++\notepad++.exe"
Write-Host "Notepad++ $((Get-Item $npp).VersionInfo.FileVersion)"
"first line of Notepad++`r`nsecond line of Notepad++`r`nthird line of Notepad++" | Out-File -Encoding ascii "$work\npp.txt"
$editor = Start-Process $npp -ArgumentList "-nosession", "-multiInst", "$work\npp.txt" -PassThru
Start-Sleep 10
foreach ($key in "^{HOME}", "{DOWN}", "{DOWN}", "{RIGHT}") {
	[System.Windows.Forms.SendKeys]::SendWait($key)
	Start-Sleep 1
}
foreach ($text in "second line of Notepad\+\+", "third line of Notepad\+\+") {
	if (!(WaitForLog $log "Speaking .*$text" 5)) { Write-Host "'$text' was not read"; $failed = $true }
}
Stop-Process -Id $editor.Id -Force -ErrorAction SilentlyContinue
Write-Host "== Locking the session"
$before = (Get-Content $log).Count
rundll32.exe "user32.dll,LockWorkStation"
Write-Host "Locked state noticed: $(WaitForLog $log 'Windows is now locked' 20)"
Start-Sleep 5
[System.Windows.Forms.SendKeys]::SendWait("{DOWN}")
Start-Sleep 2
Get-Content -Encoding UTF8 $log | Select-Object -Skip $before -First 120 | Write-Host
Write-Host "== Quitting NVDA"
$q = Start-Process "$nvda\nvda.exe" -ArgumentList "--quit" -PassThru
if (!$p.WaitForExit(30000)) { Write-Host "NVDA did not quit"; $failed = $true; Stop-Process -Id $p.Id -Force }
Write-Host "== Speech"
Select-String -Path $log -Encoding utf8 -Pattern "Speaking \[|Input: " | Select-Object -First 60 | ForEach-Object { Write-Host $_.Line }
Write-Host "== Errors"
ShowLog $log "^(ERROR|CRITICAL|WARNING)"
Write-Host "== Lock state"
ShowLog $log "session|locked"
Write-Host "== Head of the log"
Get-Content -Encoding UTF8 $log -TotalCount 40 | Write-Host
if ($failed) { throw "The smoke test failed" }
