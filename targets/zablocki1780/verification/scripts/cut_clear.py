#!/usr/bin/env python3
"""cut_clear.py v1.0 (4 Dec 2026, key v7 build). Keep only the numbered despatch of a blind clear copy.
Mechanical: no word is changed. Rule, fixed before any alignment was run:
  - '#' lines are kept as comments.
  - A '# PART' line marked '(not transcribed)' changes nothing.
  - Any other '# PART' line: if no labelled text line has been kept yet, it opens the numbered despatch (kept);
    otherwise it starts a second item (another letter of the same date, an annexe, a numeral passage, a note),
    and every labelled line from there to the end of the file is cut.
Run: python3 -I cut_clear.py <CLEAR_No<N>.txt> <out file>   (prints: kept / cut labelled lines and the PART line that cut)
"""
import sys
src, out = sys.argv[1:3]
keep = True; kept = 0; cut = 0; why = ''
lines = []
for l in open(src, encoding='utf-8'):
    if l.startswith('# PART') and '(not transcribed)' not in l:
        if kept and keep:
            keep = False; why = l.strip()[:90]
            lines.append('# CUT by cut_clear.py v1.0 from here: second item, not the numbered despatch\n')
    if l.startswith('#') or not l.strip():
        lines.append(l); continue
    if keep:
        lines.append(l); kept += 1
    else:
        cut += 1
open(out, 'w', encoding='utf-8').write(''.join(lines))
print('%s\tkept %d\tcut %d\t%s' % (src.rsplit('/', 1)[-1], kept, cut, why))
