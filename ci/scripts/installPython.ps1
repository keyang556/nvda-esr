$ErrorActionPreference = "Stop";

# Python 2.7.18 is the last version of Python 2, and also the last version of Python which supports Windows XP.
# NVDA requires the 32 bit version.
$version = "2.7.18"
$msi = "$env:RUNNER_TEMP\python-$version.msi"
Invoke-WebRequest "https://www.python.org/ftp/python/$version/python-$version.msi" -OutFile $msi
Get-FileHash $msi -Algorithm MD5
Get-FileHash $msi -Algorithm SHA256
Get-AuthenticodeSignature $msi | Format-List Status, SignerCertificate
$process = Start-Process msiexec.exe -ArgumentList "/i", "`"$msi`"", "/qn", "/norestart", "ALLUSERS=1", "TARGETDIR=C:\Python27-32" -Wait -PassThru
if ($process.ExitCode -notin 0, 3010) {
	throw "Installing Python failed with exit code $($process.ExitCode)"
}
C:\Python27-32\python.exe --version
