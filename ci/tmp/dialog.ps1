$ErrorActionPreference = "Stop"
Add-Type -Namespace Win -Name U -MemberDefinition @'
[DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);
[DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr FindWindow(string cls, string title);
[DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
[DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
'@
$script:failed = $false
function Check($what, $ok) { Write-Host "CHECK $(if ($ok) { 'ok    ' } else { 'FAILED' }) $what"; if (!$ok) { $script:failed = $true } }
function Press([byte]$k) { [Win.U]::keybd_event($k, 0, 0, [UIntPtr]::Zero); Start-Sleep -Milliseconds 80; [Win.U]::keybd_event($k, 0, 2, [UIntPtr]::Zero); Start-Sleep -Milliseconds 700 }
function FindDialog($seconds) {
	for ($i = 0; $i -lt $seconds * 4; $i++) { $h = [Win.U]::FindWindow([NullString]::Value, "NVDA ESR"); if ($h -ne [IntPtr]::Zero) { return $h }; Start-Sleep -Milliseconds 250 }
	return [IntPtr]::Zero
}
$work = "$env:RUNNER_TEMP\dlg"; New-Item -ItemType Directory -Force $work | Out-Null
$launcher = (Get-ChildItem "output\nvda*.exe")[0].FullName
$p = Start-Process $launcher -ArgumentList "--install-silent" -PassThru
Check "silent install without a dialog" $p.WaitForExit(120000)
$nvda = "${env:ProgramFiles(x86)}\NVDA\nvda.exe"
function Test($name, $exe, $lang, $extra, [byte[]]$keys) {
	Write-Host "== $name"
	$dir = "$work\$name"; New-Item -ItemType Directory -Force $dir | Out-Null
	"schemaVersion = 2`r`n[general]`r`n`tlanguage = $lang`r`n[update]`r`n`tautoCheck = False`r`n[speech]`r`n`tsynth = silence`r`n" | Out-File -Encoding ascii "$dir\nvda.ini"
	$script:log = "$dir\nvda.log"
	$script:proc = Start-Process $exe -ArgumentList (@("--debug-logging", "--log-file", $script:log, "--config-path", $dir) + $extra) -PassThru
	$script:h = FindDialog 40
	if ($keys) {
		Check "$name shows the dialog" ($script:h -ne [IntPtr]::Zero)
		Start-Sleep 3
		Write-Host "in the foreground by itself: $([Win.U]::GetForegroundWindow() -eq $script:h)"
		if ([Win.U]::GetForegroundWindow() -ne $script:h) { [Win.U]::SetForegroundWindow($script:h) | Out-Null; Start-Sleep 2 }
		foreach ($k in $keys) { Press $k }
		Start-Sleep 4
	}
	$script:speech = @()
	if (Test-Path $script:log) { $script:speech = Get-Content -Encoding UTF8 $script:log | Where-Object { $_ -match "^Speaking \[|^Input:|^(ERROR|CRITICAL)" } | ForEach-Object { $_ -replace "\\u([0-9a-f]{4})", { [char][Convert]::ToInt32($_.Groups[1].Value, 16) } } }
	$script:speech | ForEach-Object { Write-Host "    $_" }
}
function Quit { Start-Process $nvda -ArgumentList "--quit" -Wait; Start-Sleep 3; Get-Process nvda, nvda_noUIAccess -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue; Start-Sleep 1 }
$TAB = 9; $ENTER = 13; $ESC = 27
Test "continue" $nvda "en" @() @($ENTER)
Check "message about the official version is read" ([bool]($speech -match "newer official version of NVDA"))
Check "the welcome dialog follows" ([bool]($speech -match "Welcome to NVDA"))
Check "NVDA is running" (!$proc.HasExited)
Quit
Test "chinese" $nvda "zh_TW" @() @($ESC)
Check "message is read in Chinese" ([bool]($speech -match "您的系統符合 NVDA 官方新版的系統需求"))
Check "button is read in Chinese" ([bool]($speech -match "繼續執行 NVDA ESR"))
Check "NVDA is running after Escape" (!$proc.HasExited)
Quit
Test "exit" $nvda "en" @() @($TAB, $TAB, $ENTER)
Check "NVDA exits" $proc.WaitForExit(15000)
Quit
Test "download" $nvda "en" @() @($TAB, $ENTER)
Check "NVDA is running after download" (!$proc.HasExited)
Check "the welcome dialog follows the download" ([bool]($speech -match "Welcome to NVDA"))
$b = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match "nvaccess.org/download" }
Check "the official download page is opened" ([bool]$b)
$b | Select-Object -First 1 | ForEach-Object { Write-Host "    $($_.CommandLine)" }
Get-Process msedge, chrome, firefox -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
Quit
Test "launcher" $launcher "en" @() @($ENTER)
Check "the launcher dialog follows" ([bool]($speech -match "License Agreement"))
Quit
Test "minimal" $nvda "en" @("--minimal") $null
Check "no dialog with --minimal" ($h -eq [IntPtr]::Zero)
Quit
Test "secure" $nvda "en" @("--secure") $null
Check "no dialog in secure mode" ($h -eq [IntPtr]::Zero -and !$proc.HasExited)
Quit
if ($script:failed) { exit 1 }
