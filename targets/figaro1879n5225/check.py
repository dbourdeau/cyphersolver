"""Check for figaro1879n5225: applies key.tsv to transcription.txt, compares with decryption.txt, counts, tests the order of the key.
Usage: python check.py [--write]   (--write rewrites decryption.txt)"""
import re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SWAP = False          # from 17 February 1893 facing pages change places (1893 set only)
TURNED = '1881'       # the notices of 1881 write the word first (one or two figures) and the page last (three figures)
CODE = r'(?<!\d)\d{4,5}(?!\d)'


def key():
    out = {}
    for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        n, w, grade = l.split('\t')[:3]
        out[n] = (w, grade)
    return out


def norm(day, num):
    if SWAP:
        p, w = map(int, num.split(','))
        if day >= '1893-02-17':
            p += -1 if p % 2 else 1
        return f'{p},{w}'
    if day.startswith(TURNED):
        return num[-3:] + num[:-3].zfill(2)
    return num.zfill(5)


def notices():
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            day, text = l.split('\t')
            yield day, text


def codes(text):
    return re.findall(CODE, re.sub(r'\{[^}]*\}', '', text))


def decode(day, text, k):
    def one(m):
        w, g = k.get(norm(day, m[0]), (None, None))
        return f'[{m[0]}]' if w is None else w.upper() + ('(?)' if g == 'doubtful' else '')
    return ''.join(p if p.startswith('{') else re.sub(CODE, one, p) for p in re.split(r'(\{[^}]*\})', text))


def plain(w):
    w = unicodedata.normalize('NFD', w.lower().replace('œ', 'oe'))
    return re.sub('[^a-z]', '', w)


def place(n):
    return tuple(map(int, n.split(','))) if ',' in n else (int(n[:-2]), int(n[-2:]))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    k = key()
    lines = ['# Straight output of key.tsv over transcription.txt. CAPITALS = the word of the key, in its basic form;',
             '# (?) = doubtful value; [number] = no value; small letters and {braces} = printed in clear.']
    tot = [0, 0, 0]
    for day, text in notices():
        c = codes(text)
        g = [k.get(norm(day, x), (None, 'open'))[1] for x in c]
        n = [g.count('sure'), g.count('doubtful'), g.count('open')]
        tot = [a + b for a, b in zip(tot, n)]
        print(f'{day}  {len(c):3} code words: {n[0]} sure, {n[1]} doubtful, {n[2]} open  {n[0] / len(c):.1%}')
        lines.append(f'{day}\t{decode(day, text, k)}')
    print('all:', sum(tot), 'code words:', tot[0], 'sure,', tot[1], 'doubtful,', tot[2], 'open')
    out = '\n'.join(lines) + '\n'
    f = HERE / 'decryption.txt'
    if '--write' in sys.argv:
        f.write_text(out, encoding='utf-8', newline='\n')
    print('decryption.txt', 'agrees' if f.read_text(encoding='utf-8') == out else 'DIFFERS')
    s = sorted((place(n), plain(w)) for n, (w, g) in k.items())
    print('alphabetical order,', len(s), 'words: breaks', [(a, b) for a, b in zip(s, s[1:]) if a[1] > b[1]])
    if SWAP:
        pre = {place(x) for d, t in notices() if d < '1893-02-17' for x in codes(t)}
        post = {place(x) for d, t in notices() if d >= '1893-02-17' for x in codes(t)}
        a = sum((p - 1 if p % 2 else p + 1, w) in pre for p, w in post)
        b = sum((p + 1 if p % 2 else p - 1, w) in pre for p, w in post)
        best = max((sum((p + s, w) in pre for p, w in post), s) for s in range(-30, 31))
        print(f'{len(post)} different numbers after the change; found among the earlier ones: facing pages swapped {a}, '
              f'swapped the other way {b}, best single shift {best[0]} (by {best[1]})')
    turned = sorted({norm(d, x) for d, t in notices() if d.startswith(TURNED) for x in codes(t)})
    other = {norm(d, x) for d, t in notices() if not d.startswith(TURNED) for x in codes(t)}
    base = {n for n in other if k.get(n, ('', ''))[1] == 'sure'}
    hits = [n for n in turned if n in base]
    shift = [sum(f'{(int(n[:3]) - 1 + s) % 716 + 1:03}{n[3:]}' in base for n in turned) for s in range(1, 716)]
    import random
    rng = random.Random(1)
    pages, words = [n[:3] for n in turned], [n[3:] for n in turned]
    shuf = []
    for _ in range(20000):
        rng.shuffle(words)
        shuf.append(sum(p + q in base for p, q in zip(pages, words)))
    straight = sum(x.zfill(5) in base for d, t in notices() if d.startswith(TURNED) for x in set(codes(t)))
    print(f'1881: {len(turned)} different numbers, {len(hits)} are sure words of the other years; pages moved by 1 to 715: '
          f'mean {sum(shift) / 715:.2f}, most {max(shift)}; words shuffled among the pages: mean {sum(shuf) / 20000:.2f}, most {max(shuf)}; read straight: {straight}')
