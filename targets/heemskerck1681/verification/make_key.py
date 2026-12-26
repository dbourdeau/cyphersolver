"""Frozen key = the tables of research/hunt_2026-12-23/nordic2/heemskerck1681_key.py (D. Bourdeau's repository, commit 55e3c6cb2da), unchanged."""
import importlib.util,sys
s=importlib.util.spec_from_file_location("k",sys.argv[1]);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
print("group\tvalue\tkind\tsource")
for n in sorted(m.K): print(f"{n}\t{m.K[n]}\tletter\tblocks, glosses of inv. 397 scans 82 and 85")
for n in sorted(m.ADD): print(f"{n}\t{m.ADD[n]}\tletter\tletter of 24 July 1681, scan 88")
for n in sorted(m.W): print(f"{n}\t{m.W[n]}\tword\tglosses of inv. 397 scans 82 and 85")
for d,w in ((m.P,"glosses of inv. 397 scans 82 and 85"),(m.P2,"letter of 24 July 1681, scan 88")):
    for c in sorted(d,key=lambda c:(c[0],int(c[1:]))): print(f"{c}\t{d[c]}\tword\t{w}")
