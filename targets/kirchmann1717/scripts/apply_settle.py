"""apply_settle.py TRANSCRIPTION_DIR SETTLE_TSV PAGE...: write <page>_final.tsv = <page>_settled.tsv with the settled groups replaced."""
import csv, sys
from pathlib import Path
tdir, sfile, pages = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
S = {}
for r in csv.DictReader((l for l in open(sfile, encoding='utf-8') if not l.startswith('#')), delimiter='\t'):
    S[(r['page'], r['run'], int(r['group']))] = (r['was'], r['now'])
for p in pages:
    lines = open(tdir / f'{p}_settled.tsv', encoding='utf-8').read().split('\n'); out = []; hdr = None
    for l in lines:
        if not l or l.startswith('#'): out.append(l); continue
        f = l.split('\t')
        if hdr is None: hdr = f; out.append(l); continue
        rn = f[hdr.index('run_no')]; toks = f[hdr.index('numbers')].split()
        for i in range(len(toks)):
            if (p, rn, i) in S:
                was, now = S[(p, rn, i)]
                assert toks[i] == was, (p, rn, i, toks[i], was); toks[i] = now
        f[hdr.index('numbers')] = ' '.join(toks); out.append('\t'.join(f))
    (tdir / f'{p}_final.tsv').write_text('# settled file with the groups of ' + Path(sfile).name + ' applied\n' + '\n'.join(out), encoding='utf-8')
    print(p, 'final written')
