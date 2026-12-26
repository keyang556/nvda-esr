# A part of NonVisual Desktop Access (NVDA)
# Copyright (C) 2026 NVDA ESR contributors
# This file may be used under the terms of the GNU General Public License, version 2 or later.
# For more details see: https://www.gnu.org/licenses/gpl-2.0.html

"""Check that the binaries in a directory can be loaded on Windows 7.

This reports:
* binaries which require a newer version of Windows according to their header;
* binaries which statically import a DLL that is neither part of Windows 7 nor in the directory;
* binaries which statically import a well known function that was introduced after Windows 7.

Usage: checkWin7Compat.py <directory>
"""

import os
import sys

import pefile

#: Functions which were introduced after Windows 7 and which are commonly used by modern compilers and libraries.
NEW_FUNCTIONS = frozenset("""
	AddClipboardFormatListenerEx AdjustWindowRectExForDpi AreDpiAwarenessContextsEqual CopyFile2 CreateFile2
	CreateFileMappingFromApp CreateWindowInBand DiscardVirtualMemory EnableNonClientDpiScaling GetAddrInfoExCancel
	GetCurrentPackageFullName GetCurrentPackageId GetCurrentThreadStackLimits GetDpiForMonitor GetDpiForSystem
	GetDpiForWindow GetHostNameW GetOverlappedResultEx GetPackageFamilyName GetPointerInfo
	GetPointerTouchInfo GetPointerType GetProcessMitigationPolicy GetSystemMetricsForDpi GetSystemTimePreciseAsFileTime
	GetTempPath2W GetThreadDescription GetWindowDpiAwarenessContext InitializeSynchronizationBarrier IsImmersiveProcess
	IsWow64Process2 LoadPackagedLibrary MapViewOfFile3 PathCchCombineEx PrefetchVirtualMemory
	ProcessPrng QueryUnbiasedInterruptTimePrecise RegisterTouchHitTestingWindow SetProcessDpiAwareness SetProcessDpiAwarenessContext
	SetProcessInformation SetProcessMitigationPolicy SetThreadDescription SetThreadDpiAwarenessContext SystemParametersInfoForDpi
	VirtualAlloc2 WaitOnAddress WakeByAddressAll WakeByAddressSingle
""".split())

#: DLLs which are part of Windows 7.
SYSTEM_DLLS = frozenset("""
	advapi32.dll avrt.dll bcrypt.dll cabinet.dll comctl32.dll
	comdlg32.dll crypt32.dll dbghelp.dll dwmapi.dll gdi32.dll
	gdiplus.dll glu32.dll hid.dll imm32.dll iphlpapi.dll
	kernel32.dll mmdevapi.dll msi.dll msimg32.dll msvcrt.dll
	mswsock.dll netapi32.dll ntdll.dll ole32.dll oleacc.dll
	oleaut32.dll opengl32.dll propsys.dll psapi.dll rpcrt4.dll
	secur32.dll setupapi.dll shell32.dll shlwapi.dll tdh.dll
	uiautomationcore.dll urlmon.dll user32.dll userenv.dll usp10.dll
	uxtheme.dll version.dll wevtapi.dll winhttp.dll wininet.dll
	winmm.dll winspool.drv ws2_32.dll wsock32.dll wtsapi32.dll
""".split())

#: Binaries which are only loaded on newer versions of Windows.
IGNORED_FILES = frozenset((
	# UWP OCR and OneCore speech
	"nvdahelperlocalwin10.dll",
	"vccorlib140.dll",
	# UI Automation remote operations
	"microsoft.ui.uiautomation.dll",
	"uiaremote.dll",
))

WINDOWS_7 = (6, 1)
MACHINE_X86 = 0x14C
MACHINE_X64 = 0x8664


def checkFile(path: str, localDlls: set) -> list:
	"""Return a list of the reasons why the given binary can't be loaded on Windows 7."""
	problems = []
	with pefile.PE(path, fast_load=True) as pe:
		if pe.FILE_HEADER.Machine not in (MACHINE_X86, MACHINE_X64):
			return problems
		header = pe.OPTIONAL_HEADER
		subsystem = (header.MajorSubsystemVersion, header.MinorSubsystemVersion)
		# The API set forwarders of the Universal C Runtime redistributable are stamped with Windows 10,
		# but they are meant to be deployed on older versions of Windows and only forward to ucrtbase or kernel32.
		isApiSet = os.path.basename(path).lower().startswith("api-ms-win-")
		if subsystem > WINDOWS_7 and not isApiSet:
			problems.append("requires Windows {}.{}".format(*subsystem))
		pe.parse_data_directories([pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]])
		for entry in getattr(pe, "DIRECTORY_ENTRY_IMPORT", ()):
			dll = entry.dll.decode().lower()
			if dll not in SYSTEM_DLLS and dll not in localDlls:
				problems.append(f"imports {dll}")
			for function in entry.imports:
				if function.name and function.name.decode() in NEW_FUNCTIONS:
					problems.append(f"imports {function.name.decode()} from {dll}")
	return problems


def main(directory: str) -> int:
	files = [
		os.path.join(root, name)
		for root, _dirs, names in os.walk(directory)
		for name in names
		if name.lower().endswith((".dll", ".exe", ".pyd"))
	]
	if not files:
		print(f"No binaries found in {directory}")
		return 1
	localDlls = {os.path.basename(path).lower() for path in files}
	failed = False
	for path in files:
		if os.path.basename(path).lower() in IGNORED_FILES:
			continue
		for problem in checkFile(path, localDlls):
			failed = True
			print(f"{os.path.relpath(path, directory)}: {problem}")
	print(f"Checked {len(files)} binaries")
	return int(failed)


if __name__ == "__main__":
	sys.exit(main(sys.argv[1]))
