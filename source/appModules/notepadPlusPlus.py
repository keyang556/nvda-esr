# A part of NonVisual Desktop Access (NVDA)
# Copyright (C) 2022 NV Access Limited, Lukasz Golonka
# This file may be used under the terms of the GNU General Public License, version 2 or later.
# For more details see: https://www.gnu.org/licenses/gpl-2.0.html

"""AppModule for Notepad++.
Do not rename! The executable file for Notepad++ is named `notepad++` and `+` is not a valid character
in Python's import statements.
This module is mapped to the right binary separately.
"""

import ctypes

import appModuleHandler
from NVDAObjects.inputComposition import (
	CandidateItem,
	CandidateList,
	InputComposition,
	InputCompositionTextInfo,
)
import NVDAObjects.window.scintilla as ScintillaBase


class CharacterRangeStructLongLong(ctypes.Structure):
	"""By default character ranges in Scintilla are represented by longs.
	However long is not big enough for files over 2 GB,
	therefore in 64-bit builds of Notepad++ 8.3 and later
	these ranges are represented by longlong.
	"""
	_fields_ = [
		('cpMin', ctypes.c_longlong),
		('cpMax', ctypes.c_longlong),
	]


class ScintillaTextInfoNpp83(ScintillaBase.ScintillaTextInfo):
	"""Text info for 64-bit builds of Notepad++ 8.3 and later.
	"""

	class TextRangeStruct(ctypes.Structure):
		_fields_ = [
			('chrg', CharacterRangeStructLongLong),
			('lpstrText', ctypes.c_char_p),
		]


def _hasActiveInputComposition(obj):
	"""Return True when NVDA has current IME composition text on this object."""
	if getattr(obj, "isReading", False):
		return bool(getattr(obj, "readingString", ""))
	return bool(getattr(obj, "compositionString", ""))


class NppEdit(ScintillaBase.Scintilla):

	def _get_name(self):
		if isinstance(self, InputComposition):
			# Don't replace the name of the composition with the name of the window.
			return InputComposition.name
		return super(NppEdit, self).name

	def _get_TextInfo(self):
		if _hasActiveInputComposition(self):
			return InputCompositionTextInfo
		if self.appModule.is64BitProcess:
			appVerMajor, appVerMinor = self.appModule.productVersion.split(".")[:2]
			# When retrieving the version, Notepad++ concatenates
			# minor, patch, build in major.minor.patch.build to the form of major.minor
			# https://github.com/notepad-plus-plus/npp-usermanual/blob/master/content/docs/plugin-communication.md#nppm_getnppversion
			# e.g. '8.3' for '8.3', '8.21' for '8.2.1' and '8.192' for '8.1.9.2'.
			# Therefore, only use the first digit of the minor version to match against version 8.3 or later.
			if int(appVerMajor) >= 8 and int(appVerMinor[0]) >= 3:
				return ScintillaTextInfoNpp83
		return super(NppEdit, self).TextInfo


class AppModule(appModuleHandler.AppModule):

	def chooseNVDAObjectOverlayClasses(self, obj, clsList):
		if isinstance(obj, (CandidateList, CandidateItem)):
			# NVDA creates these objects for the window of the editor while text is being composed.
			# They aren't editors, so NppEdit would replace their names and roles.
			return
		if obj.windowClassName == "Scintilla" and obj.windowControlID == 0:
			clsList.insert(0, NppEdit)
