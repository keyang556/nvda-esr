# A part of NonVisual Desktop Access (NVDA)
# Copyright (C) 2025 NV Access Limited
# This file may be used under the terms of the GNU General Public License, version 2 or later, as modified by the NVDA license.
# For full terms and any additional permissions, see the NVDA license file: https://github.com/nvaccess/nvda/blob/master/copying.txt

"""Functions exported by user32.dll, and supporting data structures and enumerations."""

from ctypes import (
	Structure,
	WINFUNCTYPE,
	c_int,
	c_uint,
	c_long,
	c_longlong,
	c_void_p,
	sizeof,
	WinDLL,
	POINTER,
)
from ctypes.wintypes import (
	BOOL,
	DWORD,
	BYTE,
	RECT,
	HANDLE,
	HHOOK,
	HINSTANCE,
	HMENU,
	HICON,
	HBRUSH,
	HDC,
	HWND,
	LPARAM,
	LPWSTR,
	LPCWSTR,
	LPMSG,
	PMSG,
	UINT,
	WPARAM,
	ATOM,
)
from enum import IntEnum


class WH(IntEnum):
	"""Hook types accepted by SetWindowsHookEx.

	.. seealso::
		https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowshookexw
	"""

	GETMESSAGE = 3
	"""Monitors messages retrieved by GetMessage or PeekMessage.

	.. seealso::
		https://learn.microsoft.com/en-us/windows/win32/winmsg/getmsgproc
	"""


class HC(IntEnum):
	"""Hook callback codes.

	.. seealso::
		https://learn.microsoft.com/en-us/windows/win32/winmsg/getmsgproc
	"""

	ACTION = 0
	"""The hook procedure must process the message."""


class SC(IntEnum):
	"""System commands sent with WM_SYSCOMMAND.

	.. seealso::
		https://learn.microsoft.com/en-us/windows/win32/menurc/wm-syscommand
	"""

	MINIMIZE = 0xF020
	"""Minimizes the window."""

	MAXIMIZE = 0xF030
	"""Maximizes the window."""

	CLOSE = 0xF060
	"""Closes the window."""

	RESTORE = 0xF120
	"""Restores the window to its normal position and size."""

	TASKLIST = 0xF130
	"""Activates the Start menu."""


SYSCOMMAND_MASK: int = 0xFFF0
"""Mask off the four low-order bits reserved by Windows in WM_SYSCOMMAND's wParam."""


class PAINTSTRUCT(Structure):
	_fields_ = [
		("hdc", HDC),
		("fErase", BOOL),
		("rcPaint", RECT),
		("fRestore", BOOL),
		("fIncUpdate", BOOL),
		("rgbReserved", BYTE * 32),
	]


# LRESULT is defined as LONG_PTR (signed type)
if sizeof(c_long) == sizeof(c_void_p):
	LRESULT = c_long
elif sizeof(c_longlong) == sizeof(c_void_p):
	LRESULT = c_longlong
else:
	raise RuntimeError("Unsupported platform")


HCURSOR = HANDLE

WNDPROC = WINFUNCTYPE(LRESULT, HWND, c_uint, WPARAM, LPARAM)


class WNDCLASSEXW(Structure):
	_fields_ = [
		("cbSize", c_uint),  # noqa: F405
		("style", c_uint),  # noqa: F405
		("lpfnWndProc", WNDPROC),
		("cbClsExtra", c_int),
		("cbWndExtra", c_int),
		("hInstance", HINSTANCE),  # noqa: F405
		("hIcon", HICON),  # noqa: F405
		("HCURSOR", HCURSOR),
		("hbrBackground", HBRUSH),  # noqa: F405
		("lpszMenuName", LPWSTR),  # noqa: F405
		("lpszClassName", LPWSTR),  # noqa: F405
		("hIconSm", HICON),  # noqa: F405
	]


# A separate instance, as setting argument types on the shared one would affect all other callers.
dll = WinDLL("user32")

CallNextHookEx = dll.CallNextHookEx
"""
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-callnexthookex
"""
CallNextHookEx.argtypes = (
	HHOOK,  # hook
	c_int,  # code
	WPARAM,
	LPARAM,
)
CallNextHookEx.restype = LRESULT

