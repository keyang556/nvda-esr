#!/bin/bash
# Which versions of Windows show the dialog, and which page does it open? 32-bit editions only.
export WINEARCH=win32 WINEDEBUG=-all DISPLAY=:99 XDG_RUNTIME_DIR=$(mktemp -d)
mkdir -p bin; printf '#!/bin/sh\necho "$@" >> %s/opened.txt\n' "$PWD" > bin/xdg-open; chmod +x bin/xdg-open; export PATH=$PWD/bin:$PATH
Xvfb :99 -screen 0 1280x800x24 >/dev/null 2>&1 & sleep 1; openbox >/dev/null 2>&1 &
R=$PWD; 7z x output/nvda*.exe -onew -y >/dev/null; app=$(dirname "$(find $R/new -iname nvda_noUIAccess.exe | head -1)")
bad=0
for v in winxp:no vista:no win7:which-version win8:which-version win81:releases/latest win10:releases/latest; do
	ver=${v%%:*}; want=${v#*:}
	export WINEPREFIX=$R/p_$ver; timeout 180 wineboot -i >/dev/null 2>&1; timeout 60 winecfg /v $ver >/dev/null 2>&1; wineserver -w
	mkdir -p c_$ver; printf 'schemaVersion = 2\r\n[general]\r\n\tshowWelcomeDialogAtStartup = False\r\n[update]\r\n\tautoCheck = False\r\n[speech]\r\n\tsynth = silence\r\n' > c_$ver/nvda.ini
	rm -f opened.txt
	( cd "$app" && exec timeout -k 5 90 wine nvda_noUIAccess.exe --debug-logging --log-file="Z:$R/c_$ver/nvda.log" --config-path="Z:$R/c_$ver" ) >/dev/null 2>&1 &
	w=""; for i in $(seq 1 100); do w=$(xdotool search --onlyvisible --name '^NVDA ESR$' 2>/dev/null | head -1); [ -n "$w" ] && break; [ $i -gt 60 ] && grep -q "NVDA initialized" c_$ver/nvda.log 2>/dev/null && break; sleep .5; done
	if [ -n "$w" ]; then sleep 2; xdotool windowactivate "$w"; sleep 1; xdotool key alt+d; sleep 5; fi
	got=$(cat opened.txt 2>/dev/null); init=$(grep -c "NVDA initialized" c_$ver/nvda.log); running=$(pgrep -fc nvda_noUIAccess)
	if [ $want = no ]; then [ -z "$w" ] && r=ok || r=FAILED; else [[ -n "$w" && "$got" == *"$want"* ]] && r=ok || r=FAILED; fi
	[ $r = ok ] && [ "$init" -gt 0 ] || bad=1
	echo "CHECK $r $ver ($(grep -ao 'Windows version .*' c_$ver/nvda.log | tr -d '\r')) dialog=$([ -n "$w" ] && echo yes || echo no) opened=$got initialized=$init processes=$running"
	tr -d '\r' < c_$ver/nvda.log | grep -aA12 "^CRITICAL\|^ERROR.*\(gui\|core\|unhandled\)" | head -20
	wineserver -k; sleep 1
done
exit $bad
