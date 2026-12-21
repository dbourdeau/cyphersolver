"""apply_d.py: apply the one place settled after the rule-c freeze (kirchmann_final, 20 Dec 2026, Claude Opus 5.5).

P067, 0061R run 16 group 31, {x211|x214|x219}: settled x219 by a third blind call (likely, within the options) under
the stamped protocol output/kirchmann_final_2026-12-20/PROTOCOL_final.md (FreeTSA 21 Dec 2026 00:18:06 GMT; call frozen
00:25:52 GMT). The frozen transcriptions/0061R_c.tsv is not changed: this writes transcriptions/0061R_d.tsv and
decode/d/0061R.txt (the decode of scripts/work_2026-12-20c/decode5075.py, unchanged). count_reading.py reads _d first.
python3 -I scripts/apply_d.py   (from the target folder)"""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H / 'scripts' / 'work_2026-12-20c'))
import decode5075 as d
SETTLE = [('0061R', '16', 31, '{x211|x214|x219}', 'x219', 'P067: third blind call, likely (kirchmann_final)')]
plain, struck = d.load_key(H / 'keys' / 'R5075_key.tsv')
for page in sorted({s[0] for s in SETTLE}):
    src = H / 'transcriptions' / f'{page}_c.tsv'
    lines = open(src, encoding='utf-8').read().split('\n')
    out = []
    for l in lines:
        f = l.split('\t')
        for p, run, gi, old, new, why in SETTLE:
            if p == page and f[0] == run:
                toks = f[4].split(' ')
                assert toks[gi] == old, (page, run, gi, toks[gi])
                toks[gi] = new; f[4] = ' '.join(toks); l = '\t'.join(f)
        out.append(l)
    (H / 'transcriptions' / f'{page}_d.tsv').write_text('\n'.join(out), encoding='utf-8')
    dd = H / 'decode' / 'd'; dd.mkdir(parents=True, exist_ok=True); res = []
    for r in csv.DictReader((x for x in out if x and not x.startswith('#')), delimiter='\t'):
        toks = re.findall(r'\{[^}]*\}|\S+', r['numbers'])
        s = ''.join(x if len(x) <= 2 and not x.startswith('[') else ' ' + x + ' ' for x in d.dec(toks, plain, struck))
        res.append('%s\t%s\t%s' % (r['run_no'], r['anchor_words'], re.sub(' +', ' ', s).strip()))
    (dd / f'{page}.txt').write_text('\n'.join(res) + '\n')
    print(page, 'written')
