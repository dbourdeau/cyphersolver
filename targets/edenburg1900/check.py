"""Applies key.json to transcription.txt, compares with decryption.txt and counts the words of reading.md.
python check.py [--write]"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))
M = K['map']


def cap(v, c):
    return v.upper() if c.isupper() else v


def letters(s):                                              # one sign, one letter; a sign without a value stays
    return ''.join(cap(M.get(c.lower(), c), c) for c in s.replace('~', ''))


def folded(s):                                               # vowels first, then words from both ends in turn
    w = [letters(x) if re.search(r'[^\W\d_]', x) else x for x in s.split()]
    out = []
    while w:
        out.append(w.pop(0))
        if w:
            out.append(w.pop())
    return ' ' + ' '.join(out) + ' '


def numbers(s):                                              # numbers joined by K['join'] make one word
    j = re.escape(K['join'])
    s = re.sub(rf'(?<=\w)\s*[{j}]+\s*(?=\w)', '\x01', s).replace('~', '\x01')
    return re.sub(r'\d+', lambda m: M.get(m[0], m[0]), s).replace('\x01', '')


def spaced(s):                                               # ~ = a space inside a number; | = two numbers set as one
    s = s.replace('~', '').replace('|', ' ')
    return re.sub(r'(?:\d+|\+)(?:[ ,]+(?:\d+|\+))*',
                  lambda m: ''.join(M.get(x, x) for x in re.findall(r'\d+|\+', m[0])), s)


def split(d):                                                # digits set without a break: 10 to 24 first
    out = []
    while d:
        two = d[:2]
        n = 2 if len(two) == 2 and 10 <= int(two) <= 24 and d[2:3] != '0' else 1
        out.append(d[:n])
        d = d[n:]
    return out


def runs(s):
    s = re.sub(r'(?<=\d)[,.]\s*(?=\d)', '|', s).replace('~', '|')      # a stop or comma only divides the numbers
    return re.sub(r'\d+(?:\|\d+)*', lambda m: ''.join(M.get(x, x) for d in m[0].split('|') for x in split(d)), s)


def decode(s):
    f = {'letters': letters, 'folded': folded, 'numbers': numbers, 'spaced': spaced, 'runs': runs}[K['kind']]
    out = ''.join(p if p[:1] == '{' else f(p) for p in re.split(r'(\{[^}]*\})', s))      # {clear words} stay
    return re.sub(' +', ' ', out).strip()


def rows(name):
    return [l.split('\t') for l in (H / name).read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']


def run():
    return [(a, decode(b)) for a, b in rows('transcription.txt')]


def readings():
    t = (H / 'reading.md').read_text(encoding='utf-8')
    return {m[1]: m[2].strip() for m in re.finditer(r'^## .*?<!-- (\S+) -->\n+(.*?)(?=^## |\Z)', t, re.M | re.S)}


def count(text):
    """(exact, all) cipher words: {clear} words and (completions) are left out, a word with a square bracket is a hole."""
    t = re.sub(r'\([^)]*\)', '', re.sub(r'\{[^}]*\}', ' ', text))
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
