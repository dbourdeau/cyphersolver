"""Slip on scan 0076 counted with its clear text on scan 0067 (RULE.md). Run: python count_words.py  (writes words.tsv)"""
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


# clear word at the place of each hole, in order (NOTES.md: 12 holes); both copies of the leaf are searched for it
CLEAR = ['milion', 'Suede', 'somme', 'Comte', 'Resident', 'possible', 'secret', "ose", 'rien', 'cette', 'voye', 'Prince']


def leaf(name, start, end):
    t = (T / 'verification/tests-2312' / name).read_text(encoding='utf-8')
    t = t[t.index(start):t.index(end, t.index(start)) + len(end)]
    t = '\n'.join(l for l in t.splitlines() if not l.startswith('#'))
    t = re.sub(r'\[rat:[^\]]*\]|\{ratur[^}]*\}|\{\d+\??\}', '', t)
    return re.findall(r'[^\W\d_]+\??', re.sub(r"[=-]\n", '', t))


A = leaf('clair-T2-A.txt', 'M?: Somberg', 'mais tout'); B = leaf('clair-T2-B.txt', 'M?: Som', 'mais tout')
rows = [r for r in csv.reader(open(T / 'decryption.tsv', encoding='utf-8'), delimiter='\t') if r and r[0] == '0076']
assert len(rows) == 49
n, key, clear, wide, out, pa, pb, k = 49, 0, 0, 0, [], 0, 0, iter(CLEAR)
for i, r in enumerate(rows, 1):
    line, nums, letters, word, state = r[1:6]
    if state == 'certain':
        key += 1; out.append((i, line, nums, letters, word, '', '', 'key')); continue
    c = next(k); hit = []
    for name, toks, pos in (('A', A, pa), ('B', B, pb)):           # in order, after the word before
        j = next((x for x in range(pos, len(toks)) if fold(toks[x]) == fold(c)), None)
        hit.append(j)
    if hit[0] is not None: pa = hit[0] + 1
    if hit[1] is not None: pb = hit[1] + 1
    sure = None not in hit and not A[hit[0]].endswith('?') and not B[hit[1]].endswith('?')
    d = dist(fold(letters), fold(c)); st = 'clear' if sure and d <= 1 else 'hole'
    clear += st == 'clear'; wide += 1
    out.append((i, line, nums, letters, c, d, 'both copies' if sure else 'copies differ or doubt', st))
with open(H / 'words.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('word\tline\tnumbers\tletters_from_key\tword_or_clear\tletters_apart\tleaf\tstate\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in out))
print(f'Slip 0076: {n} words; key alone {key} ({key / n:.3f}); with the leaf {key + clear} ({(key + clear) / n:.3f}); bar {bar(n)}; every leaf word {key + wide}')
print('open:', ', '.join(f'{r[3]} / {r[4]} ({r[5]}; {r[6]})' for r in out if r[7] == 'hole'))
