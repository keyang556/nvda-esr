#NVDAObjects/lockscreen.py
#A part of NonVisual Desktop Access (NVDA)
#Copyright (C) 2022-2023 NV Access Limited
#This file is covered by the GNU General Public License.
#See the file COPYING for more details.

from . import NVDAObject

class LockScreenObject(NVDAObject):
	"""
	Prevent users from object navigating outside of the lock screen.
	While usages of `utils.security.objectBelowLockScreenAndWindowsIsLocked` prevent
	the user from moving to the object, this overlay class prevents reading neighbouring objects.
	"""

	def _get_next(self):
		nextObject = super(LockScreenObject, self)._get_next()
		if nextObject and nextObject.appModule.appName == self.appModule.appName:
			return nextObject
		return None

	def _get_previous(self):
		previousObject = super(LockScreenObject, self)._get_previous()
		if previousObject and previousObject.appModule.appName == self.appModule.appName:
			return previousObject
		return None

	def _get_parent(self):
		parentObject = super(LockScreenObject, self)._get_parent()
		if parentObject and parentObject.appModule.appName == self.appModule.appName:
			return parentObject
		return None
