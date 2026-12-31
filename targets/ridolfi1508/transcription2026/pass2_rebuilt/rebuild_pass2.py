#!/usr/bin/env python3
"""Rebuild the second pass of Ridolfi cc. 3r-4r: frozen pass 1 + the listed changes.
Usage: rebuild_pass2.py PASS1.txt CHANGES.tsv OUT.txt"""
import re, sys, csv, hashlib
p1, tsv, out = sys.argv[1:4]
raw = open(p1, 'rb').read()
assert hashlib.sha256(raw).hexdigest() == 'baf74986665ad3d6280ead6dd5591f4247034dd8bc38ebdabfe659e429be5ecb', 'not the frozen pass 1'
ch = {(r['line'], int(r['rank'])): r for r in csv.DictReader(open(tsv, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
body, done = [], 0
for l in raw.decode('utf-8').splitlines():
    if l.startswith('# ') and not re.match(r'# p\d', l):
        continue                      # the header of pass 1 belongs to pass 1
    m = re.match(r'(p\d[ab]?_L\d+): (.*)$', l)
    if m:
        t = m.group(2).split(' ')
        for i in range(len(t)):
            r = ch.get((m.group(1), i + 1))
            if r:
                assert t[i] == r['pass1'], (m.group(1), i + 1, t[i], r['pass1'])
                t[i] = r['pass2']; done += 1
        l = m.group(1) + ': ' + ' '.join(t)
    body.append(l)
assert done == len(ch) == 44
head = """# Ridolfi to Soderini, Blois, 20 Jan 1508 - cc. 3r-4r, second pass, REBUILT on 30 December 2026
# This is not the original file of 25 December 2026 (SHA-256 79ffec15...), which I no longer have.
# It is the frozen first pass (SHA-256 baf74986...) with the 44 changes listed in
# changes_pass1_to_pass2.tsv, applied by rebuild_pass2.py. The positions and values come from
# Mikael Hammarlind's comments of 24 and 25 December 2026 in issue #2922.
# Not blind: et (rectangle) and che (dotted cross). The names of the five [shape:...] labels among
# the 44 are new; the original spelling is not known."""
open(out, 'w', encoding='utf-8', newline='\n').write(head + '\n' + '\n'.join(body).rstrip('\n') + '\n')
print('changes applied:', done)
