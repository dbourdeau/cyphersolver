"""decode5075.py KEY settled/*.tsv: apply DECODE R5075 (keys/R5075_key.tsv of targets/kirchmann1717) unchanged with its
rule "a number struck through with one line is significant and cancels the one before it" (as verify.py there).
Additions for these pages, fixed before decoding: ~N (a heavy deletion by the clerk) is dropped; {a|b} decodes as ?;
a struck number the key lacks still cancels the one before it and decodes as ?. Writes decode/<page>.txt (kirchmann_fix copy, 20 Dec 2026: output folder fixed to this folder's decode/)."""
import csv, re, sys
from pathlib import Path
def load_key(p):
    plain, struck = {}, {}
    for line in open(p, encoding='utf-8'):
        if line.startswith('#') or line.startswith('number'): continue
        n, form, val = line.rstrip('\n').split('\t')[:3]
        (struck if form == 'struck' else plain)[int(n)] = val
    return plain, struck
def dec(toks, plain, struck):
    out = []
    for t in toks:
        if t.startswith('~'): continue
        if t.startswith('{'): out.append('?'); continue
        s = t.startswith('x'); n = int(t[1:] if s else t)
        if s:
            if out: out.pop()
            out.append(struck.get(n, '?'))
        else: out.append(plain.get(n, '?'))
    return out
if __name__ == '__main__':
    plain, struck = load_key(sys.argv[1]); H = Path(__file__).resolve().parent.parent / 'decode'; H.mkdir(parents=True, exist_ok=True)   # kirchmann_fix copy: writes decode/ of this folder
    for f in sys.argv[2:]:
        p = Path(f).name[:5]; lines = []
        for r in csv.DictReader(open(f), delimiter='\t'):
            toks = re.findall(r'\{[^}]*\}|\S+', r['numbers'])
            out = dec(toks, plain, struck)
            s = ''.join(x if len(x) <= 2 and not x.startswith('[') else ' ' + x + ' ' for x in out)
            lines.append('%s\t%s\t%s' % (r['run_no'], r['anchor_words'], re.sub(' +', ' ', s).strip()))
        (H/(p+'.txt')).write_text('\n'.join(lines) + '\n'); print(p, 'ok')
