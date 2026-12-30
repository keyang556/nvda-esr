#winAPI/sessionTracking.py
#A part of NonVisual Desktop Access (NVDA)
#Copyright (C) 2022-2023 NV Access Limited
#This file is covered by the GNU General Public License.
#See the file COPYING for more details.

"""
Session tracking was introduced so that NVDA has a mechanism to track activation of the Windows lock screen.
This is required to support the privacy and data integrity of the logged in user.
NVDA prevents navigating beyond apps open on the lock screen (LockScreen.exe, Magnifier, some notifications).

Used to:
- only allow a whitelist of safe scripts to run
- ensure object navigation cannot occur outside of the lockscreen

This only applies to Windows 10 and later.
On earlier versions of Windows, the lock screen runs on the secure desktop.
"""

import ctypes
from ctypes.wintypes import DWORD, LPWSTR
from baseObject import AutoPropertyObject
from logHandler import log

#: Caches the Windows lock state as an auto property object.
#: C{None} until NVDA is initialized.
_lockStateTracker = None
#: Each core pump cycle, the Windows lock state is updated.
#: The previous value is tracked, so that changes to the lock state can be detected.
_wasLockedPreviousPumpAll = False
#: Whether a failure to determine the lock state was logged already.
#: The lock state is queried every core cycle, so only log this once.
_hasLoggedFailure = False

class _WindowsLockedState(AutoPropertyObject):
	"""Class to encapsulate caching the Windows lock state.
	"""
	# Refer to AutoPropertyObject for notes on caching
	_cache_isWindowsLocked = True

	def _get_isWindowsLocked(self):
		return _isWindowsLocked_checkViaSessionQuery()

def initialize():
	"""Start tracking the lock state.
	This must be called at the end of the initialization of NVDA.
	"""
	global _lockStateTracker
	_lockStateTracker = _WindowsLockedState()

def pumpAll():
	"""Used to track the session lock state every core cycle, and detect changes."""
	global _wasLockedPreviousPumpAll
	windowsIsNowLocked = isLockScreenModeActive()
	if windowsIsNowLocked != _wasLockedPreviousPumpAll:
		_wasLockedPreviousPumpAll = windowsIsNowLocked
		_notifyLockStateChanged(windowsIsNowLocked)

def _notifyLockStateChanged(isNowLocked):
	"""Notify the parts of NVDA which display information of the user that the session was locked or unlocked.
	@param isNowLocked: C{True} if the session is now locked, C{False} if it is now unlocked.
	@type isNowLocked: bool
	"""
	log.debug("Windows is now %s" % ("locked" if isNowLocked else "unlocked"))
	# Import late to avoid circular imports.
	import braille
	import speechViewer
	for func in (braille.handleSessionLockStateChanged, speechViewer.handleSessionLockStateChanged):
		try:
			func(isNowLocked)
		except:
			log.exception("Error handling change of the session lock state")

def isLockScreenModeActive():
	"""Checks if the Window lock screen is active.
	Not to be confused with the Windows sign-in screen, a secure screen.
	Includes temporary locked desktops,
	such as the PIN workflow reset and the Out Of Box Experience.
	@rtype: bool
	"""
	if _lockStateTracker is None:
		# Wait until initialization is complete.
		return False
	import winVersion
	if winVersion.winVersion.major < 10:
		# On Windows 8 and Earlier, the lock screen runs on
		# the secure desktop.
		# Lock screen mode is not supported on these Windows versions.
		return False
	from utils.security import isRunningOnSecureDesktop
	if isRunningOnSecureDesktop():
		# Use secure mode instead if on the secure desktop
		return False
	return _lockStateTracker.isWindowsLocked

def _isWindowsLocked_checkViaSessionQuery():
	"""Use a session query to check if the session is locked
	@returns: C{True} is the session is locked.
		Also returns C{False} if the lock state can not be determined via a Session Query.
	@rtype: bool
	"""
	global _hasLoggedFailure
	from . import _wtsApi32
	try:
		sessionFlags = _getSessionFlags()
		if sessionFlags not in (_wtsApi32.WTS_SESSIONSTATE_LOCK, _wtsApi32.WTS_SESSIONSTATE_UNLOCK):
			# In some cases sessionFlags = -0x1 is returned (#14379).
			raise RuntimeError("Unable to determine lock state via Session Query. Lock state value: %r" % sessionFlags)
	except RuntimeError:
		if not _hasLoggedFailure:
			_hasLoggedFailure = True
			log.exception("Failure querying session locked state")
		return False
	return sessionFlags == _wtsApi32.WTS_SESSIONSTATE_LOCK

def _getSessionFlags():
	"""Get the session flags, i.e. the lock state, for the current server/session.
	@rtype: int
	@raises RuntimeError: if fetching the session info fails.
	"""
	from . import _wtsApi32
	buf = LPWSTR()
	bytesReturned = DWORD()
	if not _wtsApi32.WTSQuerySessionInformation(
		_wtsApi32.WTS_CURRENT_SERVER_HANDLE,
		_wtsApi32.WTS_CURRENT_SESSION,
		_wtsApi32.WTSSessionInfoEx,
		ctypes.byref(buf),
		ctypes.byref(bytesReturned)
	):
		raise RuntimeError("Failure calling WTSQuerySessionInformationW")
	try:
		if bytesReturned.value != ctypes.sizeof(_wtsApi32.WTSINFOEXW):
			raise RuntimeError("Returned data size failure, got %d, expected %d"
				% (bytesReturned.value, ctypes.sizeof(_wtsApi32.WTSINFOEXW)))
		info = ctypes.cast(buf, ctypes.POINTER(_wtsApi32.WTSINFOEXW)).contents
		# Level value must be 1, see:
		# https://learn.microsoft.com/en-us/windows/win32/api/wtsapi32/ns-wtsapi32-wtsinfoexa
		if info.Level != 1:
			raise RuntimeError("Unexpected Level data, got %d" % info.Level)
		return info.Data.WTSInfoExLevel1.SessionFlags
	finally:
		_wtsApi32.WTSFreeMemory(ctypes.cast(buf, ctypes.c_void_p))
