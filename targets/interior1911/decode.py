"""Apply key.tsv to the transcriptions.   python decode.py          write decryptions/
                                        python decode.py --check  test the rule on every row of key.tsv and compare the files
Rule (Jacob Houtrouw, issue #3695), page and line in the Diccionario Cryptographico (Lisbon, 1890):
line = d4 d1; page number = d5 d3 d2 (a four-digit group has no d3: line = d4 d1, page number = d5 d2). Page numbers 80 to 119 are printed pages 1 to 40 (number - 79); above, odd numbers only: printed page = (number - 249) / 2. For places the telegrams from Vila Real and Chaves add 2 to the printed page (the two divider leaves were not numbered); Viana do Castelo does not.
Nothing is corrected: a group prints the entry on its line, or [?group] when it is open."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent


def rule(g, doc):
    n, line = (int(g[4] + g[2] + g[1]), int(g[3] + g[0])) if len(g) == 5 else (int(g[3] + g[1]), int(g[2] + g[0]))
    page = n - 79 if n <= 119 else (n - 249) / 2
    if page > 214 and doc != '56799': page += 2
    return page, line


KEY, OPEN = {}, set()
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith(('#', 'group')): continue
    g, page, line, entry, docs, note = l.split('\t')
    if page == '-':
        (KEY.__setitem__(g, entry) if entry != '?' else OPEN.add(g)); continue
    KEY[g] = entry
    for d in docs.split(): assert rule(g, d) == (int(page), int(line)), (g, d)
bad = total = done = 0
for f in sorted((H / 'transcriptions').glob('*.txt')):
    body = '\n'.join(l for l in f.read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    body = re.sub(r' ?\{[^}\d]*\}', '', body)          # words written over the groups at the time: not used
    n = [0, 0]
    def sub(m):
        g = m[0]
        if g in KEY: n[0] += 1; n[1] += 1; return '⟦%s⟧' % KEY[g]
        if g in OPEN: n[0] += 1; return '[?%s]' % g
        return g                                       # telegram numbers, years and sums in plain figures
    out = '# key.tsv applied by decode.py to transcriptions/%s. ⟦entry of the book⟧; [?group] = open.\n' % f.name + re.sub(r'(?<![\w?])[\d?]{4,6}(?![\w?])', sub, body) + '\n'
    p = H / 'decryptions' / f.name
    if '--check' in sys.argv: bad += p.read_text(encoding='utf-8') != out
    else: p.parent.mkdir(exist_ok=True); p.write_text(out, encoding='utf-8', newline='\n')
    total += n[0]; done += n[1]; print(f.stem, '%d of %d groups have an entry' % (n[1], n[0]))
print('total %d of %d; files that differ: %d' % (done, total, bad)); sys.exit(bool(bad))
