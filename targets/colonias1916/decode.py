"""Apply the key to the transcriptions.   python decode.py          write decryptions/
                                          python decode.py --check  compare the files
Rule (Jacob Houtrouw, issue #3757): the figures before the last two are the label of a page, the last two the line. After
July 1916 the line is turned round: take it from 99 and swap the two figures (36234: 99 - 34 = 65, line 56). 11664 has the
old labels and the plain line. Nothing is corrected: a group prints the word on its line, or [?group] when it is open.
The 32 telegrams of issue #3757 are read with key.tsv, open groups in key_open.tsv. The 59 of issue #4577 (telegrams_59.tsv)
are read with key_extended.tsv: ⟦word⟧; a value of key_one_telegram.tsv prints as ⟦?word⟧ and is a hole (not proved by a second telegram)."""
import sys, re
from pathlib import Path
H = Path(__file__).resolve().parent
def table(name):
    new, old = {}, {}
    for l in (H / name).read_text(encoding='utf-8').splitlines():
        if l.startswith(('#', 'labels')): continue
        n, o, line, word = l.split('\t')[:4]
        for a in n.split('/'): new[a, line] = word
        for a in o.split('/'): old[a, line] = word
    return new, old
turn = lambda g: ('%02d' % (99 - int(g[-2:])))[::-1]
KEY, EXT, ONE = table('key.tsv'), table('key_extended.tsv'), table('key_one_telegram.tsv')
OPEN = {tuple(l.split('\t')) for l in (H / 'key_open.tsv').read_text(encoding='utf-8').splitlines()[1:]}
MORE = {l.split('\t')[0]: l.split('\t')[3:5] for l in (H / 'telegrams_59.tsv').read_text(encoding='utf-8').splitlines()[2:]}
bad = total = done = 0
for f in sorted((H / 'transcriptions').glob('*.txt')):
    body = '\n'.join(l for l in f.read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    n = [0, 0]
    def sub(m):
        g = m[0]
        if f.stem in MORE:
            style, figures = MORE[f.stem]
            if g in figures.split(): return g                 # a number sent as such
            i, at = style == 'old', (g[:-2], turn(g) if style == 'new' else g[-2:])
            n[0] += 1
            if at in EXT[i]: n[1] += 1; return '⟦%s⟧' % EXT[i][at]
            return '⟦?%s⟧' % ONE[i][at] if at in ONE[i] else '[?%s]' % g
        if (f.stem, g) in OPEN: n[0] += 1; return '[?%s]' % g
        w = KEY[1].get((g[:-2], g[-2:])) if f.stem == '11664' else KEY[0].get((g[:-2], turn(g)))
        if not w: return g                                 # figures in clear
        n[0] += 1; n[1] += 1; return '⟦%s⟧' % w
    if f.stem in MORE:
        head = '# key_extended.tsv and key_one_telegram.tsv applied by decode.py to transcriptions/%s. ⟦word⟧ = sure; ⟦?word⟧ = not proved by a second telegram, a hole; [?group] = open.\n' % f.name
        body = re.sub(r'\?\[[^\]]*\]', '?', body)          # the first reading of a doubtful sign
    else: head = '# key.tsv applied by decode.py to transcriptions/%s. ⟦word of the key⟧; [?group] = open.\n' % f.name
    out = head + re.sub(r'(?<![\d$])\d{4,5}(?!\d)', sub, body) + '\n'
    p = H / 'decryptions' / f.name
    if '--check' in sys.argv: bad += not p.exists() or p.read_text(encoding='utf-8') != out
    else: p.parent.mkdir(exist_ok=True); p.write_text(out, encoding='utf-8', newline='\n')
    total += n[0]; done += n[1]; print(f.stem, '%d of %d groups have a sure word' % (n[1], n[0]))
print('total %d of %d; files that differ: %d' % (done, total, bad)); sys.exit(bool(bad))
