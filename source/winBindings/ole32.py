# A part of NonVisual Desktop Access (NVDA)
# Copyright (C) 2025 NV Access Limited
# This file may be used under the terms of the GNU General Public License, version 2 or later, as modified by the NVDA license.
# For full terms and any additional permissions, see the NVDA license file: https://github.com/nvaccess/nvda/blob/master/copying.txt

"""Functions exported by ole32.dll, and supporting data structures and enumerations."""

from ctypes import (
	HRESULT,
	WINFUNCTYPE,
	c_voidp,
	WinDLL,
)
from ctypes.wintypes import (
	DWORD,
	LPDWORD,
	LPHANDLE,
	LPVOID,
	ULONG,
)


# A separate instance, as setting argument types on the shared one would affect all other callers.
dll = WinDLL("ole32")


CoTaskMemFree = dll.CoTaskMemFree
"""
Frees a block of task memory previously allocated through a call to the CoTaskMemAlloc or CoTaskMemRealloc function.

.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/combaseapi/nf-combaseapi-cotaskmemfree
"""
CoTaskMemFree.restype = c_voidp
CoTaskMemFree.argtypes = (
	LPVOID,  # pv: A pointer to the memory block to be freed.
)

CoWaitForMultipleHandles = WINFUNCTYPE(None)(("CoWaitForMultipleHandles", dll))
"""
Waits for specified handles to be signaled or for a specified timeout period to elapse.

.. seealso::
	https://learn.microsoft.com/en-us/windows/win32/api/combaseapi/nf-combaseapi-cowaitformultiplehandles
"""
CoWaitForMultipleHandles.restype = HRESULT
CoWaitForMultipleHandles.argtypes = (
	DWORD,  # dwFlags: Indicates how the wait is to be handled.
	DWORD,  # dwTimeout: The timeout period, in milliseconds.
	ULONG,  # cHandles: The number of elements in the pHandles array.
	LPHANDLE,  # pHandles: An array of handles.
	LPDWORD,  # lpdwindex: A pointer to a variable that receives the zero-based index of the signaled handle.
)
