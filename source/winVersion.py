#winVersion.py
#A part of NonVisual Desktop Access (NVDA)
#Copyright (C) 2006-2017 NV Access Limited
#This file is covered by the GNU General Public License.
#See the file COPYING for more details.

import sys
import os
import winUser

winVersion=sys.getwindowsversion()
winVersionText="{v.major}.{v.minor}.{v.build}".format(v=winVersion)
if winVersion.service_pack_major!=0:
	winVersionText+=" service pack %d"%winVersion.service_pack_major
	if winVersion.service_pack_minor!=0:
		winVersionText+=".%d"%winVersion.service_pack_minor
winVersionText+=" %s" % ("workstation","domain controller","server")[winVersion.product_type-1]

def canRunVc2010Builds():
	if (winVersion.major, winVersion.minor) < (5, 1):
		# Earlier than Windows XP.
		return False
	if winVersion.major == 5:
		if winVersion.minor == 1:
			# Windows XP for x86.
			return winVersion.service_pack_major >= 2
		if winVersion.minor == 2 and winVersion.product_type!=1: 
			# Windows Server 2003.
			# (5.2 x64 is Windows XP x64. Its RTM is based on Server 2003 sp1,
			# so all versions should be fine.)
			return winVersion.service_pack_major >= 1
	return True

def isSupportedByNewerNVDA():
	"""Whether this system meets the minimum system requirements of NVDA 2017.4 to 2023.3, and of the NVDA ESR
	versions based on NVDA 2023.3: Windows 7 Service Pack 1, Windows Server 2008 R2 Service Pack 1 and above.
	@rtype: bool
	"""
	return (winVersion.major, winVersion.minor, winVersion.service_pack_major) >= (6, 1, 1)

def isSupportedByLatestESR():
	"""Whether this system meets the minimum system requirements of the NVDA ESR versions based on NVDA 2025.3:
	Windows 8.1 and above, including 32-bit editions.
	@rtype: bool
	"""
	return (winVersion.major, winVersion.minor) >= (6, 3)

def isSupportedByOfficialNVDA():
	"""Whether this system meets the minimum system requirements of NVDA 2026.1:
	64-bit editions of Windows 10, Windows Server 2016 and above, except for Windows 10 on ARM64.
	@rtype: bool
	"""
	# PROCESSOR_ARCHITEW6432 is only set for 32-bit processes on 64-bit editions of Windows.
	architecture = os.environ.get("PROCESSOR_ARCHITEW6432") or os.environ.get("PROCESSOR_ARCHITECTURE")
	if architecture == "ARM64":
		# Windows 11
		return (winVersion.major, winVersion.minor, winVersion.build) >= (10, 0, 22000)
	return architecture == "AMD64" and winVersion.major >= 10

UWP_OCR_DATA_PATH = os.path.expandvars(r"$windir\OCR")
def isUwpOcrAvailable():
	return os.path.isdir(UWP_OCR_DATA_PATH)
