"""Round 37 (10 Dec 2026, issue #1312 close-out item N30): decode the bare page R0003581_00171 (transcribed here before any
decoding, transcription_00171.tsv) once with the 5 Dec 2026 key frozen (contributor_kvant/nyckel_full.tsv, commit
3b364f57a5e; Zenodo 10.5281/zenodo.24869542). Unvalued groups in [brackets], clear words in angle brackets. Shuffle control
as in replay/replay_00170.py: the key's values permuted among its codes 1000 times (seed 1), each decode scored with the
sv-modern letters model. Writes decode_00171.txt next to this script.
Run from the repository root:  python -I targets/hopken1735/r37_2026-12-10/decode_00171.py"""
import re, random, statistics, sys, pathlib
sys.path.insert(0, '.')
from lang import lm
H = pathlib.Path('targets/hopken1735')
key = {}
for l in list(open(H / 'contributor_kvant/nyckel_full.tsv', encoding='utf-8'))[1:]:
    p = l.rstrip('\n').split('\t')
    if len(p) > 1 and p[1]: key[p[0]] = p[1]
rows, G = [], []
for l in open(pathlib.Path(__file__).resolve().parent / 'transcription_00171.tsv', encoding='utf-8'):
    if l.startswith('#') or l.startswith('page\t'): continue
    page, lid, text = l.rstrip('\n').split('\t')
    out = []
    for piece in re.split(r'(\[PLAIN:[^\]]*\])', text):
        if piece.startswith('[PLAIN:'): out.append('<' + piece[7:-1].strip() + '>'); continue
        for t in piece.split():
            g = t.rstrip('?')
            if re.fullmatch(r'[12]\d{3}', g):
                G.append(g); out.append(key.get(g, '[%s]' % g))
    rows.append('%s %s  %s' % (page, lid, ' '.join(out)))
cov = sum(g in key for g in G)
m = lm.load('sv-modern')
score = lambda k: m.per_char(''.join(k.get(g, '') for g in G))
real = score(key)
codes, vals = list(key), list(key.values()); rnd = random.Random(1); sh = []
for _ in range(1000):
    rnd.shuffle(vals); sh.append(score(dict(zip(codes, vals))))
mu, sd = statistics.mean(sh), statistics.pstdev(sh)
head = ('groups %d; with a value in the frozen 5 Dec key %d (%.1f%%); unvalued: %s\n'
        'sv-modern per char: real %.3f, shuffles mean %.3f sd %.3f max %.3f; z = %+.2f; real beats %d of 1000\n'
        % (len(G), cov, 100 * cov / len(G), ' '.join(sorted({g for g in G if g not in key})), real, mu, sd, max(sh), (real - mu) / sd, sum(real > s for s in sh)))
print(head)
open(pathlib.Path(__file__).resolve().parent / 'decode_00171.txt', 'w', encoding='utf-8').write(
    '# R0003581_00171 decoded once with the frozen 5 Dec key (decode_00171.py, 10 Dec 2026).\n# ' + head.replace('\n', '\n# ').rstrip('# ') + '\n' + '\n'.join(rows) + '\n')
print('\n'.join(rows))
