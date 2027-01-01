"""Adapter for docs/_replay.py: 25 February 1755, pages 1 to 7. key.tsv applied to the numbers of transcription.tsv, against reading.md.
A number has several forms (faire / fait): the form that fits the reading best is taken. [word?] and [word] in reading.md are marks."""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1] / 'docs'))
from _replay import fold, parse_reading
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.tsv', 'reading': 'reading.md'}
KEY = {r[0]: r for r in (l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#')}


def reading():
    out = {}
    for b in re.split(r'\n(?=## )', (H / 'reading.md').read_text(encoding='utf-8'))[1:]:
        out[re.search(r'<!-- (\S+) -->', b)[1]] = re.sub(r'\?\]', ']', b.split('-->')[1])
    return out


def choose(units, text):
    """the forms that leave the fewest letters over (dynamic programming over the letters of the reading)"""
    s = parse_reading(text)[0]; n = len(s); cost = [float(j) for j in range(n + 1)]; back = []
    for num, forms in units:
        new = [c + 1.3 for c in cost]; bk = [(j, forms[0]) for j in range(n + 1)]
        for f in forms:
            g = fold(f)
            for j in range(n + 1) if g else ():
                k = 0
                while k < len(g) and j + k < n and s[j + k] == g[k]: k += 1
                c = cost[j] + len(g) - k
                if c < new[j + k] - 1e-9: new[j + k], bk[j + k] = c, (j, f)
        for j in range(1, n + 1):
            if new[j - 1] + 1 < new[j]: new[j], bk[j] = new[j - 1] + 1, ('s', j - 1)
        cost = new; back.append(bk)
    j, out = n, []
    for bk in reversed(back):
        while bk[j][0] == 's': j = bk[j][1]
        out.append(bk[j][1]); j = bk[j][0]
    return out[::-1]


def mechanical():
    R, out = reading(), []
    rows = list(csv.DictReader((H / 'transcription.tsv').read_text(encoding='utf-8').splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
    for p in range(1, 8):
        N = [r['number'] for r in rows if r['letter'].startswith('25 Feb') and r['page'] == str(p)]
        # fillers, and numbers without a value in the key (their places are holes in the reading), are left out
        u = [(n, [x.strip() for x in KEY[n][1].split('/')]) for n in N if n in KEY and KEY[n][1].strip() and 'iller' not in KEY[n][2]]
        out.append((f'p{p}', [list(zip([n for n, _ in u], choose(u, R[f'p{p}'])))]))
    return out
