# A part of NonVisual Desktop Access (NVDA)
# This file is covered by the GNU General Public License.
# See the file COPYING for more details.
# Copyright (C) 2024-2025 NV Access Limited

"""Unit tests for the installer module."""

import pathlib
import tempfile
from typing import NamedTuple
import unittest
from unittest.mock import MagicMock, call, patch

from parameterized import parameterized

from gui import installerGui
import installer


class Test_tryCopyFile(unittest.TestCase):
	_sourcePath = r"C:\source.txt"
	_destPath = r"C:\destination.txt"
	_qualifiedSourcePath = rf"\\?\{_sourcePath}"
	_qualifiedDestPath = rf"\\?\{_destPath}"

	@patch("installer.time.sleep")
	@patch("installer.winBindings.kernel32.CopyFile", return_value=1)
	def test_successDoesNotRetry(self, copyFileMock: MagicMock, sleepMock: MagicMock):
		installer.tryCopyFile(self._sourcePath, self._destPath)

		copyFileMock.assert_called_once_with(
			self._qualifiedSourcePath,
			self._qualifiedDestPath,
			False,
		)
		sleepMock.assert_not_called()

	def test_temporaryFailuresAreRetried(self):
		with (
			patch(
				"installer.winBindings.kernel32.CopyFile",
				side_effect=(0, 0, 1),
			) as copyFileMock,
			patch("installer.ctypes.GetLastError", return_value=33),
			patch("installer.os.path.exists", return_value=False),
			patch("installer.time.sleep") as sleepMock,
		):
			installer.tryCopyFile(
				self._sourcePath,
				self._destPath,
				numRetries=3,
				retryInterval=0.25,
			)

		self.assertEqual(copyFileMock.call_count, 3)
		self.assertEqual(
			sleepMock.call_args_list,
			[call(0.25), call(0.25)],
		)

	def test_exhaustedRetriesRaiseOriginalError(self):
		with (
			patch(
				"installer.winBindings.kernel32.CopyFile",
				return_value=0,
			) as copyFileMock,
			patch("installer.ctypes.GetLastError", return_value=33),
			patch("installer.os.path.exists", return_value=False),
			patch("installer.time.sleep") as sleepMock,
			self.assertRaisesRegex(OSError, r"error 33 copying"),
		):
			installer.tryCopyFile(
				self._sourcePath,
				self._destPath,
				numRetries=3,
				retryInterval=0.25,
			)

		self.assertEqual(copyFileMock.call_count, 3)
		self.assertEqual(
			sleepMock.call_args_list,
			[call(0.25), call(0.25), call(0.25)],
		)

	def test_existingDestinationUsesOverwriteFallbackWithoutRetry(self):
		tempPath = r"C:\temporary.txt"
		with (
			patch(
				"installer.winBindings.kernel32.CopyFile",
				side_effect=(0, 1),
			) as copyFileMock,
			patch("installer.ctypes.GetLastError", return_value=5),
			patch("installer.os.path.exists", return_value=True),
			patch(
				"installer._createEmptyTempFileForDeletingFile",
				return_value=tempPath,
			) as createTempFileMock,
			patch("installer.os.replace") as replaceMock,
			patch("installer.winKernel.moveFileEx") as moveFileMock,
			patch("installer.time.sleep") as sleepMock,
		):
			installer.tryCopyFile(self._sourcePath, self._destPath)

		self.assertEqual(
			copyFileMock.call_args_list,
			[
				call(
					self._qualifiedSourcePath,
					self._qualifiedDestPath,
					False,
				),
				call(
					self._qualifiedSourcePath,
					self._qualifiedDestPath,
					False,
				),
			],
		)
		createTempFileMock.assert_called_once()
		replaceMock.assert_called_once_with(self._qualifiedDestPath, tempPath)
		moveFileMock.assert_called_once_with(
			tempPath,
			None,
			installer.winKernel.MOVEFILE_DELAY_UNTIL_REBOOT,
		)
		sleepMock.assert_not_called()


