#utils/security.py
#A part of NonVisual Desktop Access (NVDA)
#Copyright (C) 2022-2023 NV Access Limited
#This file is covered by the GNU General Public License.
#See the file COPYING for more details.

"""Functions to protect the information of the user while Windows is locked or a secure screen is displayed.
"""

import ctypes
from ctypes.wintypes import DWORD
from logHandler import log
from winAPI.sessionTracking import isLockScreenModeActive
import winUser

def getSafeScripts():
	"""
	Returns scripts which are safe to use on the Windows lockscreen.
	Not to be confused with the Windows sign-in screen, a secure screen.
	@rtype: set
	"""
	# Import late to avoid circular import.
	# We need to import this here because this might be the first import of this module
	# and it might be needed by global maps.
	from globalCommands import commands
	return {
		# The focus object should not cache secure content
		# due to handling in `api.setFocusObject`.
		commands.script_reportCurrentFocus,

		# Reports the foreground window.
		# The foreground object should not cache secure content
		# due to handling in `api.setForegroundObject`.
		commands.script_title,

		# Reports system information that should be accessible from the lock screen.
		commands.script_dateTime,
		commands.script_say_battery_status,

		# Mouse navigation is required to ensure controls
		# on the lock screen are accessible.
		# Preventing mouse navigation outside the lock screen
		# is handled using `api.setMouseObject` and `api.setNavigatorObject`.
		commands.script_moveMouseToNavigatorObject,
		commands.script_moveNavigatorObjectToMouse,
		# Mouse click events are harmless.
		# Mouse clicks are already exposed by Windows, and these scripts emulate those mouse clicks,
		# rather than passing a click event to an NVDAObject / HWND.
		commands.script_leftMouseClick,
		commands.script_rightMouseClick,

		# Braille commands are safe, and required to interact
		# on the lock screen using braille.
		commands.script_braille_scrollBack,
		commands.script_braille_scrollForward,
		commands.script_braille_routeTo,
		commands.script_braille_previousLine,
		commands.script_braille_nextLine,

		# Object navigation is required to ensure controls
		# on the lock screen are accessible.
		# Preventing object navigation outside the lock screen
		# is handled in `api.setNavigatorObject` and by applying `LockScreenObject`.
		commands.script_navigatorObject_current,
		commands.script_navigatorObject_currentDimensions,
		commands.script_navigatorObject_toFocus,
		commands.script_navigatorObject_moveFocus,
		commands.script_navigatorObject_parent,
		commands.script_navigatorObject_next,
		commands.script_navigatorObject_previous,
		commands.script_navigatorObject_firstChild,
		commands.script_navigatorObject_nextInFlow,
		commands.script_navigatorObject_previousInFlow,

		# Moving the review cursor is required to ensure controls
		# on the lock screen are accessible.
		# Preventing review cursor navigation outside the lock screen
		# is handled in `api.setReviewPosition`.
		commands.script_review_activate,
		commands.script_review_top,
		commands.script_review_previousLine,
		commands.script_review_currentLine,
		commands.script_review_nextLine,
		commands.script_review_bottom,
		commands.script_review_previousWord,
		commands.script_review_currentWord,
		commands.script_review_nextWord,
		commands.script_review_startOfLine,
		commands.script_review_previousCharacter,
		commands.script_review_currentCharacter,
		commands.script_review_nextCharacter,
		commands.script_review_endOfLine,
		commands.script_review_sayAll,

		# Using the touch screen is required to ensure controls
		# on the lock screen are accessible.
		# Preventing touch navigation outside the lock screen
		# is handled in `screenExplorer.ScreenExplorer.moveTo`.
		commands.script_touch_changeMode, # cycles through available touch screen modes
		commands.script_touch_newExplore, # tap gesture, reports content under the finger
		commands.script_touch_explore, # hover gesture, reports content changes under the finger
		commands.script_touch_hoverUp, # hover up gesture, fixes a situation with touch typing
	}

