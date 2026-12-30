# Temporary: reports when the startup dialog is shown, and can force the bad moment.
import time, ctypes, os, traceback, threading
from ctypes import wintypes
import globalPluginHandler, audioDucking, nvwave, gui, wx
from logHandler import log
MODE = os.environ.get("ESRDIAG", "natural")
u = ctypes.windll.user32
def foreign(sec):
	# What COM does while it waits in a single threaded apartment.
	m = wintypes.MSG(); e = time.time() + sec
	while time.time() < e:
		while u.PeekMessageW(ctypes.byref(m), None, 0, 0, 1):
			u.TranslateMessage(ctypes.byref(m)); u.DispatchMessageW(ctypes.byref(m))
		time.sleep(.01)
def stackNames():
	return [f[2] for f in traceback.extract_stack()]
_ask = gui.askContinueRunningESR if hasattr(gui, "askContinueRunningESR") else None
if _ask:
	def ask(cb):
		log.info("DIAG dialog requested, stack: %s" % " > ".join(stackNames()))
		r = _ask(cb)
		log.info("DIAG askContinueRunningESR returned")
		return r
	gui.askContinueRunningESR = ask
_set = audioDucking._setDuckingState
def setDucking(switch):
	log.info("DIAG _setDuckingState(%s) start, thread %s" % (switch, threading.currentThread().name))
	try:
		if MODE == "ducking" and threading.currentThread().name == "MainThread":
			with audioDucking._duckingRefCountLock:
				foreign(1)
				return _set(switch)
		return _set(switch)
	finally:
		log.info("DIAG _setDuckingState end")
audioDucking._setDuckingState = setDucking
def lock():
	log.info("DIAG lock start")
	with nvwave.WavePlayer._global_waveout_lock:
		foreign(1)
	log.info("DIAG lock end")
class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	def __init__(self):
		super(GlobalPlugin, self).__init__()
		log.info("DIAG mode %s, ducking supported %s" % (MODE, audioDucking.isAudioDuckingSupported()))
		if MODE == "lock": wx.CallAfter(lock)
