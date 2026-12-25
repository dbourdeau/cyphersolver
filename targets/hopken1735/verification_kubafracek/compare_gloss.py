"""Compare the blind word reading (reading_blind.txt, hashed first) with the period gloss of the second copies (gloss_twin.txt).
same = the same letters after the folding of score_blind.py (doubled letters, w/v/fw, k/ck, i/j/y, th/t, marks on a, o);
near = spelling or ending differs (difflib ratio of the folded forms at least 0.75, or listed in NEAR below); different = another word;
filled = the blind reading had "?" and the gloss gives the word; - = no gloss over the word. Writes gloss_compare.tsv."""
import pathlib, sys, difflib
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
from score_blind import fold
H = pathlib.Path(__file__).resolve().parent
# judged by hand: the same word in another form, though short or respelt
NEAR = {('Kiajhan', 'Kiaÿan'), ('ei', 'ey'), ('i', 'uti'), ('säja', 'säya')}
# judged by hand: another word although the letters are close
DIFF = {('finnas', 'synas'), ('Nordens', 'Portens'), ('presenter', 'pretexter')}
def f2(w): return fold(w).replace('y', 'i').replace('th', 't').replace('hl', 'l').replace('ii', 'i')
gl = {l.split()[0]: l.split()[1:] for l in (H / 'gloss_twin.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')}
rows = [l.split('\t') for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]]
need = Counter(r[0] for r in rows)
for p in need: assert need[p] == len(gl[p]), (p, need[p], len(gl[p]))
idx = Counter(); out = []; tot = {}
for p, ln, w, gs, fz, cls in rows:
    g = gl[p][idx[p]]; idx[p] += 1
    if g == '-': v = 'no gloss'
    elif '?' in w: v = 'filled'
    elif (w, g) in DIFF: v = 'different'
    elif f2(w) == f2(g): v = 'same'
    elif (w, g) in NEAR or difflib.SequenceMatcher(None, f2(w), f2(g)).ratio() >= .75: v = 'near'
    else: v = 'different'
    out.append((p, ln, w, g, gs, cls, v)); tot.setdefault('A' if p[:2] == '17' else 'B', Counter())[cls, v] += 1
(H / 'gloss_compare.tsv').write_text('page\tline\tblind_word\tperiod_gloss\tgroups\tclass\tverdict\n' + '\n'.join('\t'.join(r) for r in out) + '\n', encoding='utf-8', newline='\n')
V = ['same', 'near', 'different', 'filled', 'no gloss']
tot['both'] = tot['A'] + tot['B']
for k, c in tot.items():
    for cl in ('sure', 'probable', 'unread'): print(k, cl, sum(c[cl, v] for v in V), ', '.join(f'{v} {c[cl, v]}' for v in V if c[cl, v]))
for v in ('different', 'near', 'no gloss'): print(v + ':', '; '.join(f'{r[0]} {r[1]} {r[2]}/{r[3]} ({r[5]})' for r in out if r[6] == v))
