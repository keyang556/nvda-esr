# A part of NonVisual Desktop Access (NVDA)
# Copyright (C) 2026 NVDA ESR contributors
# This file is covered by the GNU General Public License.
# See the file COPYING for more details.

"""Check that the binaries in a directory can be loaded on Windows XP.

This reports:
* binaries which require a newer version of Windows according to their header;
* binaries which statically import a DLL that is neither part of Windows XP nor in the directory;
* binaries which statically import a well known function that was introduced after Windows XP.

This needs Python 3 and pefile.
Usage: checkXPCompat.py <directory>
"""

import os
import sys

import pefile

#: Functions which were introduced after Windows XP and which are commonly used by newer compilers and libraries.
NEW_FUNCTIONS = frozenset("""
	AcquireSRWLockExclusive AcquireSRWLockShared AddClipboardFormatListener AddDllDirectory CancelIoEx
	CancelSynchronousIo ChangeWindowMessageFilter ChangeWindowMessageFilterEx CloseThreadpool CloseThreadpoolTimer
	CloseThreadpoolWait CloseThreadpoolWork CloseTouchInputHandle CompareStringEx CompareStringOrdinal CreateEventExA
	CreateEventExW CreateFile2 CreateMutexExA CreateMutexExW CreateSemaphoreExA CreateSemaphoreExW
	CreateSymbolicLinkA CreateSymbolicLinkW CreateThreadpool CreateThreadpoolTimer CreateThreadpoolWait
	CreateThreadpoolWork CreateWaitableTimerExW DeleteProcThreadAttributeList EnumSystemLocalesEx FlsAlloc FlsFree
	FlsGetValue FlsSetValue FlushProcessWriteBuffers FreeLibraryWhenCallbackReturns GetAddrInfoExW
	GetCurrentPackageId GetCurrentProcessorNumber GetDateFormatEx GetFileInformationByHandleEx
	GetFinalPathNameByHandleA GetFinalPathNameByHandleW GetLocaleInfoEx GetLogicalProcessorInformationEx
	GetNamedPipeClientProcessId GetNumberFormatEx GetProductInfo GetSystemDefaultLocaleName
	GetSystemTimePreciseAsFileTime GetThreadPreferredUILanguages GetTickCount64 GetTimeFormatEx GetTouchInputInfo
	GetUserDefaultLocaleName GetUserPreferredUILanguages GetVersionExEx InetNtopW InetPtonW InitOnceBeginInitialize
	InitOnceComplete InitOnceExecuteOnce InitializeConditionVariable InitializeCriticalSectionEx
	InitializeProcThreadAttributeList InitializeSRWLock IsValidLocaleName LCIDToLocaleName LCMapStringEx
	LocaleNameToLCID QueryFullProcessImageNameA QueryFullProcessImageNameW RegDeleteKeyExA RegDeleteKeyExW
	RegDeleteTreeA RegDeleteTreeW RegGetValueA RegGetValueW RegLoadMUIStringW RegisterPowerSettingNotification
	RegisterTouchWindow ReleaseSRWLockExclusive ReleaseSRWLockShared RemoveClipboardFormatListener
	SHCreateItemFromParsingName SHGetKnownFolderPath SetDefaultDllDirectories SetFileInformationByHandle
	SetProcessDPIAware SetThreadpoolTimer SetThreadpoolWait ShutdownBlockReasonCreate SleepConditionVariableCS
	SleepConditionVariableSRW SubmitThreadpoolWork TryAcquireSRWLockExclusive TryAcquireSRWLockShared
	TrySubmitThreadpoolCallback UpdateProcThreadAttribute WSAPoll WaitForThreadpoolTimerCallbacks
	WaitForThreadpoolWorkCallbacks WaitOnAddress WakeAllConditionVariable WakeByAddressAll WakeByAddressSingle
	WakeConditionVariable if_indextoname if_nametoindex inet_ntop inet_pton
""".split())

#: DLLs which are part of Windows XP.
SYSTEM_DLLS = frozenset("""
	activeds.dll advapi32.dll cabinet.dll comctl32.dll comdlg32.dll crypt32.dll dbghelp.dll gdi32.dll
	gdiplus.dll glu32.dll hid.dll imagehlp.dll imm32.dll iphlpapi.dll kernel32.dll loadperf.dll mpr.dll
	msacm32.dll msi.dll msimg32.dll msvcrt.dll mswsock.dll netapi32.dll ntdll.dll odbc32.dll odbccp32.dll
	ole32.dll oleacc.dll oleaut32.dll oledlg.dll opengl32.dll pdh.dll powrprof.dll psapi.dll rasapi32.dll
	rpcrt4.dll secur32.dll setupapi.dll shell32.dll shfolder.dll shlwapi.dll urlmon.dll user32.dll userenv.dll
	usp10.dll uxtheme.dll version.dll winhttp.dll wininet.dll winmm.dll winspool.drv ws2_32.dll wsock32.dll
	wtsapi32.dll
""".split())

#: Binaries which are only loaded on newer versions of Windows.
IGNORED_FILES = frozenset((
	# Windows 10 OCR and OneCore speech
	"nvdahelperlocalwin10.dll",
	"vccorlib140.dll",
))

MACHINE_X86 = 0x14C
MACHINE_X64 = 0x8664
#: The version of Windows XP for each architecture.
WINDOWS_XP = {MACHINE_X86: (5, 1), MACHINE_X64: (5, 2)}


def checkFile(path: str, localDlls: set) -> list:
	"""Return a list of the reasons why the given binary can't be loaded on Windows XP."""
	problems = []
	with pefile.PE(path, fast_load=True) as pe:
		if pe.FILE_HEADER.Machine not in WINDOWS_XP:
			return problems
		header = pe.OPTIONAL_HEADER
		subsystem = (header.MajorSubsystemVersion, header.MinorSubsystemVersion)
		if subsystem > WINDOWS_XP[pe.FILE_HEADER.Machine]:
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