class Test_BatchDeletion(unittest.TestCase):
	"""Tests for deleting previous installation files safely in a batch for the installation process.
	If any file fails to be deleted, the entire operation should be aborted.
	This ensure installations don't end up in a partially uninstalled state.
	"""

	def setUp(self) -> None:
		self._originalTempDir = tempfile.mkdtemp()
		self._sampleFiles = [
			"file1.txt",
			"file2.txt",
			"file3.txt",
		]
		for file in self._sampleFiles:
			pathlib.Path(self._originalTempDir, file).touch(exist_ok=False)

	def tearDown(self) -> None:
		for file in self._sampleFiles:
			f = pathlib.Path(self._originalTempDir, file)
			if f.exists():
				f.unlink()

	def test_deleteFilesSuccess(self):
		installer._deleteFileGroupOrFail(self._originalTempDir, self._sampleFiles)
		for file in self._sampleFiles:
			self.assertFalse(pathlib.Path(self._originalTempDir, file).exists())

	def test_deleteFilesFailure(self):
		with self.assertRaises(installer.RetriableFailure):
			with open(pathlib.Path(self._originalTempDir, self._sampleFiles[1]), "r"):
				installer._deleteFileGroupOrFail(self._originalTempDir, self._sampleFiles)

		# Assert files are back where they started
		for file in self._sampleFiles:
			self.assertTrue(pathlib.Path(self._originalTempDir, file).exists())

	def test_deleteNonExistantFilesSuccess(self):
		# Delete all expected files
		for file in self._sampleFiles:
			pathlib.Path(self._originalTempDir, file).unlink()

		installer._deleteFileGroupOrFail(self._originalTempDir, self._sampleFiles)
		for file in self._sampleFiles:
			self.assertFalse(pathlib.Path(self._originalTempDir, file).exists())

	def test_deleteNonExistantFileSuccess(self):
		# Delete 1 file
		pathlib.Path(self._originalTempDir, self._sampleFiles[1]).unlink()

		installer._deleteFileGroupOrFail(self._originalTempDir, self._sampleFiles)
		for file in self._sampleFiles:
			self.assertFalse(pathlib.Path(self._originalTempDir, file).exists())


class _ShouldWarnBeforeUpdateFactors(NamedTuple):
	remoteEnabled: bool
	isConnectedAsFollower: bool
	isUserAnAdmin: bool
	expectedReturn: bool = False


class testFollowerWarning(unittest.TestCase):
	@parameterized.expand(
		(
			_ShouldWarnBeforeUpdateFactors(
				remoteEnabled=False,
				isConnectedAsFollower=False,
				isUserAnAdmin=False,
			),
			_ShouldWarnBeforeUpdateFactors(
				remoteEnabled=False,
				isConnectedAsFollower=False,
				isUserAnAdmin=True,
			),
			_ShouldWarnBeforeUpdateFactors(
				remoteEnabled=False,
				isConnectedAsFollower=True,
				isUserAnAdmin=False,
			),
			_ShouldWarnBeforeUpdateFactors(
				remoteEnabled=False,
				isConnectedAsFollower=True,
				isUserAnAdmin=True,
			),
			_ShouldWarnBeforeUpdateFactors(
				remoteEnabled=True,
				isConnectedAsFollower=False,
				isUserAnAdmin=False,
			),
			_ShouldWarnBeforeUpdateFactors(
				remoteEnabled=True,
				isConnectedAsFollower=False,
				isUserAnAdmin=True,
			),
			_ShouldWarnBeforeUpdateFactors(
				remoteEnabled=True,
				isConnectedAsFollower=True,
				isUserAnAdmin=False,
				expectedReturn=True,
			),
			_ShouldWarnBeforeUpdateFactors(
				remoteEnabled=True,
				isConnectedAsFollower=True,
				isUserAnAdmin=True,
			),
		),
	)
	def test_shouldWarnBeforeUpdate(
		self,
		remoteEnabled: bool,
		isConnectedAsFollower: bool,
		isUserAnAdmin: bool,
		expectedReturn: bool,
	):
		with patch("gui.installerGui._IsUserAnAdmin", return_value=isUserAnAdmin):
			with patch(
				"_remoteClient.client.RemoteClient",
				isConnectedAsFollower=isConnectedAsFollower,
			) as patchedRemoteClient:
				with patch.dict(
					"_remoteClient.__dict__",
					_remoteClient=patchedRemoteClient if remoteEnabled else None,
				):
					self.assertEqual(installerGui._shouldWarnBeforeUpdate(), expectedReturn)
