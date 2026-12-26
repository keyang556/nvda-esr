#!/bin/bash
# Builds brlapi.cp38-win32.pyd on Linux. See readme.md in this directory.
# Usage: build.sh <BRLTTY source> <32-bit Windows Python 3.8 directory> <brlapi-0.8.dll> <build directory>
# Requires: gawk, uv, i686-w64-mingw32-gcc
set -e
SRC=$(realpath "$1"); PY=$(realpath "$2"); DLL=$(realpath "$3"); OUT=$4
PGM=$SRC/Programs; BND=$SRC/Bindings/Python
COMMANDS="$SRC/Headers/brl_cmds.h $SRC/Headers/brl_custom.h"
mkdir -p "$OUT/Programs"; cd "$OUT"
version=($(sed -n 's/^AC_SUBST(\[api_\(major\|minor\|revision\)\], \[\([0-9]*\)\])/\2/p' "$SRC/configure.ac"))
sed -e 's/#undef BRLAPI_WIN32/#define BRLAPI_WIN32 1/' \
	-e "s/#undef BRLAPI_RELEASE/#define BRLAPI_RELEASE \"${version[0]}.${version[1]}.${version[2]}\"/" \
	-e "s/#undef BRLAPI_MAJOR/#define BRLAPI_MAJOR ${version[0]}/" \
	-e "s/#undef BRLAPI_MINOR/#define BRLAPI_MINOR ${version[1]}/" \
	-e "s/#undef BRLAPI_REVISION/#define BRLAPI_REVISION ${version[2]}/" \
	"$PGM/brlapi.h.in" > Programs/brlapi.h
cp "$PGM"/brlapi_{protocol,keycodes,param}.h Programs/
gawk -f "$PGM/brlapi_constants.awk" -f "$PGM/brl_cmds.awk" $COMMANDS > Programs/brlapi_constants.h
gawk -f "$PGM/brlapi.awk" -f "$BND/constants.awk" -f "$PGM/brl_cmds.awk" \
	Programs/brlapi.h Programs/brlapi_keycodes.h Programs/brlapi_param.h $COMMANDS > constants.auto.pyx
cp "$BND"/{brlapi.pyx,c_brlapi.pxd,bindings.c,bindings.h} .
uv tool run --from 'cython==0.29.37' cython -3 -I. -X embedsignature=True -o brlapi.auto.c brlapi.pyx
i686-w64-mingw32-gcc -shared -O2 -s -static-libgcc -I. -IPrograms -I"$PGM" -I"$PY/include" \
	-o brlapi.cp38-win32.pyd brlapi.auto.c bindings.c "$DLL" "$PY/libs/python38.lib"
