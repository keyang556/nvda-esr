#tests/unit/test_notepadPlusPlus.py
#A part of NonVisual Desktop Access (NVDA)
#This file is covered by the GNU General Public License.
#See the file COPYING for more details.
#Copyright (C) 2026 NVDA ESR contributors

"""Unit tests for the Notepad++ app module.
"""

import unittest
import appModuleHandler
import controlTypes
import textInfos
import windowUtils
from NVDAObjects.inputComposition import InputComposition, InputCompositionTextInfo, CandidateList, CandidateItem
from NVDAObjects.window import Window
from NVDAObjects.window.scintilla import ScintillaTextInfo
# The module for the executable, notepad++, only exposes this module.
from appModules import notepadPlusPlus

class FakeNppAppModule(notepadPlusPlus.AppModule):
	"""The app module for Notepad++ without a running process.
	"""
	is64BitProcess = True
	productVersion = "8.3"

	def __init__(self):
		appModuleHandler.baseObject.ScriptableObject.__init__(self)
		self.processID = 0
		self.appName = "notepad++"
		self.processHandle = None

	def __del__(self):
		pass

class ScintillaWindow(windowUtils.CustomWindow):
	className = u"Scintilla"

class TestNotepadPlusPlus(unittest.TestCase):

	def setUp(self):
		self.appModule = FakeNppAppModule()
		self._origGetAppModule = appModuleHandler.getAppModuleForNVDAObject
		appModuleHandler.getAppModuleForNVDAObject = lambda obj: self.appModule
		self.window = ScintillaWindow(u"Notepad++")

	def tearDown(self):
		self.window.destroy()
		appModuleHandler.getAppModuleForNVDAObject = self._origGetAppModule

	def _makeEditor(self):
		return Window(windowHandle=self.window.handle, chooseBestAPI=False)

	def test_editor(self):
		obj = self._makeEditor()
		self.assertIsInstance(obj, notepadPlusPlus.NppEdit)
		self.assertEqual(obj.name, u"Notepad++")
		self.assertEqual(obj.role, controlTypes.ROLE_EDITABLETEXT)

	def test_textInfoDependsOnVersion(self):
		for is64Bit, version, expected in (
			(True, "8.3", notepadPlusPlus.ScintillaTextInfoNpp83),
			(True, "8.31", notepadPlusPlus.ScintillaTextInfoNpp83),
			(True, "8.6.9", notepadPlusPlus.ScintillaTextInfoNpp83),
			(True, "8.21", ScintillaTextInfo),
			(True, "8.192", ScintillaTextInfo),
			(True, "7.5.1", ScintillaTextInfo),
			(False, "8.3", ScintillaTextInfo),
		):
			self.appModule.is64BitProcess = is64Bit
			self.appModule.productVersion = version
			self.assertIs(self._makeEditor().TextInfo, expected, "64-bit: %s, version %s" % (is64Bit, version))

	def test_inputComposition(self):
		obj = InputComposition(parent=self._makeEditor())
		self.assertEqual(obj.name, InputComposition.name)
		obj.compositionString = u"\u6ce8\u97f3"
		obj.compositionSelectionOffsets = (1, 1)
		obj.invalidateCache()
		self.assertIs(obj.TextInfo, InputCompositionTextInfo)
		info = obj.makeTextInfo(textInfos.POSITION_CARET)
		info.expand(textInfos.UNIT_CHARACTER)
		self.assertEqual(info.text, u"\u97f3")

	def test_inputCompositionReading(self):
		obj = InputComposition(parent=self._makeEditor())
		obj.isReading = True
		obj.readingString = u"\u3127\u3123"
		obj.readingSelectionOffsets = (0, 0)
		obj.invalidateCache()
		self.assertIs(obj.TextInfo, InputCompositionTextInfo)
		self.assertEqual(obj.makeTextInfo(textInfos.POSITION_ALL).text, u"\u3127\u3123")

	def test_candidates(self):
		composition = InputComposition(parent=self._makeEditor())
		candidateList = CandidateList(parent=composition)
		self.assertEqual(candidateList.name, CandidateList.name)
		self.assertEqual(candidateList.role, controlTypes.ROLE_LIST)
		item = CandidateItem(parent=composition, candidateStrings=[u"\u97f3", u"\u56e0"], candidateIndex=1)
		self.assertNotIsInstance(item, notepadPlusPlus.NppEdit)
		self.assertEqual(item.role, controlTypes.ROLE_LISTITEM)
		self.assertEqual(item.basicText, u"\u56e0")
		self.assertIn(u"\u56e0", item.name)
