param([string]$scenario, [string]$variant)
$ErrorActionPreference = "Continue"
Add-Type -AssemblyName System.Drawing, System.Windows.Forms
Add-Type -Namespace Win -Name U -MemberDefinition @'
[DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);
[DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
[DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr h, System.Text.StringBuilder s, int n);
[DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetClassName(IntPtr h, System.Text.StringBuilder s, int n);
[DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
[DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
public delegate bool EnumProc(IntPtr h, IntPtr l);
[DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc p, IntPtr l);
[DllImport("user32.dll")] public static extern bool IsHungAppWindow(IntPtr h);
'@
$t0 = Get-Date
function Say($s) { Write-Host ("[{0,5:n1}] {1}" -f ((Get-Date) - $t0).TotalSeconds, $s) }
function Press([byte[]]$ks) { foreach ($k in $ks) { [Win.U]::keybd_event($k, 0, 0, [UIntPtr]::Zero); Start-Sleep -Milliseconds 60 }; [array]::Reverse($ks); foreach ($k in $ks) { [Win.U]::keybd_event($k, 0, 2, [UIntPtr]::Zero); Start-Sleep -Milliseconds 60 }; Start-Sleep -Milliseconds 700 }
function Title($h) { $s = New-Object Text.StringBuilder 200; [Win.U]::GetWindowText($h, $s, 200) | Out-Null; $c = New-Object Text.StringBuilder 200; [Win.U]::GetClassName($h, $c, 200) | Out-Null; $p = 0; [Win.U]::GetWindowThreadProcessId($h, [ref]$p) | Out-Null; "'$s' [$c] $((Get-Process -Id $p -ErrorAction SilentlyContinue).Name)($p)$(if ([Win.U]::IsHungAppWindow($h)) { ' HUNG' })" }
function State($what) {
	Say "STATE $what"
	Say "  foreground: $(Title ([Win.U]::GetForegroundWindow()))"
	$script:wins = @(); [Win.U]::EnumWindows({ param($h, $l) if ([Win.U]::IsWindowVisible($h)) { $x = Title $h; if ($x -match "nvda") { $script:wins += $x } }; $true }, [IntPtr]::Zero) | Out-Null
	$script:wins | ForEach-Object { Say "  window: $_" }
	Get-Process | Where-Object { $_.Name -match "nvda" } | ForEach-Object { Say "  process: $($_.Name)($($_.Id)) $(try { $_.Path } catch {})" }
}
function Shot($name) {
	$b = [Windows.Forms.Screen]::PrimaryScreen.Bounds; $bmp = New-Object Drawing.Bitmap $b.Width, $b.Height; $g = [Drawing.Graphics]::FromImage($bmp)
	try { $g.CopyFromScreen(0, 0, 0, 0, $bmp.Size) } catch { Say "no screenshot: $_"; return }
	$w = 800; $small = New-Object Drawing.Bitmap $bmp, $w, ([int]($b.Height * $w / $b.Width)); $m = New-Object IO.MemoryStream; $small.Save($m, [Drawing.Imaging.ImageFormat]::Jpeg)
	$s = [Convert]::ToBase64String($m.ToArray()); Write-Host "IMGBEGIN $name"; for ($i = 0; $i -lt $s.Length; $i += 3000) { Write-Host "IMG $($s.Substring($i, [Math]::Min(3000, $s.Length - $i)))" }; Write-Host "IMGEND"
}
function WaitTitle($re, $sec) { for ($i = 0; $i -lt $sec * 4; $i++) { $script:hit = $false; [Win.U]::EnumWindows({ param($h, $l) if ([Win.U]::IsWindowVisible($h) -and (Title $h) -match $re) { $script:hit = $true }; $true }, [IntPtr]::Zero) | Out-Null; if ($script:hit) { return $true }; Start-Sleep -Milliseconds 250 }; $false }
function Explore($exe, $arguments) { # start it the way a user does, from Explorer
	$l = "$env:TEMP\start$(Get-Random).lnk"; $sc = (New-Object -ComObject WScript.Shell).CreateShortcut($l); $sc.TargetPath = $exe; $sc.Arguments = $arguments; $sc.Save(); & explorer.exe $l }
function Log($path) { Say "LOG $path"; if (Test-Path $path) { Get-Content -Encoding UTF8 $path | Where-Object { $_ -notmatch "^(IO|DEBUG) - (?!speech|inputCore)" } | Select-Object -First 260 | ForEach-Object { Write-Host "  | $($_.Substring(0, [Math]::Min(260, $_.Length)))" } } else { Say "  missing" } }
$ENTER = 13; $TAB = 9; $SPACE = 32; $ALT = 18
Say "$([Environment]::OSVersion.VersionString) $env:PROCESSOR_ARCHITECTURE explorer: $((Get-Process explorer -ErrorAction SilentlyContinue).Count) uac: $((Get-ItemProperty HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System).EnableLUA)"
$launcher = (Get-ChildItem "output\nvda*.exe")[0].FullName; Say $launcher
$esr = "ESR|歡迎|Welcome|'NVDA'"
if ($scenario -eq "overNew") { # a newer version is installed and running
	Invoke-WebRequest "https://github.com/keyang556/nvda-esr/releases/download/release-2025.3.4/nvda_2025.3.4.exe" -OutFile "$env:TEMP\new.exe"
	Start-Process "$env:TEMP\new.exe" -ArgumentList "--install-silent" -Wait
	$n = (Get-ChildItem "$env:ProgramFiles*\NVDA\nvda.exe" | Select-Object -First 1).FullName; Say "newer NVDA: $n"
	Explore $n ""; Start-Sleep 20; State "newer NVDA started"; Press @($ENTER); Start-Sleep 3; State "newer NVDA, after Enter"
	Get-ChildItem "$env:APPDATA\nvda" -ErrorAction SilentlyContinue | ForEach-Object { Say "  config: $($_.Name)" }
}
$first = if ($variant -eq "dialog") { "NVDA ESR" } else { "'NVDA'" }
Explore $launcher $(if ($scenario -eq "debug") { "--debug-logging" } else { "" })
Say "dialog appeared: $(WaitTitle $first 60)"; Start-Sleep 4; State "launcher started"; Shot "1"
if ($variant -eq "dialog") { Press @($ENTER); Start-Sleep 5; State "after Continue"; Shot "2" }
Press @($ALT, 0x41); State "after Alt+A"
if ($scenario -eq "install") { Press @($ALT, 0x49); Start-Sleep 4; State "install"; Press @($ALT, 0x43); Start-Sleep 25; State "after installing"; Shot "3"; Press @($ENTER); Start-Sleep 15; State "installed copy?"; Shot "4" }
else { Press @($ALT, 0x43); Start-Sleep 5; State "after Continue running"; Shot "3" }
Log "$env:TEMP\nvda.log"; Log "$env:TEMP\nvda-old.log"
if ($scenario -eq "install") {
	Get-Process | Where-Object { $_.Name -match "nvda" } | Stop-Process -Force; Start-Sleep 2
	$d = (Get-ChildItem "${env:ProgramFiles(x86)}\NVDA", "$env:ProgramFiles\NVDA" -ErrorAction SilentlyContinue | Where-Object Name -eq "nvda.exe" | Select-Object -First 1).DirectoryName; Say "installed: $d"
	Explore "$d\nvda_slave.exe" "launchNVDA -r"; Start-Sleep 12; State "started with the desktop shortcut"; Shot "5"; Press @($ENTER); Start-Sleep 4; State "after Continue"; Log "$env:TEMP\nvda.log"
	Explore "$d\nvda_slave.exe" "launchNVDA -r"; Start-Sleep 14; State "restarted while running"; Shot "6"; Log "$env:TEMP\nvda.log"
}
Get-WinEvent -FilterHashtable @{ LogName = "Application"; ProviderName = "Application Error", "Windows Error Reporting", "Application Hang" } -MaxEvents 6 -ErrorAction SilentlyContinue | Where-Object { $_.Message -match "nvda" } | ForEach-Object { Say "EVENT $($_.Message.Substring(0, [Math]::Min(500, $_.Message.Length)))" }
exit 0
