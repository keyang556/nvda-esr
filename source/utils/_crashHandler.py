# A part of NonVisual Desktop Access (NVDA)
# Copyright (C) 2025 NV Access Limited, Derek Riemer, Cyrille Bougot
# This file is covered by the GNU General Public License.
# See the file COPYING for more details.

"""Crash handling helpers shared by watchdog and the rest of NVDA."""

import ctypes
import ctypes.wintypes
import json
import msvcrt
import os
import time
from dataclasses import asdict, dataclass

import NVDAState
from logHandler import log, getFormattedStacksForAllThreads
import core
import globalVars
import winKernel
from winBindings.kernel32 import GetCurrentThreadId


class MINIDUMP_EXCEPTION_INFORMATION(ctypes.Structure):
	_fields_ = (
		("ThreadId", ctypes.wintypes.DWORD),
		("ExceptionPointers", ctypes.c_void_p),
		("ClientPointers", ctypes.wintypes.BOOL),
	)


@dataclass(frozen=True)
class CrashStats:
	fileName: str = "nvda_crash_stats.txt"
	timeout: int = 120
	maxCount: int = 3

	@property
	def crashStatsPath(self) -> str | None:
		if globalVars.appArgs.logFileName is None:
			return None
		return os.path.join(os.path.dirname(globalVars.appArgs.logFileName), self.fileName)


CRASH_STATS = CrashStats()


@dataclass
class CrashEvent:
	timestamp: float
	version: str
	installType: str

	def json(self) -> str:
		return json.dumps(asdict(self), separators=(",", ":"))

	@staticmethod
	def from_line(line: str) -> "CrashEvent | None":
		if not line:
			return None
		try:
			data = json.loads(line)
		except json.JSONDecodeError:
			return None
		if not isinstance(data, dict):
			return None
		try:
			timestamp = float(data["timestamp"])
			version = data["version"]
			installType = data["installType"]
		except (KeyError, TypeError, ValueError):
			return None
		if not isinstance(version, str) or not version:
			return None
		if not isinstance(installType, str) or not installType:
			return None
		return CrashEvent(timestamp=timestamp, version=version, installType=installType)


def _getCurrentCrashFingerprint() -> tuple[str, str]:
	try:
		import buildVersion

		version = buildVersion.version
	except Exception:
		log.debugWarning("Failed to determine NVDA version for crash stats", exc_info=True)
		version = "unknown"

	installType = "unknown"
	try:
		import config
	except Exception:
		log.debugWarning("Failed to import config for crash stats", exc_info=True)
	else:
		try:
			if config.isInstalledCopy():
				installType = "installed"
			else:
				installType = "portable"
		except Exception:
			log.debugWarning("Failed to determine install type for crash stats", exc_info=True)

	return version, installType


def _buildCrashEvent(timestamp: float, version: str, installType: str) -> CrashEvent:
	return CrashEvent(timestamp=float(timestamp), version=version, installType=installType)


def _writeCrashStats(path: str, events: list[CrashEvent]) -> None:
	if not NVDAState.shouldWriteToDisk():
		log.debugWarning("Not writing crash stats, as shouldWriteToDisk returned False.")
		return
	try:
		with open(path, "w", encoding="utf-8") as f:
			for event in events:
				f.write(f"{event.json()}\n")
	except OSError:
		log.debugWarning("Failed to update crash stats file", exc_info=True)


def loadRecentCrashTimestamps(now: float) -> list[float]:
	path = CRASH_STATS.crashStatsPath
	# Check existence explicitly rather than catching exceptions, as this check is far faster than catching an expected exception.
	if path is None or not os.path.exists(path):
		return []
	try:
		with open(path, "r", encoding="utf-8") as f:
			lines = f.readlines()
	except FileNotFoundError:
		return []
	except OSError:
		log.debugWarning("Failed to read crash stats file", exc_info=True)
		return []

	recentCrashes: list[float] = []
	eventsToRetain: list[CrashEvent] = []
	needsRewrite = False
	currentVersion, currentInstallType = _getCurrentCrashFingerprint()
	for line in lines:
		event = CrashEvent.from_line(line.strip())
		if event is None:
			needsRewrite = True
			continue
		timestamp = event.timestamp
		if now - timestamp <= CRASH_STATS.timeout:
			eventsToRetain.append(event)
			if event.version == currentVersion and event.installType == currentInstallType:
				recentCrashes.append(timestamp)
		else:
			# Older entries fall outside of the tracking window.
			needsRewrite = True

	if needsRewrite:
		_writeCrashStats(path, eventsToRetain)

	return recentCrashes