def objectBelowLockScreenAndWindowsIsLocked(obj):
	"""
	While Windows is locked, the current user session is still running, and below the lock screen
	exists the current user's desktop.

	Windows 10 and 11 doesn't prevent object navigation below the lock screen.

	If an object is above the lock screen, it is accessible and visible to the user
	through the Windows UX while Windows is locked.
	An object below the lock screen should only be accessible when Windows is unlocked,
	as it may contain sensitive information.

	As such, NVDA must prevent accessing and reading objects below the lock screen when Windows is locked.

	Some callers pass a TreeInterceptor rather than an NVDAObject.
	As TreeInterceptors do not implement isBelowLockScreen, their root object is checked instead.

	@param obj: The object to check.
	@type obj: L{NVDAObjects.NVDAObject} or L{treeInterceptorHandler.TreeInterceptor}
	@return: C{True} if the Windows 10/11 lockscreen is active and obj is below the lock screen.
	@rtype: bool
	"""
	try:
		if not isLockScreenModeActive():
			return False
		import NVDAObjects
		if not isinstance(obj, NVDAObjects.NVDAObject):
			obj = getattr(obj, "rootNVDAObject", None)
			if obj is None:
				return False
		return obj.isBelowLockScreen
	except Exception:
		log.exception("Error determining whether an object is below the lock screen")
		return False

def _isObjectBelowLockScreen(obj):
	"""
	While Windows is locked, the current user session is still running, and below the lockscreen
	exists the current user's desktop.

	When Windows is locked, the foreground Window is usually LockApp,
	but other Windows can be focused (e.g. Windows Magnifier, reset PIN workflow).

	If an object is above the lockscreen, it is accessible and visible to the user
	through the Windows UX while Windows is locked.
	An object below the lockscreen should only be accessible when Windows is unlocked,
	as it may contain sensitive information.
	"""
	import config
	from IAccessibleHandler import SecureDesktopNVDAObject
	from NVDAObjects.IAccessible import TaskListIcon

	if not config.hasUiAccess():
		# If NVDA does not have UIAccess, it cannot read below the lock screen
		return False

	foregroundWindow = winUser.getForegroundWindow()
	foregroundProcessID = winUser.getWindowThreadProcessID(foregroundWindow)[0]

	if obj.processID == foregroundProcessID:
		return False

	if (
		# alt+tab task switcher item.
		# The task switcher window does not become the foreground process on the lock screen,
		# so we must whitelist it explicitly.
		isinstance(obj, TaskListIcon)
		# Secure Desktop Object.
		# Used to indicate to the user and to API consumers (including NVDA remote) via gainFocus,
		# that the user has switched to a secure desktop.
		or isinstance(obj, SecureDesktopNVDAObject)
	):
		return False

	from NVDAObjects.window import Window
	if not isinstance(obj, Window):
		# Must be a window instance to get the window handle, other NVDAObjects do not support this.
		log.debug("Cannot detect if object is below lock app, considering object as safe.")
		return False

	topLevelWindowHandle = winUser.getAncestor(obj.windowHandle, winUser.GA_ROOT)
	return _isObjectBelowLockScreenCheckZOrder(topLevelWindowHandle)

#: The class names of the windows of the lock screen.
#: This is a hack/risk, lock screen window class names may change in future.
#: Unfortunately the lockApp appModule is not detected on "forgot my PIN" workflow screen.
#: However, these lock screen windows are available.
_LOCK_SCREEN_WINDOW_CLASSES = {
	"LockScreenInputOcclusionFrame",
	"LockScreenControllerProxyWindow",
	"LockScreenBackstopFrame",
}

def _isObjectBelowLockScreenCheckZOrder(objWindowHandle):
	"""
	This is a risky hack.
	If the order is incorrectly detected,
	secure information may become accessible.

	If these functions fail, where possible,
	NVDA should make NVDA objects accessible.
	"""
	try:
		return _isWindowBelowWindowMatchesCond(
			objWindowHandle,
			lambda hwnd: winUser.getClassName(hwnd) in _LOCK_SCREEN_WINDOW_CLASSES
		)
	except _UnexpectedWindowCountError:
		log.debugWarning("Couldn't determine lock screen and NVDA object relative z-order", exc_info=True)
		return False

class _UnexpectedWindowCountError(Exception):
	"""
	Raised when a window which matches the expected condition
	is not found by _isWindowBelowWindowMatchesCond
	"""