GetMessage = dll.GetMessageW
"""
Retrieves a message from the calling thread's message queue, dispatching incoming sent messages until a posted message is available for retrieval.

.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-getmessagew
"""
GetMessage.argtypes = (
	LPMSG,  # lpMsg
	HWND,  # hWnd
	UINT,  # wMsgFilterMin
	UINT,  # wMsgFilterMax
)
GetMessage.restype = BOOL

HOOKPROC = WINFUNCTYPE(LRESULT, c_int, WPARAM, LPARAM)  # noqa: F405

SetWindowsHookEx = dll.SetWindowsHookExW
SetWindowsHookEx.argtypes = (
	c_int,  # idHook
	HOOKPROC,  # lpfn
	HINSTANCE,  # hMod
	DWORD,  # dwThreadId
)
SetWindowsHookEx.restype = HHOOK

DefWindowProc = dll.DefWindowProcW
"""
Calls the default window procedure to provide default processing for any window messages that an application does not process.

.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-defwindowprocw
"""
DefWindowProc.argtypes = (
	HWND,
	UINT,  # msg
	WPARAM,
	LPARAM,
)
DefWindowProc.restype = LRESULT

CreateWindowEx = dll.CreateWindowExW
"""
Creates an overlapped, pop-up, or child window with an extended window style.
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-createwindowexw
"""
CreateWindowEx.argtypes = (
	DWORD,  # dwExStyle
	LPCWSTR,  # lpClassName
	LPCWSTR,  # lpWindowName
	DWORD,  # dwStyle
	c_int,  # x
	c_int,  # y
	c_int,  # nWidth
	c_int,  # nHeight
	HWND,  # hWndParent
	HMENU,  # hMenu
	HINSTANCE,  # hInstance
	c_void_p,  # lpParam
)
CreateWindowEx.restype = HWND

RegisterClassEx = dll.RegisterClassExW
"""
Registers a window class for subsequent use in calls to the CreateWindow or CreateWindowEx function.
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-registerclassexw
"""
RegisterClassEx.argtypes = (
	POINTER(WNDCLASSEXW),  # lpWndClass
)
RegisterClassEx.restype = ATOM

UnregisterClass = dll.UnregisterClassW
"""
Unregisters a window class, freeing the memory used by the class and removing it from the system.
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-unregisterclassw
"""
UnregisterClass.argtypes = (
	LPCWSTR,  # lpClassName
	HINSTANCE,  # hInstance
)
UnregisterClass.restype = BOOL

BeginPaint = dll.BeginPaint
"""
Begins painting in the specified window by filling a PAINTSTRUCT structure with information about the painting.
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-beginpaint
"""
BeginPaint.argtypes = (
	HWND,  # hWnd
	POINTER(PAINTSTRUCT),  # lpPaint
)
BeginPaint.restype = HDC

EndPaint = dll.EndPaint
"""
Ends painting in the specified window by releasing the device context (DC) and invalidating the PAINTSTRUCT structure.
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-endpaint
"""
EndPaint.argtypes = (
	HWND,  # hWnd
	POINTER(PAINTSTRUCT),  # lpPaint
)
EndPaint.restype = BOOL

OpenClipboard = dll.OpenClipboard
"""
Opens the clipboard for examination and prevents other applications from modifying the clipboard content until the clipboard is closed.
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-openclipboard
"""
OpenClipboard.argtypes = (
	HWND,  # hWndNewOwner
)
OpenClipboard.restype = BOOL

CloseClipboard = dll.CloseClipboard
"""
Closes the clipboard and releases ownership of the clipboard to other applications.
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-closeclipboard
"""
CloseClipboard.argtypes = ()
CloseClipboard.restype = BOOL

GetClipboardData = dll.GetClipboardData
"""
Retrieves data from the clipboard in a specified format.
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-getclipboarddata
"""
GetClipboardData.argtypes = (
	UINT,  # uFormat
)
GetClipboardData.restype = HANDLE

SetClipboardData = dll.SetClipboardData
"""
Places data on the clipboard in a specified format.
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setclipboarddata
"""
SetClipboardData.argtypes = (
	UINT,  # uFormat
	HANDLE,  # hMem
)
SetClipboardData.restype = HANDLE

