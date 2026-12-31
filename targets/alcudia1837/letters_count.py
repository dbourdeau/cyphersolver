"""Strict count: every word of letters_reading.md is set against the key's output, letter by letter.
u/v and i/y count as one letter. python letters_count.py   checks the marks, writes letters_words.tsv and prints the totals.
In the reading: {clear text}; [word] = a wrong, missing or hidden letter; [word*] = every letter fits, but one was changed at the photograph
with the expected letter known; [+word] = a word that the writer left out. All three are holes. A word outside the marks must be given whole by the key."""
import re
import unicodedata
from pathlib import Path
import letters_decode as D

H = Path(__file__).resolve().parent


def norm(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if 'a' <= c <= 'z')
    return t.replace('v', 'u').replace('y', 'i')


def words(section):
    """[(word as shown, mark)] of the cipher words; mark '', 'x' or '*'."""
    s = re.sub(r'\{[^}]*\}', ' ', section)
    out = []
    for m in re.finditer(r'\[([^\]]*)\]|([^\W\d_]+)', s):
        if m[2]:
            out.append((m[2], ''))
        elif m[1].startswith('+'):
            out.append((m[1][1:], '+'))
        else:
            out.append((m[1].rstrip('*'), '*' if m[1].endswith('*') else 'x'))
    return out


def align(dec, ws):
    """dec: [(value, corrected?)]; returns for each word (key letters, status '', '*' or 'x')."""
    R = [(c, i) for i, w in enumerate(ws) for c in norm(w)]
    n, m = len(dec), len(R)
    d = [(norm(v) or v) for v, _ in dec]
    INF = 10 ** 9
    prev = list(range(m + 1))
    back = [bytearray(b'\x02' * (m + 1))]
    for i in range(1, n + 1):
        cur, b, x = [i] + [INF] * m, bytearray(m + 1), d[i - 1]
        b[0] = 1
        for j in range(max(1, i - 90), min(m, i + 90) + 1):
            c = prev[j - 1] + (0 if x == R[j - 1][0] else 1.1)
            up, le = prev[j] + 1, cur[j - 1] + 1
            if c <= up and c <= le:
                cur[j], b[j] = c, 0
            elif up <= le:
                cur[j], b[j] = up, 1
            else:
                cur[j], b[j] = le, 2
        prev = cur
        back.append(b)
    i, j = n, m
    got = [['', ''] for _ in ws]

    def worse(k, s):
        if s == 'x' or not got[k][1]:
            got[k][1] = s
    while i or j:
        b = back[i][j]
        if b == 0:
            k = R[j - 1][1]
            got[k][0] = dec[i - 1][0] + got[k][0]
            if d[i - 1] != R[j - 1][0]:
                worse(k, 'x')
            elif dec[i - 1][1]:
                worse(k, '*')
            i, j = i - 1, j - 1
        elif b == 1:                       # a letter of the key's output with no place in the reading
            k = R[min(j, m - 1)][1] if j == m or (j and R[j - 1][1] == R[min(j, m - 1)][1]) else R[j - 1][1] if j else 0
            got[k][0] = dec[i - 1][0] + got[k][0]
            worse(k, 'x')
            i -= 1
        else:
            worse(R[j - 1][1], 'x')
            j -= 1
    return got


def sections():
    t = (H / 'letters_reading.md').read_text(encoding='utf8')
    return {m[1]: s.split('\n\n', 2)[-1] for s in t.split('\n## ')[1:] for m in [re.match(r'No\. (\d+)', s)]}


def status(n, ws):
    dec = [(v, x) for _, _, l in D.letters()[n] for _, v, x in l if v != '?']
    return align(dec, ws)


if __name__ == '__main__':
    out, T, bad = ['letter\tkey_gives\treading\tstatus'], [0, 0, 0], 0
    for n, sec in sections().items():
        ws = words(sec)
        got = iter(status(n, [w for w, k in ws if k != '+']))
        st = [('', '+') if k == '+' else next(got) for _, k in ws]
        c = [0, 0, 0]
        for (w, mk), (k, s) in zip(ws, st):
            if mk != s:
                bad += 1
                print('mark differs', n, w, repr(mk), repr(s), k)
            c[{'': 0, '*': 1, 'x': 2, '+': 2}[mk or s]] += 1
            out.append(f"{n}\t{k}\t{w}\t{mk or s or '='}")
        T = [a + b for a, b in zip(T, c)]
        t = sum(c)
        print(f'no. {n}: {c[0]} of {t} ({c[0] / t:.1%}); with the {c[1]} words that rest on a changed letter {c[0] + c[1]} ({(c[0] + c[1]) / t:.1%}); {c[2]} with a wrong or missing letter or left out by the writer')
    t = sum(T)
    print(f'all: {T[0]} of {t} ({T[0] / t:.1%}); with changed letters {T[0] + T[1]} ({(T[0] + T[1]) / t:.1%}); marks that differ: {bad}')
    (H / 'letters_words.tsv').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
