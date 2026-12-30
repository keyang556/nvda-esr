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
Add-Type -TypeDefinition @'
using System; using System.Runtime.InteropServices;
public static class IL { [DllImport("kernel32")] static extern IntPtr OpenProcess(int a, bool b, int p); [DllImport("advapi32")] static extern bool OpenProcessToken(IntPtr h, int a, out IntPtr t); [DllImport("advapi32")] static extern bool GetTokenInformation(IntPtr t, int c, IntPtr b, int n, out int r); [DllImport("advapi32")] static extern IntPtr GetSidSubAuthority(IntPtr s, int i); [DllImport("advapi32")] static extern IntPtr GetSidSubAuthorityCount(IntPtr s);
 [DllImport("user32")] static extern IntPtr GetKeyboardLayout(int t); [DllImport("user32")] static extern int GetWindowThreadProcessId(IntPtr h, out int p);
 public static string Layout(IntPtr h) { int p; return GetKeyboardLayout(GetWindowThreadProcessId(h, out p)).ToInt64().ToString("x8"); }
 public static string Get(int pid) { IntPtr h = OpenProcess(0x1000, false, pid), t; if (!OpenProcessToken(h, 8, out t)) return "?"; IntPtr b = Marshal.AllocHGlobal(200); int r; if (!GetTokenInformation(t, 25, b, 200, out r)) return "?"; IntPtr s = Marshal.ReadIntPtr(b); int n = Marshal.ReadByte(GetSidSubAuthorityCount(s)); return Marshal.ReadInt32(GetSidSubAuthority(s, n - 1)).ToString("x"); } }
'@
# The bopomofo input method of Traditional Chinese Windows
if ($scenario -match "ime") {
	$j = Start-Job { Add-WindowsCapability -Online -Name "Language.Basic~~~zh-TW~0.0.1.0" | Out-String }; Wait-Job $j -Timeout 240 | Out-Null; Say "capability: $($j.State) $((Receive-Job $j) -replace '\s+', ' ')"
	Set-WinUserLanguageList zh-TW -Force; Set-WinDefaultInputMethodOverride -InputTip "0404:{B115690A-EA02-48D5-A231-E3578D2FDF80}{B2F9C502-1742-11D4-9790-0080C882687E}"
	Say "languages: $((Get-WinUserLanguageList | ForEach-Object { "$($_.LanguageTag) $($_.InputMethodTips)" }) -join ', ')"
}
for ($i = 0; $i -lt 12; $i++) {
	$f = Title ([Win.U]::GetForegroundWindow()); Say "foreground before: $f"
	if ($f -notmatch "Microsoft account|Search|Start|CoreWindow|Shell_Experience") { break }
	Get-Process WWAHost, CloudExperienceHost*, WebExperienceHost*, UserOOBEBroker -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
	Start-Sleep 1; Press @(27); (New-Object -ComObject Shell.Application).MinimizeAll(); Start-Sleep 1 }
