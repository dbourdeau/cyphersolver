"""Applies key.json to transcription.txt, compares with decryption.txt and counts the words of reading.md.
python check.py [--write]"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))


def number(t, n):
    """The number in the table of doc f885; the columns of doc f886 stand in another order."""
    return t[0] + K['columns'].get(n, '1234567')[int(t[1]) - 1]


def decode(s, n):
    out = ''
    for t in s.split():
        c = number(t, n)
        out += K['map'].get(c, f' {c} ')
    return re.sub(' +', ' ', out).strip()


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
