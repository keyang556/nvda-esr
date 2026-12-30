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
