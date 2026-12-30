$ErrorActionPreference = "Stop";

if ($env:GITHUB_REF_TYPE -eq "tag" -and $env:GITHUB_REF_NAME.StartsWith("release-")) {
	# Strip "release-" prefix.
	$version = $env:GITHUB_REF_NAME.Substring(8)
	$release = 1
	if ($env:GITHUB_REF_NAME.Contains("rc") -or $env:GITHUB_REF_NAME.Contains("beta")) {
		$versionType = "beta"
	} else {
		$versionType = "stable"
	}
} else {
	$commitVersion = $env:GITHUB_SHA.Substring(0, 8)
	$BUILD_NUMBER = [int]$env:GITHUB_RUN_NUMBER + [int]$env:START_BUILD_NUMBER
	if ([int]$env:pullRequestNumber) {
		$version = "pr$env:pullRequestNumber-$BUILD_NUMBER,$commitVersion"
	} else {
		$version = "$env:GITHUB_REF_NAME-$BUILD_NUMBER,$commitVersion"
	}
}
$sconsArgs = "version=$version"
if ($release) {
	$sconsArgs += " release=1"
}
# There is no update channel for snapshots of NVDA ESR, so updateVersionType is only set for releases.
if ($versionType) {
	$sconsArgs += " updateVersionType=$versionType"
}
$sconsArgs += " publisher=`"$env:scons_publisher`""
$sconsArgs += " version_build=$([int]$env:GITHUB_RUN_NUMBER + [int]$env:START_BUILD_NUMBER)"
Write-Output "sconsArgs=$sconsArgs" | Out-File -FilePath $env:GITHUB_ENV -Encoding utf8 -Append
Write-Host "scons args: $sconsArgs"
