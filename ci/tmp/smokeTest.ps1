param([string]$which = "new")
$ErrorActionPreference = "Stop"
Add-Type -Namespace Win -Name Keys -MemberDefinition '[DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);'
# Unlike SendKeys, this doesn't block the keys which NVDA passes on.
function Press([byte[]]$keys) {
	foreach ($k in $keys) { [Win.Keys]::keybd_event($k, 0, $(if ($k -ge 0x21 -and $k -le 0x28) { 1 } else { 0 }), [UIntPtr]::Zero); Start-Sleep -Milliseconds 80 }
	[array]::Reverse($keys)
	foreach ($k in $keys) { [Win.Keys]::keybd_event($k, 0, $(if ($k -ge 0x21 -and $k -le 0x28) { 3 } else { 2 }), [UIntPtr]::Zero); Start-Sleep -Milliseconds 80 }
}
$work = "$env:RUNNER_TEMP\smoke"
New-Item -ItemType Directory -Force "$work\config" | Out-Null
$script:failed = $false
function WaitForLog($path, $pattern, $seconds) {
	for ($i = 0; $i -lt $seconds * 4; $i++) {
		if ((Test-Path $path) -and (Select-String -Path $path -Encoding utf8 -Pattern $pattern -Quiet)) { return $true }
		Start-Sleep -Milliseconds 250
	}
	return $false
}
function Check($what, $ok) {
	Write-Host "CHECK $(if ($ok) { 'ok    ' } else { 'FAILED' }) $what"
	if (!$ok) { $script:failed = $true }
}
Write-Host (Get-CimInstance Win32_OperatingSystem).Caption (Get-CimInstance Win32_OperatingSystem).Version
if ($which -eq "official") {
	$launcher = "$work\official.exe"
	curl.exe -sSfL -o $launcher "https://www.nvaccess.org/download/nvda/releases/2017.3/nvda_2017.3.exe"
} else {
	$launcher = (Get-ChildItem "output\nvda*.exe")[0].FullName
}
Write-Host "== Installing $launcher"
$p = Start-Process $launcher -ArgumentList "--install-silent", "--debug-logging", "--log-file", "$work\install.log" -PassThru
Check "installer finished" $p.WaitForExit(180000)
Check "installer exit code" ($p.ExitCode -eq 0)
$nvda = "${env:ProgramFiles(x86)}\NVDA"
"schemaVersion = 2`r`n[general]`r`n`tshowWelcomeDialogAtStartup = False`r`n[update]`r`n`tautoCheck = False`r`n[speech]`r`n`tsynth = silence`r`n" | Out-File -Encoding ascii "$work\config\nvda.ini"
$log = "$work\nvda.log"
$p = Start-Process "$nvda\nvda.exe" -ArgumentList "--debug-logging", "--log-file", $log, "--config-path", "$work\config" -PassThru
Check "NVDA started" (WaitForLog $log "NVDA initialized" 90)
Start-Sleep 5
function TestEditor($name, $exe, $file, $arguments) {
	Write-Host "== $name"
	"alpha first`r`nbravo second`r`ncharlie third`r`ndelta fourth`r`n" | Out-File -Encoding ascii "$work\$file"
	$before = (Get-Content $log).Count
	$editor = Start-Process $exe -ArgumentList ($arguments + "$work\$file") -PassThru
	Start-Sleep 12
	foreach ($keys in @(0x11, 0x24), @(0x28), @(0x28), @(0x28), @(0x27), @(0x26)) {
		Press $keys
		Start-Sleep 2
	}
	$new = Get-Content -Encoding UTF8 $log | Select-Object -Skip $before
	foreach ($text in "bravo second", "charlie third", "delta fourth") {
		Check "$name read '$text'" ([bool]($new | Select-String -Pattern "Speaking .*$text"))
	}
	$new | Select-String -Pattern "^Speaking |^Input: |^(ERROR|CRITICAL|WARNING)|^Traceback|^  File|Error" | ForEach-Object { Write-Host "    $($_.Line)" }
	Stop-Process -Id $editor.Id -Force -ErrorAction SilentlyContinue
	Start-Sleep 2
}
TestEditor "Notepad" "notepad.exe" "text.txt" @()
choco install notepadplusplus -y --no-progress | Select-Object -Last 1 | Out-Null
$npp = "$env:ProgramFiles\Notepad++\notepad++.exe"
Write-Host "Notepad++ $((Get-Item $npp).VersionInfo.FileVersion)"
TestEditor "Notepad++" $npp "npp.txt" @("-nosession", "-multiInst")
Check "Notepad++ did not crash" (!(Get-WinEvent -FilterHashtable @{LogName = "Application"; Id = 1000 } -ErrorAction SilentlyContinue | Where-Object { $_.Message -match "notepad\+\+" }))
if ($which -eq "new") {
	Write-Host "== Locking the session"
	$before = (Get-Content $log).Count
	rundll32.exe "user32.dll,LockWorkStation"
	Check "locked state noticed" (WaitForLog $log "Windows is now locked" 20)
	Start-Sleep 3
	Get-Content -Encoding UTF8 $log | Select-Object -Skip $before -First 60 | ForEach-Object { Write-Host "    $_" }
}
Write-Host "== Quitting NVDA"
$q = Start-Process "$nvda\nvda.exe" -ArgumentList "--quit" -PassThru
$quit = $p.WaitForExit(30000)
if ($which -eq "new") { Write-Host "Quit while locked: $quit" } else { Check "NVDA quit" $quit }
Write-Host "== Errors of the installer and of NVDA"
foreach ($l in "$work\install.log", $log) {
	Write-Host "-- $l"
	Get-Content -Encoding UTF8 $l | Select-String -Pattern "^(ERROR|CRITICAL|WARNING)" -Context 0, 12 | Select-Object -First 15 | ForEach-Object { Write-Host $_ }
}
Write-Host "== Head of the log"
Get-Content -Encoding UTF8 $log -TotalCount 14 | Write-Host
if ($script:failed) { exit 1 }
