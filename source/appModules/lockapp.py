#A part of NonVisual Desktop Access (NVDA)
#Copyright (C) 2015 NV Access Limited
#This file is covered by the GNU General Public License.
#See the file COPYING for more details.

import appModuleHandler
import controlTypes
import inputCore
import api
import eventHandler
import config
from logHandler import log
from NVDAObjects.lockscreen import LockScreenObject
from NVDAObjects.UIA import UIA
from utils.security import getSafeScripts
from winAPI.sessionTracking import isLockScreenModeActive

"""App module for the Windows 10 and 11 lock screen.
The lock screen runs as the logged in user on the default desktop,
so we need to explicitly stop people from accessing/changing things outside of the lock screen.

The lock screen allows other windows to be opened, so security related functions
are done at a higher level than the lockapp app module.
Refer to usages of `winAPI.sessionTracking.isLockScreenModeActive`.
"""

# Windows 10 lock screen container
class LockAppContainer(UIA):
	# Make sure the user can get to this so they can dismiss the lock screen from a touch screen.
	presentationType=UIA.presType_content

class AppModule(appModuleHandler.AppModule):

	def chooseNVDAObjectOverlayClasses(self,obj,clsList):
		if isinstance(obj,UIA) and obj.role==controlTypes.ROLE_PANE and obj.UIAElement.cachedClassName=="LockAppContainer":
			clsList.insert(0,LockAppContainer)

		if not isLockScreenModeActive():
			log.debugWarning(
				"LockApp is being initialized but NVDA does not expect Windows to be locked. "
				"DynamicNVDAObjectType may have failed to apply LockScreenObject. "
				"This means session lock state tracking has failed. "
			)
			clsList.insert(0, LockScreenObject)

	def event_foreground(self, obj, nextHandler):
		"""Set mouse object explicitly before continuing to the next handler.
		This is to prevent the mouse focus remaining on the desktop when locking the screen.
		"""
		api.setMouseObject(obj)
		nextHandler()

	SAFE_SCRIPTS = getSafeScripts()

	def _inputCaptor(self, gesture):
		script = gesture.script
		if not script:
			return True
		# Only allow specific scripts so people can't touch the clipboard, change NVDA config, etc.
		return script in self.SAFE_SCRIPTS

	def event_appModule_gainFocus(self):
		inputCore.manager._captureFunc = self._inputCaptor
		if not config.conf["reviewCursor"]["followFocus"]:
			# Move the review cursor so others can't access its previous position.
			self._oldReviewPos = api.getReviewPosition()
			self._oldReviewObj = self._oldReviewPos.obj
			api.setNavigatorObject(eventHandler.lastQueuedFocusObject)

	def event_appModule_loseFocus(self):
		if not config.conf["reviewCursor"]["followFocus"]:
			api.setReviewPosition(self._oldReviewPos)
			del self._oldReviewPos, self._oldReviewObj
		inputCore.manager._captureFunc = None
