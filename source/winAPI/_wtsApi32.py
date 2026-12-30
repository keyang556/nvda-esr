#winAPI/_wtsApi32.py
#A part of NonVisual Desktop Access (NVDA)
#Copyright (C) 2022-2023 NV Access Limited
#This file is covered by the GNU General Public License.
#See the file COPYING for more details.

"""Definitions for the (Windows API) WTS Api32
Reference:
https://github.com/microsoft/win32metadata/blob/main/generation/WinSDK/RecompiledIdlHeaders/um/WtsApi32.h

This file refers to this header with the convention `WtsApi32.h#L36` meaning line 36 of the above link.
Import this module only when it is needed, i.e. on Windows 10 and later.
"""

import ctypes
from ctypes import windll, c_void_p, c_wchar, c_int, c_longlong, POINTER
from ctypes.wintypes import HANDLE, DWORD, ULONG, LONG, LPWSTR, BOOL

#: WtsApi32.h#L36
WTS_CURRENT_SERVER_HANDLE = HANDLE(0)
#: WtsApi32.h#L42
WTS_CURRENT_SESSION = DWORD(-1)

#: WtsApi32.h#L1245
WTSFreeMemory = windll.wtsapi32.WTSFreeMemory
WTSFreeMemory.argtypes = (
	c_void_p, # [in] PVOID pMemory
)
WTSFreeMemory.restype = None

#: A value of WTS_INFO_CLASS, WtsApi32.h#L322
WTSSessionInfoEx = 25

#: WtsApi32.h#L81
WINSTATIONNAME_LENGTH = 32
#: WtsApi32.h#L82
DOMAIN_LENGTH = 17
#: WtsApi32.h#L60
USERNAME_LENGTH = 20

class WTSINFOEX_LEVEL1_W(ctypes.Structure):
	"""WtsApi32.h#L443
	https://learn.microsoft.com/en-us/windows/win32/api/wtsapi32/ns-wtsapi32-wtsinfoex_level1_w
	"""
	_fields_ = (
		("SessionId", ULONG),
		("SessionState", c_int), # WTS_CONNECTSTATE_CLASS
		("SessionFlags", LONG),
		("WinStationName", c_wchar * (WINSTATIONNAME_LENGTH + 1)),
		("UserName", c_wchar * (USERNAME_LENGTH + 1)),
		("DomainName", c_wchar * (DOMAIN_LENGTH + 1)),
		("LogonTime", c_longlong),
		("ConnectTime", c_longlong),
		("DisconnectTime", c_longlong),
		("LastInputTime", c_longlong),
		("CurrentTime", c_longlong),
		("IncomingBytes", DWORD),
		("OutgoingBytes", DWORD),
		("IncomingFrames", DWORD),
		("OutgoingFrames", DWORD),
		("IncomingCompressedBytes", DWORD),
		("OutgoingCompressedBytes", DWORD),
	)

class WTSINFOEX_LEVEL_W(ctypes.Union):
	"""WtsApi32.h#L483
	https://learn.microsoft.com/en-us/windows/win32/api/wtsapi32/ns-wtsapi32-wtsinfoex_level_w
	"""
	_fields_ = (
		("WTSInfoExLevel1", WTSINFOEX_LEVEL1_W),
	)

class WTSINFOEXW(ctypes.Structure):
	"""WtsApi32.h#L491
	https://learn.microsoft.com/en-us/windows/win32/api/wtsapi32/ns-wtsapi32-wtsinfoexw
	"""
	_fields_ = (
		("Level", DWORD),
		("Data", WTSINFOEX_LEVEL_W),
	)

# WtsApi32.h#L1011
# https://learn.microsoft.com/en-us/windows/win32/api/wtsapi32/nf-wtsapi32-wtsquerysessioninformationw
WTSQuerySessionInformation = windll.wtsapi32.WTSQuerySessionInformationW
WTSQuerySessionInformation.argtypes = (
	HANDLE, # [in] HANDLE hServer
	DWORD, # [in] DWORD SessionId
	c_int, # [in] WTS_INFO_CLASS WTSInfoClass
	POINTER(LPWSTR), # [out] LPWSTR * ppBuffer. Holds WTSINFOEXW, use ctypes.cast
	POINTER(DWORD), # [out] DWORD * pBytesReturned
)
WTSQuerySessionInformation.restype = BOOL # On failure, the return value is zero.

# Values of WTSINFOEX_LEVEL1_W.SessionFlags, WtsApi32.h#L437.
# All other values, such as 0xFFFFFFFF (WTS_SESSIONSTATE_UNKNOWN), mean that the state is unknown (#14379).
# Note that these values are reversed on Windows 7, where they aren't used.
#: The session is locked.
WTS_SESSIONSTATE_LOCK = 0x0
#: The session is unlocked.
WTS_SESSIONSTATE_UNLOCK = 0x1
