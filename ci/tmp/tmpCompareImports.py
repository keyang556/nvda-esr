import os, sys, pefile
def scan(d):
	res = {}
	for root, _, names in os.walk(d):
		for n in names:
			if n.lower().endswith((".dll", ".exe", ".pyd")):
				p = os.path.join(root, n)
				rel = os.path.relpath(p, d).lower()
				with pefile.PE(p, fast_load=True) as pe:
					h = pe.OPTIONAL_HEADER
					pe.parse_data_directories([pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"], pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_DELAY_IMPORT"]])
					imps = set()
					for a in ("DIRECTORY_ENTRY_IMPORT", "DIRECTORY_ENTRY_DELAY_IMPORT"):
						for e in getattr(pe, a, ()):
							for f in e.imports:
								imps.add(("delay " if "DELAY" in a else "") + e.dll.decode().lower() + "!" + (f.name.decode() if f.name else "#%s" % f.ordinal))
					res[rel] = ((h.MajorSubsystemVersion, h.MinorSubsystemVersion), (h.MajorLinkerVersion, h.MinorLinkerVersion), os.path.getsize(p), imps)
	return res
off, new = scan(sys.argv[1]), scan(sys.argv[2])
allOff = set().union(*(v[3] for v in off.values()))
print("only official:", sorted(set(off) - set(new)))
print("only new:", sorted(set(new) - set(off)))
for f in sorted(new):
	v = new[f]; o = off.get(f)
	extra = sorted(v[3] - (o[3] if o else set()))
	print(f, "subsystem", v[0], o and o[0], "linker", v[1], o and o[1], "size", v[2], o and o[2])
	for e in extra:
		print("    + %s%s" % (e, "" if e in allOff else "   (not imported by any official binary)"))
