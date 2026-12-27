"""Apply key.tsv to the transcriptions.   python decode.py          write decryptions/
                                        python decode.py --check  test the rule on every row of key.tsv and compare the files
Diccionario Cryptographico (Lisbon, 1890), printed page and line. Rule: the first two figures are the line, turned round. Take 11 from the rest and turn it round: that is the printed page. 28482: 28 → line 82; 482 - 11 = 471 → page 174, *Queixar*.
Nothing is corrected: a group prints the entry on its line as sent, or [?group] when it has none."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent


def rule(g, doc):
    rev = lambda s: int(s[::-1])
    return rev(str(int(g[2:]) - 11).zfill(len(g) - 2)), rev(g[:2])


KEY = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith(('#', 'group')): continue
    g, page, line, entry, docs, note = l.split('\t')
    KEY[g] = entry
    if page == '-': continue
    for d in docs.split(): assert rule(g, d) == (int(page), int(line)), (g, d)
bad = 0
for f in sorted((H / 'transcriptions').glob('*.txt')):
    body = '\n'.join(l for l in f.read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    n = [0, 0]
    def sub(m):
        g = m[0]
        if g not in KEY: return g                      # figures in clear
        n[0] += 1; n[1] += KEY[g] != '?'
        return '⟦%s⟧' % KEY[g] if KEY[g] != '?' else '[?%s]' % g
    out = '# key.tsv applied by decode.py to transcriptions/%s. ⟦entry of the book⟧; [?group] = no entry as sent.\n' % f.name + re.sub(r'(?<!\d)\d{4,5}(?!\d)', sub, body) + '\n'
    p = H / 'decryptions' / f.name
    if '--check' in sys.argv: bad += p.read_text(encoding='utf-8') != out
    else: p.parent.mkdir(exist_ok=True); p.write_text(out, encoding='utf-8', newline='\n')
    print(f.stem, '%d of %d groups have an entry' % (n[1], n[0]))
print('files that differ: %d' % bad); sys.exit(bool(bad))
