"""Compare the decryption of Prideaux's two passages with the marginal decipherment, word by word.
Letters only, j->i, v->u, '&' kept as the sign '&' (the cipher has a sign for it). Alignment by difflib on letters.
A gloss word is 'same' when every one of its letters is matched to the same decoded letter with nothing inserted.
Writes gloss_compare_prideaux_1759-06-08.tsv and prints counts.  Run: python -I targets/amherst1759/scripts/compare_gloss.py"""
import re, difflib
from pathlib import Path
T = Path(__file__).resolve().parent.parent
dec = {}
for line in (T / 'decryption_prideaux_1759-06-08.txt').read_text().splitlines():
    if line.startswith('#'): continue
    lab, text = line.split(': ', 1)
    key = 'passage 1' if 'passage 1' in lab else 'passage 2'
    dec[key] = dec.get(key, '') + text
gl = {}
for line in (T / 'gloss_prideaux_1759-06-08.txt').read_text().splitlines():
    if line.startswith('passage'):
        k, t = line.split(': ', 1); gl[k] = re.sub(r'\[[^\]]*\]', '', t).replace('recom̄end', 'recommend')
rows = ['passage\tgloss_word\tdecoded\tsame']
tot = same = 0
for k in ('passage 1', 'passage 2'):
    words = [re.sub('[^a-z&]', '', w.lower().replace('j', 'i').replace('v', 'u')) for w in gl[k].split()]
    words = [w for w in words if w]
    g = ''.join(words); d = dec[k]
    sm = difflib.SequenceMatcher(None, g, d, autojunk=False)
    m = {}
    for a, b, n in sm.get_matching_blocks():
        for i in range(n): m[a + i] = b + i
    pos = 0
    for w in words:
        idx = list(range(pos, pos + len(w)))
        ok = all(i in m for i in idx) and all(m[idx[j + 1]] == m[idx[j]] + 1 for j in range(len(idx) - 1))
        seg = d[m[idx[0]]:m[idx[-1]] + 1] if idx[0] in m and idx[-1] in m else '?'
        rows.append(f'{k}\t{w}\t{seg}\t{"yes" if ok else "no"}')
        tot += 1; same += ok; pos += len(w)
with open(T / 'gloss_compare_prideaux_1759-06-08.tsv', 'w', newline='\n') as f:
    f.write('\n'.join(rows) + '\n')
print(f'gloss words {tot}, decoded the same {same} ({same/tot:.3f})')