UnhookWindowsHookEx = WINFUNCTYPE(None)(("UnhookWindowsHookEx", dll))
"""
Removes a hook procedure installed in a hook chain by the ``SetWindowsHookEx`` function.

.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-UnhookWindowsHookEx
"""
UnhookWindowsHookEx.restype = BOOL
UnhookWindowsHookEx.argtypes = (
	HHOOK,  # hhk: Handle to the hook to be removed
)

DispatchMessage = WINFUNCTYPE(None)(("DispatchMessageW", dll))
"""
Dispatches a message to a window procedure.

.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-dispatchmessagew
"""
DispatchMessage.restype = LRESULT
DispatchMessage.argtypes = (
	PMSG,  # lpMsg
)

PostMessage = WINFUNCTYPE(None)(("PostMessageW", dll))
"""
Places a message in the message queue associated with the thread that created the specified window and returns without waiting for the thread to process the message.

.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-postmessagew
"""
PostMessage.restype = BOOL
PostMessage.argtypes = (
	HWND,  # hWnd: Handle to the window whose window procedure is to receive the message
	UINT,  # Msg: The message to be posted
	WPARAM,  # wParam: Additional message-specific information
	LPARAM,  # lParam: Additional message-specific information
)

PeekMessage = WINFUNCTYPE(None)(("PeekMessageW", dll))
"""
Dispatches incoming nonqueued messages, checks the thread message queue for a posted message, and retrieves the message (if any exist).

.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-peekmessagew
"""
PeekMessage.restype = BOOL
PeekMessage.argtypes = (
	LPMSG,  # lpMsg: Pointer to an MSG structure that receives message information
	HWND,  # hWnd: Handle to the window whose messages are to be retrieved
	UINT,  # wMsgFilterMin: The value of the first message in the range of messages to be examined
	UINT,  # wMsgFilterMax: The value of the last message in the range of messages to be examined
	UINT,  # wRemoveMsg: Specifies how messages are to be handled
)

IsHungAppWindow = WINFUNCTYPE(None)(("IsHungAppWindow", dll))
"""
Determines whether the system considers that a specified application is not responding.
An application is considered to be not responding if it is not waiting for input,
is not in startup processing, and has not called PeekMessage within the internal
timeout period (5 seconds).

.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-ishungappwindow
"""
IsHungAppWindow.restype = BOOL
IsHungAppWindow.argtypes = (
	HWND,  # hWnd: A handle to the window to be tested
)


class COMBOBOXINFO(Structure):
	"""
	Contains status information for a combo box.

	.. seealso::
		https://learn.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-comboboxinfo
	"""

	_fields_ = (
		("cbSize", DWORD),
		("rcItem", RECT),
		("rcButton", RECT),
		("stateButton", DWORD),
		("hwndCombo", HWND),
		("hwndItem", HWND),
		("hwndList", HWND),
	)


PCOMBOBOXINFO = POINTER(COMBOBOXINFO)

GetComboBoxInfo = WINFUNCTYPE(None)(("GetComboBoxInfo", dll))
"""
Retrieves information about the specified combo box.

.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-getcomboboxinfo
"""
GetComboBoxInfo.restype = BOOL
GetComboBoxInfo.argtypes = (
	HWND,  # hwndCombo: Handle to the combo box.
	PCOMBOBOXINFO,  # pcbi: Pointer to the structure that receives the combo box information.
)

WNDENUMPROC = WINFUNCTYPE(BOOL, HWND, LPARAM)
"""
An application-defined callback function used with the EnumWindows or EnumDesktopWindows function.
It receives top-level window handles.
"""

EnumWindows = WINFUNCTYPE(None)(("EnumWindows", dll))
"""
Enumerates all top-level windows on the screen by passing the handle to each window,
in turn, to an application-defined callback function.
EnumWindows continues until the last top-level window is enumerated or the callback function returns FALSE.
.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-enumwindows
"""
EnumWindows.argtypes = (
	WNDENUMPROC,  # lpEnumFunc
	LPARAM,  # lParam
)
EnumWindows.restype = BOOL
