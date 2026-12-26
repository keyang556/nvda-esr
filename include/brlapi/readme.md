# BrlAPI for Python 3.8

`brlapi.cp38-win32.pyd` is used by the BRLTTY braille display driver.
The `miscDeps` submodule only provides the BrlAPI Python extension for the version of Python used by official NVDA.

It was built with `build.sh` from the unmodified source code of [BRLTTY 6.6](https://github.com/brltty/brltty/tree/BRLTTY-6.6) (BrlAPI 0.8.5, LGPL 2.1), and uses `brlapi-0.8.dll` from the `miscDeps` submodule.
