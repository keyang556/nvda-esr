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
Add-Type -TypeDefinition @'
using System; using System.Runtime.InteropServices;
[Guid("A95664D2-9614-4F35-A746-DE8DB63617E6"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)] interface IEnum { int a(); [PreserveSig] int GetDefaultAudioEndpoint(int f, int r, out IDev d); }
[Guid("D666063F-1587-4E43-81F1-B948E807363F"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)] interface IDev { [PreserveSig] int Activate(ref Guid i, int c, IntPtr p, [MarshalAs(UnmanagedType.IUnknown)] out object o); }
[Guid("C02216F6-8C67-4B5B-9D00-D008E73E0064"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)] interface IMeter { [PreserveSig] int GetPeakValue(out float p); }
[ComImport, Guid("BCDE0395-E52F-467C-8E3D-C4579291692E")] class Enumr { }
public static class Audio { static IMeter m;
 public static string Init() { try { IDev d; int r = ((IEnum)new Enumr()).GetDefaultAudioEndpoint(0, 1, out d); if (r != 0) return "no device " + r.ToString("x"); object o; Guid g = typeof(IMeter).GUID; r = d.Activate(ref g, 23, IntPtr.Zero, out o); m = (IMeter)o; return "device ok"; } catch (Exception e) { return "error " + e.Message; } }
 public static float Peak(int ms) { float best = 0; if (m == null) return -1; for (int i = 0; i < ms / 10; i++) { float p; m.GetPeakValue(out p); if (p > best) best = p; System.Threading.Thread.Sleep(10); } return best; } }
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
$ENTER = 13; $TAB = 9; $ALT = 18; $CTRL = 17
Get-Service Audiosrv, AudioEndpointBuilder | ForEach-Object { Say "service $($_.Name) $($_.Status)" }
Say "audio: $([Audio]::Init())"
# the initial setup of Windows 11 and the start menu keep the foreground
for ($i = 0; $i -lt 12; $i++) {
	$f = Title ([Win.U]::GetForegroundWindow()); Say "foreground before: $f"
	if ($f -notmatch "Microsoft account|Search|Start|CoreWindow|Shell_Experience") { break }
	Get-Process WWAHost, CloudExperienceHost*, WebExperienceHost*, UserOOBEBroker -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
	Start-Sleep 1; Press @(27); (New-Object -ComObject Shell.Application).MinimizeAll(); Start-Sleep 1 }
$launcher = (Get-ChildItem "output\nvda*.exe")[0].FullName; Say $launcher
$script:bad = $false
function Peak($what) { $p = [Audio]::Peak(2500); Say "PEAK $what $p"; $p -gt 0.01 }
function Check($what, $ok) { Write-Host "CHECK $(if ($ok) { 'ok    ' } else { 'FAILED' }) $scenario $variant $what" }
$cfg = "$env:TEMP\cfg"; New-Item -ItemType Directory -Force "$cfg\globalPlugins" | Out-Null; Copy-Item ci\tmp\diag.py "$cfg\globalPlugins\diag.py"
"schemaVersion = 2`r`n[update]`r`n`tautoCheck = False`r`n" | Out-File -Encoding ascii "$cfg\nvda.ini"
$where, $mode = $scenario -split "-"; [Environment]::SetEnvironmentVariable("ESRDIAG", $mode, "User"); $env:ESRDIAG = $mode
if ($where -eq "launcher") { $exe = $launcher } else { Start-Process $launcher -ArgumentList "--install-silent" -Wait; $exe = (Get-ChildItem "${env:ProgramFiles(x86)}\NVDA\nvda.exe").FullName }
$log = "$env:TEMP\test.log"; $a = "--debug-logging --log-file `"$log`" --config-path `"$cfg`""
$next = if ($where -eq "launcher") { "'NVDA' \[" } else { "Welcome" }
$cores = [Environment]::ProcessorCount; $bad = 0; $nested = 0; $n = 0
while (((Get-Date) - $t0).TotalSeconds -lt 330 -and $n -lt 30) {
	$n++; Remove-Item $log -ErrorAction SilentlyContinue
	$load = @(); if ($n % 2 -eq 0) { $load = 1..$cores | ForEach-Object { Start-Process pwsh -ArgumentList "-NoProfile", "-Command", "`$e=(Get-Date).AddSeconds(40); while ((Get-Date) -lt `$e) {}" -PassThru -WindowStyle Hidden } }
	Explore $exe $a
	$seen = WaitTitle "NVDA ESR" 40; Start-Sleep -Milliseconds 700; $fg = (Title ([Win.U]::GetForegroundWindow())) -match "NVDA ESR"
	Press @($CTRL); Press @($TAB); Press @(0x10, $TAB); Press @($ENTER); $ok = WaitTitle $next 12
	$l = @(if (Test-Path $log) { Get-Content -Encoding UTF8 $log }); $st = "$($l -match 'DIAG dialog requested')" -replace ".*stack: ", ""
	$isNested = $st -ne "<module> > main > MainLoop > MainLoop > <lambda> > ask > stackNames"; if ($isNested) { $nested++ }
	$tabs = @($l -match "^Speaking.*(Download the official|Continue using NVDA)").Count
	if (!$ok -or !$seen) { $bad++ }
	Say "START $n load=$($load.Count) dialog=$seen foreground=$fg spoken=$tabs next=$ok nested=$isNested $(if ($isNested) { $st })"
	if (!$ok) { State "failure"; $l | Select-Object -Last 25 | ForEach-Object { Write-Host "  | $($_.Substring(0, [Math]::Min(200, $_.Length)))" }; if ($bad -le 2) { Shot "fail$n" } }
	$load | Stop-Process -Force -ErrorAction SilentlyContinue
	Get-Process | Where-Object { $_.Name -match "^nvda" } | Stop-Process -Force -ErrorAction SilentlyContinue; Start-Sleep -Milliseconds 700
}
Say "TOTAL $scenario $variant starts=$n failed=$bad nested=$nested"
exit 0
