"""Compare each arm's decipherment with the known reading.  python score_decipher.py   -> decipher_scores.tsv

Share of the known reading's letters that the recovered text has in the right place (edit-distance alignment over the
twelve lines). Spelling is levelled: no accents, j=i=y, u=v, ss/ll etc. kept. Bracketed text is unread and counts as missing.
"""
import json, re, unicodedata
from pathlib import Path
H = Path(__file__).parent; T = H.parents[2] / 'targets'
def norm(s):
    s = re.sub(r'\[[^\]]*\]|<[^>]*>|_', ' ', s); s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub('[^a-z]', '', s).replace('j', 'i').replace('y', 'i').replace('v', 'u')
def lasry(p): return [norm(l) for l in open(T / p, encoding='utf-8').read().split('\n')[1:13]]
def matched(ref, hyp, free=False):
    """(letters of ref matched, letters of hyp not in ref, letters of ref compared)."""
    n, m = len(ref), len(hyp); prev = [(j, 0) for j in range(m + 1)]; rows = [prev[m]]
    for i in range(1, n + 1):
        cur = [(i, 0)]
        for j in range(1, m + 1):
            e = ref[i-1] == hyp[j-1]
            cur.append(min((prev[j-1][0] + (not e), prev[j-1][1] - e), (prev[j][0] + 1, prev[j][1]), (cur[j-1][0] + 1, cur[j-1][1])))
        prev = cur; rows.append(cur[m])
    k = min(range(n + 1), key=lambda i: rows[i]) if free else n
    return -rows[k][1], m + rows[k][1], k
R = {'saintluc': lasry('saintluc1586/lasry2022/ctts/decryption/f43a.txt'), 'esp318': lasry('esp318no95/lasry2021/ctts/decryption/f122a.txt'),
     'sabran': lasry('sabran1633/lasry2022/ctts/decryption/a2.txt')}
v = [l for l in open(T / 'visconti1529/fr3045_f28_tokens.txt', encoding='utf-8') if re.match(r'L(0\d|1[012]) ', l)]
R['visconti'] = [norm(''.join(t.rsplit('=', 1)[1] for t in l.split()[1:] if '=' in t)) for l in v]
t = open(T / 'mercoeur1587/f78_reading.txt', encoding='utf-8').read().split('\n\n', 1)[1]
t = re.sub(r'\[[^\]]*\]|\(\?\)', ' ', t)
R['mercoeur'] = [norm(''.join(w + ' ' for w in re.split(r"[\s']+", t) if len(w.strip('.,;:')) and w.upper() == w))]
out = ['document\tarm\tletters_right_pct\textra_letters\tof\tlines7_12_pct']
for d in ('saintluc', 'esp318', 'sabran', 'mercoeur', 'visconti'):
    for a in ('A', 'B', 'B2', 'C', 'D'):
        f = H / 'decipher' / f'{d}_{a}.json'
        if not f.exists(): continue
        L = [norm(x) for x in json.load(open(f, encoding='utf-8'))['plaintext']]
        g, x, n = matched(''.join(R[d]), ''.join(L), d == 'mercoeur'); late = ''
        if d != 'mercoeur': p = matched(''.join(R[d][6:]), ''.join(L[6:])); late = f'{100 * p[0] / p[2]:.1f}'
        out.append(f'{d}\t{a}\t{100 * g / n:.1f}\t{x}\t{n}\t{late}')
(H / 'decipher_scores.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n'); print('\n'.join(out))
