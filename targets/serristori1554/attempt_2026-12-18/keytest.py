"""Test candidate keys from other targets on c. 1006r: DP alignment of the figures (b and commas removed) with the
interlinear clear text, where a key code may emit its value (letters or a word) if it matches the plaintext there;
unmatched figures cost 1 each, unmatched letters 1 each. Reports letters explained by key codes, per key, and the
same for the reversed figures (control). Usage: keytest.py key.tsv [key.tsv ...]"""
import sys, re

PT = {
    '1006r L01': 'hamandatoilsascaniocheioscrivaaveccetcontuttochesabbi',
    '1006r L02': 'datosecurtanonmancaradiromperlaetservireaveccinquelchelagiudicera',
    '1006r L03': 'asuoservitiosemprecheglisiacomandato',
}
CT = {}
for ln in open('tx1006_nob.txt', encoding='utf-8'):
    k, s = ln.rstrip('\n').split('\t')
    CT[k] = s

ALIAS = {'eccellentia': 'vecc', 'v.ecc.': 'vecc', 'vecc.': 'vecc', 'et': 'et'}

def load(fn):
    key = {}
    for ln in open(fn, encoding='utf-8', errors='replace'):
        if ln.startswith('#') or not ln.strip():
            continue
        p = ln.rstrip('\n').split('\t')
        if len(p) < 2:
            continue
        code, val = p[0].strip(), p[1].strip().lower()
        if not re.fullmatch(r'\d{1,3}', code) or not val:
            continue
        val = ALIAS.get(val, val)
        val = re.sub(r'[^a-z]', '', val)
        if val:
            key.setdefault(code, set()).add(val)
    return key

def score(ct, pt, key):
    n, m = len(ct), len(pt)
    INF = 10 ** 9
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0
    best = 0
    for i in range(n + 1):
        for j in range(m + 1):
            v = D[i][j]
            if v >= INF:
                continue
            if i < n and v + 1 < D[i + 1][j]: D[i + 1][j] = v + 1
            if j < m and v + 1 < D[i][j + 1]: D[i][j + 1] = v + 1
            for L in (1, 2, 3):
                if i + L <= n:
                    for val in key.get(ct[i:i + L], ()):
                        if pt.startswith(val, j):
                            c = v - len(val)
                            if c < D[i + L][j + len(val)]:
                                D[i + L][j + len(val)] = c
    return D[n][m]

for fn in sys.argv[1:]:
    key = load(fn)
    f = sum(score(CT[k], PT[k], key) for k in CT)
    r = sum(score(CT[k][::-1], PT[k], key) for k in CT)
    base = sum(len(CT[k]) + len(PT[k]) for k in CT)
    print(f'{fn:40s} codes {len(key):3d}  cost {f}  reversed {r}  (no key {base})')
