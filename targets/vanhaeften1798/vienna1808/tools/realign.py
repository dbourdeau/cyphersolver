# Re-runs the stage-one alignment: align.py with seed-stage1.tsv (the seed of the last stage-one round, 125 values with
# weights; 122 of them became key-stage1.tsv) on Nos 13, 55 and 62, then compares the result, row by row (first group,
# groups, words), with the three alignments in this folder (../no13-align.tsv, ../no55-align.tsv, ../no62-align.tsv).
# The K / c flags of those files come from the key classes, not from the aligner, and are not compared.
# Claude Code (Claude Opus 5.5) for Team CIARA, 25 Dec 2026. Run from tools/: python realign.py
import json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'align.json')
    subprocess.run([sys.executable, os.path.join(H, 'align.py'), os.path.join(H, 'seed-stage1.tsv'), out], check=True)
    a = json.load(open(out, encoding='utf-8'))
for name in ('13', '55', '62'):
    got = []
    for e in a[name]:
        if e[0] == 'skip': got.append(('-', '-', e[2]))
        elif e[0] == 'null': got.append((str(e[3]), e[1][0], '-'))
        else: got.append((str(e[3]), ' '.join(e[1]), e[2]))
    have = [tuple(l.rstrip('\n').split('\t')[:3]) for l in open(os.path.join(H, '..', f'no{name}-align.tsv'), encoding='utf-8')
            if not l.startswith('#') and l.strip()]
    diff = sum(x != y for x, y in zip(got, have)) + abs(len(got) - len(have))
    print(f'No {name}: {len(got)} rows from the aligner, {len(have)} in no{name}-align.tsv: ' + ('identical' if not diff else f'{diff} rows differ'))
