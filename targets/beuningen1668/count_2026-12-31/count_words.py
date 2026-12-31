"""Letter of 6 April 1668 counted with the note in the margin (RULE.md). PROVISIONAL. Run: python count_words.py  (writes words.tsv)"""
import csv, pathlib, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
T = H.parent


def fold(s):
    """Case, accents, u/v, i/j/y and doubled letters."""
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i')
    return re.sub(r'(.)\1+', r'\1', s)


def dist(a, b):
    """Letters to put in, leave out or change."""
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1):
            q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]


def bar(n):
    """Words needed: 95 %, or at most 2 holes under 40 words."""
    need = -(-95 * n // 100)
    return min(need, n - 2) if n < 40 else need


CODES = {   # word code -> (note in copy A, note in copy B, left out by the plan of 26 December)
    'w01': ('Heer', 'Heer', True), 'w05': ('de koning', 'de koning', False), 'w09': ('sijn Ed', 'sijn Ed', False),
    'w10': ('resolute(lijck)', 'resolute(lijck)', False), 'w12': ('hij', 'hij', False), 'w15': ('ordres', 'ordres', False),
    'w16': ('hij', 'hij', False), 'w18': ('daer', 'dat', False), 'w21': ('haer Ho: Mo:', 'haer Ho: Mo:', False),
    'w26': ('heer', 'den[?]', False), 'w28': ('van de', 'van de', False), 'w29': ('keijser', 'keijser', False),
    'w33': ('Spanjen', 'Spanjen', False)}
for i, name in enumerate(('margin0406_A.txt', 'margin0406_B.txt')):     # the words above stand in the copies, in this order
    t = (T / name).read_text(encoding='utf-8'); pos = 0
    for v in CODES.values():
        w = v[i].split('(')[0]; pos = t.index(w, pos) + len(w)
rows = [l.split() for l in (T / 'decryption0406.txt').read_text(encoding='utf-8').splitlines() if l.strip()]
n, key, clear, out = len(rows), 0, 0, []
assert n == 36 and {r[0] for r in rows if r[1][0] == '#'} == set(CODES)
for w, letters in rows:
    if w not in CODES: key += 1; out.append((w, letters, '', '', 'key')); continue
    a, b, left = CODES[w]
    st = 'hole' if left or a != b or '?' in a + b else 'clear'
    clear += st == 'clear'; out.append((w, letters, a, b, st))
with open(H / 'words.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('word\tkey_output\tmargin_copy_A\tmargin_copy_B\tstate\n' + ''.join('\t'.join(r) + '\n' for r in out))
print(f'PROVISIONAL. 6 April 1668: {n} words; numbers alone {key} ({key / n:.3f}); with the margin {key + clear} ({(key + clear) / n:.3f}); bar {bar(n)}')
print('open:', '; '.join(f'{r[0]} {r[1]}: {r[2]} / {r[3]}' for r in out if r[4] == 'hole'))
