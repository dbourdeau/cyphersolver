# word list helper: prints each record's decoded cipher words with unit counts (for judging S/E/N by eye). python3 -I wl.py KEY TRANS...
import sys,importlib.util,collections
spec=importlib.util.spec_from_file_location('d','decode_v1.1.py'); d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
J=collections.OrderedDict()
for f in sys.argv[2:]:
    for h,u in d.parse(f):
        J.setdefault(h[1:].split()[0],[]).extend([x for x in d.words(u) if x[0]=='w'])
for r,ws in J.items():
    print(r, ' | '.join('%s(%d)'%(d.dec(x[1]),len(x[1])) for x in ws))
