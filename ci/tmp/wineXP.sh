#!/bin/bash
# Start the official and the new version in Wine which reports Windows XP.
export WINEARCH=win32 WINEPREFIX=$HOME/xp WINEDEBUG=-all DISPLAY=:99
Xvfb :99 -screen 0 1280x800x24 >/dev/null 2>&1 &
sleep 2
timeout 180 wineboot -i >/dev/null 2>&1
timeout 60 winecfg /v winxp || timeout 60 winecfg -v winxp
wineserver -w
wine cmd /c ver
curl -sSfL -o official.exe https://www.nvaccess.org/download/nvda/releases/2017.3/nvda_2017.3.exe
R=$PWD
for which in official new; do
	[ $which = new ] && exe=$(ls output/nvda*.exe | head -1) || exe=official.exe
	mkdir -p $which/config && 7z x "$exe" -o$which -y >/dev/null
	app=$(dirname "$(find $R/$which -iname nvda_noUIAccess.exe | head -1)")
	printf 'schemaVersion = 2\r\n[general]\r\n\tshowWelcomeDialogAtStartup = False\r\n[update]\r\n\tautoCheck = False\r\n[speech]\r\n\tsynth = silence\r\n' > $which/config/nvda.ini
	echo "=================== $which: $exe"
	( cd "$app" && exec timeout -k 5 100 wine nvda_noUIAccess.exe --debug-logging --log-file="Z:$R/$which/nvda.log" --config-path="Z:$R/$which/config" ) > $which/out.txt 2>&1 &
	pid=$!
	for i in $(seq 1 60); do grep -q "NVDA initialized" $which/nvda.log 2>/dev/null && break; kill -0 $pid 2>/dev/null || break; sleep 1; done
	grep -q "NVDA initialized" $which/nvda.log 2>/dev/null && echo "CHECK ok     $which started" || echo "CHECK FAILED $which did not start"
	WINEDEBUG=-all timeout 40 wine notepad >/dev/null 2>&1 &
	sleep 20
	( cd "$app" && timeout 30 wine nvda_noUIAccess.exe --quit )
	wait $pid; echo "exit code $?"
	wineserver -k; sleep 3
	echo "-- output"; tail -20 $which/out.txt
	echo "-- errors"; tr -d '\r' < $which/nvda.log | grep -aE -A14 "^(ERROR|CRITICAL|WARNING)" | head -120
	echo "-- speech"; grep -a "^Speaking" $which/nvda.log | head -20
	echo "-- head"; head -c 1500 $which/nvda.log
done
normal() { tr -d '\r' < $1/nvda.log | grep -aE "^(ERROR|CRITICAL|WARNING)" | sed -E 's/ \([0-9:.]+\)://' | sort | uniq -c; }
echo "=================== difference in errors, official and new"
diff <(normal official) <(normal new) && echo "same errors"
exit 0
