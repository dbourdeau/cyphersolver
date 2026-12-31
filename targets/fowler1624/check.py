"""Applies key.json to transcription.txt, compares with decryption.txt and counts the words of reading.md.
python check.py [--write]"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))


def units(word):
    """[(sign, value)] of one cipher word, read from left to right; value None = no value."""
    s, out = word.split('.'), []
    for i, t in enumerate(s):
        b, _, p = t.partition(':')
        v = K['letters'].get(b)
        if b == 'V' and i == 0 and (p or s[1][0] in 'AH'):   # vav is w at the start before a vowel or h, else u
            v = 'w'
        if b == 'Y' and p:                                   # a yod with a point only carries the vowel
            v = ''
        if b == 'Y' and i == len(s) - 1 and i and s[i - 1][0] == 'A' and not p:
            v = 'y'
        if b == 'A' and p:                                   # so does an alef
            v = ''
        out.append((t, None if v is None else v + (K['points'][p] if p else '')))
    return out


def words(s):
    return re.sub(r'\{[^}]*\}', ' ', s).split()


def decode(s, n):
    return ' '.join(x if x[0] == '{' else ''.join(f'<{t}>' if v is None else v for t, v in units(x))
                    for x in re.findall(r'\{[^}]*\}|[^\s{}]+', s))


def rows(name):
    return [l.split('\t') for l in (H / name).read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']


def run():
    return [(a, decode(b, a)) for a, b in rows('transcription.txt')]


def readings():
    t = (H / 'reading.md').read_text(encoding='utf-8')
    return {m[1]: m[2].strip() for m in re.finditer(r'^## .*?<!-- (\S+) -->\n+(.*?)(?=^## |\Z)', t, re.M | re.S)}


def count(text):
    """(exact, all) cipher words: {clear} words and (completions) are left out, a word with a square bracket is a hole."""
    t = re.sub(r'\([^)]*\)', '', re.sub(r'\{[^}]*\}', '', text))
    w = [x for x in re.split(r'[\s—–-]+', t) if re.search(r'[^\W_]|\[', x)]
    return sum('[' not in x and ']' not in x for x in w), len(w)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    out = '# Straight output of key.json over transcription.txt, nothing corrected. {} = in clear.\n' + ''.join(f'{a}\t{b}\n' for a, b in run())
    f = H / 'decryption.txt'
    if '--write' in sys.argv:
        f.write_text(out, encoding='utf-8', newline='\n')
    print(out + 'decryption.txt', 'agrees' if f.read_text(encoding='utf-8') == out else 'DIFFERS')
    c = {a: count(t) for a, t in readings().items()}
    for a, (x, n) in c.items():
        print(f'{a}: {x} of {n} cipher words')
    print(f'together: {sum(x for x, n in c.values())} of {sum(n for x, n in c.values())}')