$launcher = (Get-ChildItem "output\nvda*.exe")[0].FullName; Say $launcher
$cfg = "$env:PUBLIC\cfg"; New-Item -ItemType Directory -Force "$cfg\globalPlugins" | Out-Null; Copy-Item ci\tmp\diag.py "$cfg\globalPlugins\diag.py"
"schemaVersion = 2`r`n[general]`r`n`tlanguage = zh_TW`r`n[update]`r`n`tautoCheck = False`r`n" | Out-File -Encoding ascii "$cfg\nvda.ini"
Start-Process $launcher -ArgumentList "--install-silent" -Wait; $exe = (Get-ChildItem "${env:ProgramFiles(x86)}\NVDA\nvda.exe").FullName
$log = "$cfg\test.log"; $a = "--debug-logging --log-file $log --config-path $cfg"; icacls $cfg /grant "Everyone:(OI)(CI)F" /T | Out-Null
$shellIL = [IL]::Get((Get-Process explorer)[0].Id); Say "integrity of explorer: $shellIL"
# A standard user, without administrator rights
Copy-Item $launcher "$env:PUBLIC\esr.exe"; $pw = "Aa1!" + [guid]::NewGuid().ToString("N"); $sec = ConvertTo-SecureString $pw -AsPlainText -Force
New-LocalUser -Name esruser -Password $sec | Out-Null; Add-LocalGroupMember -SID S-1-5-32-545 -Member esruser -ErrorAction SilentlyContinue
$cred = New-Object Management.Automation.PSCredential "$env:COMPUTERNAME\esruser", $sec
# The new process inherits these variables, so they must not name the folders of the administrator
$own = "$env:PUBLIC\own"; New-Item -ItemType Directory -Force $own | Out-Null; icacls $own /grant "Everyone:(OI)(CI)F" /T | Out-Null
$vars = "TEMP", "TMP", "APPDATA", "LOCALAPPDATA", "USERPROFILE"; $saved = @{}; foreach ($v in $vars) { $saved[$v] = (Get-Item "env:$v").Value }
$isLauncher = $scenario -match "launcher"; $start = if ($isLauncher) { "$env:PUBLIC\esr.exe" } else { $exe }; $next = if ($isLauncher) { "'NVDA' \[" } else { "Welcome|歡迎" }; $most = if ($isLauncher) { 10 } else { 30 }
$cores = [Environment]::ProcessorCount; $bad = 0; $nested = 0; $n = 0; $env0 = 0; $begin = Get-Date
while (((Get-Date) - $begin).TotalSeconds -lt 300 -and $n -lt $most) {
	Get-Process WindowsTerminal, wsl, WWAHost -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -match "wsl" -or $_.Name -ne "WindowsTerminal" } | Stop-Process -Force -ErrorAction SilentlyContinue
	$n++; Remove-Item $log -ErrorAction SilentlyContinue
	$load = @(); if ($n % 2 -eq 0) { $load = 1..$cores | ForEach-Object { Start-Process pwsh -ArgumentList "-NoProfile", "-Command", "`$e=(Get-Date).AddSeconds(40); while ((Get-Date) -lt `$e) {}" -PassThru -WindowStyle Hidden } }
	foreach ($v in $vars) { Set-Item "env:$v" $own }
	Start-Process $start -ArgumentList $a -Credential $cred -LoadUserProfile -WorkingDirectory $env:PUBLIC
	foreach ($v in $vars) { Set-Item "env:$v" $saved[$v] }
	$seen = WaitTitle "NVDA ESR" 40; Start-Sleep -Milliseconds 900; $h = [Win.U]::GetForegroundWindow(); $fg = (Title $h) -match "NVDA ESR"
	$p = Get-Process nvda, nvda_noUIAccess -ErrorAction SilentlyContinue | Select-Object -First 1; $il = if ($p) { [IL]::Get($p.Id) }; $kl = [IL]::Layout($h)
	Press @($CTRL); Press @($TAB); Press @(0x10, $TAB); $fg2 = (Title ([Win.U]::GetForegroundWindow())) -match "NVDA ESR"; Press @($ENTER); $ok = WaitTitle $next 12
	$l = @(if (Test-Path $log) { Get-Content -Encoding UTF8 $log }); $st = "$($l -match 'DIAG dialog requested')" -replace ".*stack: ", ""
	$isNested = $st -ne "<module> > main > MainLoop > MainLoop > <lambda> > ask > stackNames"; if ($isNested) { $nested++ }
	$tabs = @($l -match "^Speaking.*Alt\+[cd]").Count
	if (!$ok) { if ($fg -and $fg2) { $bad++ } else { $env0++ } }
	Say "START $n load=$($load.Count) il=$il layout=$kl dialog=$seen foreground=$fg/$fg2 spoken=$tabs next=$ok ducking=$(@($l -match 'DIAG _setDuckingState end').Count)/$(@($l -match 'DIAG _setDuckingState.False').Count) nested=$isNested $(if ($isNested) { $st })"
	if (!$ok) { State "failure"; $l | Select-Object -Last 25 | ForEach-Object { Write-Host "  | $($_.Substring(0, [Math]::Min(200, $_.Length)))" }; if ($bad + $env0 -le 3) { Shot "fail$n" } }
	if ($n -eq 1) { $l -match "^Speaking|^(ERROR|WARNING|CRITICAL)|Error|DIAG" | Select-Object -First 45 | ForEach-Object { Write-Host "  1| $($_.Substring(0, [Math]::Min(200, $_.Length)))" } }
	$load | Stop-Process -Force -ErrorAction SilentlyContinue
	Start-Process $exe -ArgumentList "--quit" -Wait; Start-Sleep -Milliseconds 500; $left = @(Get-Process nvda, nvda_noUIAccess -ErrorAction SilentlyContinue); if ($left) { Say "still running after --quit"; $left | Stop-Process -Force -ErrorAction SilentlyContinue }
}
Say "TOTAL $scenario $variant starts=$n failed=$bad lostForeground=$env0 nested=$nested"
exit 0
