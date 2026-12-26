# A part of NonVisual Desktop Access (NVDA)
# Copyright (C) 2013-2020 NV Access Limited, Leonard de Ruijter
# This file is covered by the GNU General Public License.
# See the file COPYING for more details.

"""Set up the Python environment when running from source.
"""

import sys
import os

# Get the path to the top of the repo; i.e. where include and miscDeps are.
TOP_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Directories containing Python modules included in git submodules.
PYTHON_DIRS = (
	os.path.join(TOP_DIR, "miscDeps", "python"),
	# BrlAPI for Python 3.8, which miscDeps does not provide.
	os.path.join(TOP_DIR, "include", "brlapi"),
	# txt2tags, which miscDeps no longer provides.
	os.path.join(TOP_DIR, "include", "txt2tags"),
)

#Check for existance of each Python dir
for path in PYTHON_DIRS:
	if not os.path.exists(path):
		raise OSError("Path %s does not exist. Perhaps try running git submodule update --init"%path)

# sys.path[0] will always be the current dir, which should take precedence.
# Insert our include paths after that.
sys.path[1:1] = PYTHON_DIRS

# Since Python 3.8, the DLLs which extension modules depend on are not searched for in sys.path.
for path in PYTHON_DIRS:
	os.add_dll_directory(path)