def _isWindowBelowWindowMatchesCond(window, matchCond):
	"""
	This is a risky hack.
	The order may be incorrectly detected.

	@returns: C{True} if window is below a window that matches matchCond.
	If the first window is not found, but the second window is,
	it is assumed that the first window is above the second window.

	In the context of _isObjectBelowLockScreenCheckZOrder, NVDA starts at the lowest window,
	and searches up towards the closest/lowest lock screen window.
	If the lock screen window is found before the NVDAObject,
	then the NVDAObject is above the lock screen,
	or not present at all,
	and therefore the NVDAObject should be made accessible.
	This is because if the NVDAObject is not present, we want to make it accessible by default.
	If the lock screen window is not present at all, we also want to make the NVDAObject accessible,
	so the lock screen window must be comprehensively searched for.
	If the NVDAObject is found, and then a lock screen window,
	the object is not made accessible as it is below the lock screen.
	Edge cases and failures should be handled by making the object accessible.

	Refer to test_security for testing cases which demonstrate this behaviour.
	"""
	desktopWindow = winUser.getDesktopWindow()
	topLevelWindow = winUser.getTopWindow(desktopWindow)
	bottomWindow = winUser.getWindow(topLevelWindow, winUser.GW_HWNDLAST)
	currentWindow = bottomWindow
	currentIndex = 0 # 0 is the last/lowest window
	window1Indexes = []
	window2Index = None
	while currentWindow != winUser.GW_RESULT_NOT_FOUND:
		if currentWindow == window:
			window1Indexes.append(currentIndex)
		if matchCond(currentWindow):
			if not window1Indexes:
				return False
			window2Index = currentIndex
			break
		currentWindow = winUser.getWindow(currentWindow, winUser.GW_HWNDPREV)
		currentIndex += 1
	if len(window1Indexes) != 1 or window2Index is None:
		raise _UnexpectedWindowCountError(
			"Windows found\n"
			" - window 1 indexes: %r (expects len 1)\n"
			" - window 2 index: %r\n"
			% (window1Indexes, window2Index)
		)
	return window1Indexes[0] < window2Index

UOI_NAME = 2
def _getDesktopName():
	desktop = ctypes.windll.user32.GetThreadDesktop(ctypes.windll.kernel32.GetCurrentThreadId())
	name = ctypes.create_unicode_buffer(256)
	ctypes.windll.user32.GetUserObjectInformationW(desktop, UOI_NAME, ctypes.byref(name), ctypes.sizeof(name), None)
	return name.value

def isRunningOnSecureDesktop():
	"""
	When NVDA is running on a secure screen,
	it is running on the secure desktop.
	When the serviceDebug parameter is not set,
	NVDA should run in secure mode when on the secure desktop.
	globalVars.appArgs.secure being set to True means NVDA is running in secure mode.
	@rtype: bool
	"""
	return _getDesktopName() == "Winlogon"

#: A value of TOKEN_INFORMATION_CLASS
TOKEN_ELEVATION_TYPE_CLASS = 18
#: A value of TOKEN_ELEVATION_TYPE
TOKEN_ELEVATION_TYPE_FULL = 2

def _isRunningElevated():
	"""
	Determine whether NVDA is running as an elevated administrator.

	When UAC is enabled and a user with administrator privileges signs in,
	they get a "split token", in which the administrative powers in their token are disabled.
	When the user elevates their token, those administrative powers are enabled.

	A return of C{False} does not guarantee that NVDA is being run as a standard user;
	we may be an administrator on a machine with UAC disabled, or on Windows XP, which doesn't have UAC.
	@return: C{True} if NVDA is being run by an elevated administrator; C{False} otherwise.
	@rtype: bool
	"""
	import winKernel
	import winVersion
	if winVersion.winVersion.major < 6:
		return False
	elevationType = DWORD()
	actualSize = DWORD()
	token = winKernel.OpenProcessToken(winKernel.GetCurrentProcess(), winKernel.MAXIMUM_ALLOWED)
	try:
		if not ctypes.windll.advapi32.GetTokenInformation(
			token,
			TOKEN_ELEVATION_TYPE_CLASS,
			ctypes.byref(elevationType),
			ctypes.sizeof(elevationType),
			ctypes.byref(actualSize)
		):
			raise ctypes.WinError()
	finally:
		winKernel.closeHandle(token)
	return elevationType.value == TOKEN_ELEVATION_TYPE_FULL