def _recordCrashTimestamp() -> None:
	if not NVDAState.shouldWriteToDisk():
		log.debugWarning("Not recording crash timestamp, as shouldWriteToDisk returned False.")
		return
	path = CRASH_STATS.crashStatsPath
	if path is None:
		log.debugWarning(
			"Not recording crash timestamp, as crashStatsPath is None (logFileName is probably None).",
		)
		return
	version, installType = _getCurrentCrashFingerprint()
	try:
		with open(path, "a", encoding="utf-8") as f:
			event = _buildCrashEvent(time.time(), version, installType)
			# Append JSON lines instead of writing a list; NVDA is crashing, keep work minimal
			f.write(f"{event.json()}\n")
	except OSError:
		log.debugWarning("Failed to append crash stats", exc_info=True)


def _writeCrashDump(dumpPath: str, threadId: int, exceptionInfo: int) -> None:
	"""Write a minidump of this process.

	:param dumpPath: The path of the dump file to write.
	:param threadId: The ID of the thread that crashed.
	:param exceptionInfo: The address of the EXCEPTION_POINTERS structure describing the crash.
	:raises OSError: If the dump file can't be written.
	"""
	# Though we aren't using pythonic functions to write to the dump file,
	# open it in binary mode as opening it in text mode (the default) doesn't make sense.
	with open(dumpPath, "wb") as mdf:
		mdExc = MINIDUMP_EXCEPTION_INFORMATION(
			ThreadId=threadId,
			ExceptionPointers=exceptionInfo,
			ClientPointers=False,
		)
		if not ctypes.windll.DbgHelp.MiniDumpWriteDump(
			winKernel.kernel32.GetCurrentProcess(),
			globalVars.appPid,
			msvcrt.get_osfhandle(mdf.fileno()),
			0,  # MiniDumpNormal
			ctypes.byref(mdExc),
			None,
			None,
		):
			raise ctypes.WinError()


@ctypes.WINFUNCTYPE(ctypes.wintypes.LONG, ctypes.c_void_p)
def crashHandler(exceptionInfo):
	threadId = GetCurrentThreadId()
	# An exception might have been set for this thread.
	# Clear it so that it doesn't get raised in this function.
	ctypes.pythonapi.PyThreadState_SetAsyncExc(threadId, None)

	# Write a minidump.
	if not NVDAState.shouldWriteToDisk():
		log.critical("NVDA crashed! Not writing minidump, as shouldWriteToDisk returned False.")
	elif (logFileName := globalVars.appArgs.logFileName) is not None:
		dumpPath = os.path.join(os.path.dirname(logFileName), "nvda_crash.dmp")
		try:
			_writeCrashDump(dumpPath, threadId, exceptionInfo)
		except:  # noqa: E722
			log.critical("NVDA crashed! Error writing minidump", exc_info=True)
		else:
			log.critical(f"NVDA crashed! Minidump written to {dumpPath}")
	else:
		log.critical("NVDA crashed! Not writing minidump as logFileName is None")

	# Log Python stacks for every thread.
	stacks = getFormattedStacksForAllThreads()
	log.info(f"Listing stacks for Python threads:\n{stacks}")

	_recordCrashTimestamp()
	if globalVars.appArgs.secure:
		# We cannot prevent crash loops in secure mode,
		# so we should not automatically restart
		log.info("Not restarting due to running in secure mode.")
	else:
		log.info("Restarting due to crash")
		# if NVDA has crashed we cannot rely on the queue handler to start the new NVDA instance
		core.restartUnsafely()
	return 1  # EXCEPTION_EXECUTE_HANDLER
