$ErrorActionPreference = "Stop";

# Newer versions of Visual C++ can't build for Windows XP, so NVDA 2017.3 needs:
# * Visual C++ 2015 (v140), which is what the official NVDA 2017.3 was built with.
# * The Windows SDK 7.1A, which is part of the support for Windows XP.
$components = "Microsoft.VisualStudio.Component.VC.140", "Microsoft.VisualStudio.Component.WinXP"

$installerDir = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer"
$installPath = & "$installerDir\vswhere.exe" -latest -products * -property installationPath
$arguments = @("modify", "--installPath", "`"$installPath`"", "--quiet", "--norestart", "--nocache")
foreach ($component in $components) {
	$arguments += "--add", $component
}
$process = Start-Process -FilePath "$installerDir\setup.exe" -ArgumentList $arguments -Wait -PassThru -NoNewWindow
# 3010 means that a reboot is required.
if ($process.ExitCode -notin 0, 3010) {
	throw "The Visual Studio installer failed with exit code $($process.ExitCode)"
}
foreach ($path in
	"${env:ProgramFiles(x86)}\Microsoft Visual Studio 14.0\VC\vcvarsall.bat",
	"${env:ProgramFiles(x86)}\Microsoft SDKs\Windows\v7.1A\Include\windows.h"
) {
	if (!(Test-Path $path)) {
		throw "$path was not installed"
	}
}

# NVDA 2017.3 looks for these files where the Windows 10 tools of Visual Studio 2015 put them.
$kitsDir = "${env:ProgramFiles(x86)}\Windows Kits\10"
$sdkVersion = "10.0.17763.0"
$vcDir = "${env:ProgramFiles(x86)}\Microsoft Visual Studio 14.0\VC"
$platformWinmd = "$vcDir", "$installPath\VC\Tools\MSVC" | ForEach-Object {
	Get-ChildItem -Path $_ -Recurse -Filter "platform.winmd" -ErrorAction SilentlyContinue
}
$platformWinmd | ForEach-Object { Write-Output $_.FullName }
New-Item -ItemType Directory -Force -Path "$vcDir\vcpackages" | Out-Null
Copy-Item -Path $platformWinmd[0].FullName -Destination "$vcDir\vcpackages"
Copy-Item -Path "$kitsDir\UnionMetadata\$sdkVersion\Windows.winmd" -Destination "$kitsDir\UnionMetadata"

# Visual C++ 2015 uses the newest Windows 10 SDK which it can find, but it can only cope with the older ones.
foreach ($dir in "Include", "Lib") {
	Get-ChildItem -Path "$kitsDir\$dir" -Directory | Where-Object {
		$_.Name -match "^10\.0\.\d+\.0$" -and [version]$_.Name -gt [version]$sdkVersion
	} | Rename-Item -NewName { "unused-" + $_.Name }
}
