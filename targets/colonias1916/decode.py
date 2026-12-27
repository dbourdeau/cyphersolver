"""Apply key.tsv to the transcriptions.   python decode.py          write decryptions/
                                        python decode.py --check  compare the files
Rule (Jacob Houtrouw, issue #3757): the figures before the last two are the label of a page, the last two the line. After
July 1916 the line is turned round: take it from 99 and swap the two figures (36234: 99 - 34 = 65, line 56). 11664 has the
old labels and the plain line. Nothing is corrected: a group prints the word on its line, or [?group] when it is open."""
import sys, re
from pathlib import Path
H = Path(__file__).resolve().parent
NEW, OLD = {}, {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith(('#', 'labels')): continue
    new, old, line, word, src = l.split('\t')
    for a in new.split('/'): NEW[a, line] = word
    for a in old.split('/'): OLD[a, line] = word
OPEN = {tuple(l.split('\t')) for l in (H / 'key_open.tsv').read_text(encoding='utf-8').splitlines()[1:]}
bad = total = done = 0
for f in sorted((H / 'transcriptions').glob('*.txt')):
    body = '\n'.join(l for l in f.read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    n = [0, 0]
    def sub(m):
        g = m[0]
        if (f.stem, g) in OPEN: n[0] += 1; return '[?%s]' % g
        w = OLD.get((g[:-2], g[-2:])) if f.stem == '11664' else NEW.get((g[:-2], ('%02d' % (99 - int(g[-2:])))[::-1]))
        if not w: return g                                 # figures in clear
        n[0] += 1; n[1] += 1; return '⟦%s⟧' % w
    out = '# key.tsv applied by decode.py to transcriptions/%s. ⟦word of the key⟧; [?group] = open.\n' % f.name + re.sub(r'(?<![\d$])\d{4,5}(?!\d)', sub, body) + '\n'
    p = H / 'decryptions' / f.name
    if '--check' in sys.argv: bad += p.read_text(encoding='utf-8') != out
    else: p.parent.mkdir(exist_ok=True); p.write_text(out, encoding='utf-8', newline='\n')
    total += n[0]; done += n[1]; print(f.stem, '%d of %d groups have a word' % (n[1], n[0]))
print('total %d of %d; files that differ: %d' % (done, total, bad)); sys.exit(bool(bad))
