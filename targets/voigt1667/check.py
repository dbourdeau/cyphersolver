"""Applies key.json to transcription.txt, compares with decryption.txt and counts the words of reading.md.
python check.py [--write]"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))
AZ = 'abcdefghijklmnopqrstuvwxyz'


def cap(v, c):
    return v.upper() if c.isupper() else v


def letters(s, n):
    if K.get('lower'):                                       # signs written with capital letters as labels
        s = s.lower()
    m = {**K['map'], **K.get('changes', {}).get(n, {})}     # values that differ in one notice
    m = {a: b for a, b in m.items() if b}
    u = '|'.join(sorted(map(re.escape, m), key=len, reverse=True))      # longest sign first (ch before c)
    return re.sub(u, lambda x: cap(m[x[0].lower()], x[0]) if len(m[x[0].lower()]) == 1 or x[0].islower()
                  else m[x[0].lower()].capitalize(), s, flags=re.I)


def numbers(s, n):
    j = re.escape(K.get('joins', {}).get(n, K['join']))      # the marks between the numbers of one word
    s = re.sub(rf'(?<=[\w])\s*[{j}]+\s*(?=\w)', '\x01', s).replace('~', '\x01')

    def value(m):
        v = K['map'].get(m[0], m[0])
        return v if len(v) == 1 else f' {v} '                # a word value or an open number stands alone
    return re.sub(' +', ' ', re.sub(r'\d+', value, s).replace('\x01', ''))


def steps(s, n):                                             # the steps start again with each word
    a = K['alphabet']

    def word(m):
        return ''.join(cap(a[(a.index(c.lower()) - K['steps'][i % len(K['steps'])]) % len(a)], c) if c.lower() in a else c
                       for i, c in enumerate(m[0]))
    return re.sub(r'[^\W\d_]+', word, s)


def backwards(s, n):
    def word(m):
        w = m[0].lower()
        u = K['special'].get(w) or re.findall('|'.join(K['units']) + '|.', w)
        out = ''.join(reversed(u))
        assert ''.join(reversed(re.findall('|'.join(K['units']) + '|.', out))) == w, w      # the rule forward
        return out[0].upper() + out[1:] if m[0][0].isupper() else out
    return re.sub(r'[^\W\d_]+(?:’[^\W\d_]+)*', word, s)


def blocks(parts):                                           # one key word for each cipher part
    out, k = [], 0
    for p in parts:
        if p[:1] == '{' or not re.search('[A-Za-z]', p):
            out.append(p)
            continue
        (word, size), i, o = K['blocks'][k], 0, ''
        for c in p:
            if c.isalpha():
                o += cap(AZ[(AZ.index(c.lower()) - AZ.index(word[i // size])) % 26], c)
                i += 1
            else:
                o += c
        out.append(o)
        k += 1
    return ''.join(out)


def signs(s, n):                                             # signs of a word joined by -, words by a space
    def word(w):
        out = ''
        for t in w.split('-'):
            v = K['map'][t]
            out += f'[{t[1:]}]' if v is None else v          # a code number without a value
        return out
    return ' '.join(x for x in (word(w) for w in s.split()) if x)


def pairs(s, n):
    """Two figures a sign; 4 and 8 are nulls around the word codes. The clerk leaves a mark out now and then, so the division
    with the fewest missing marks is taken (best[i] = cost and output from place i to the end). | in the
    transcription is our own division, where a word code has no mark on the page."""
    s, C = re.sub(r'[^\d|]', '', s), {**{c: c for c in K['open']}, **K['codes']}
    best = {len(s): (0, '')}
    for i in range(len(s) - 1, -1, -1):
        go = []
        if s[i] in '48|' and i + 1 in best:
            go.append((best[i + 1][0] + 1, best[i + 1][1]))
        if s[i:i + 2] in K['map'] and i + 2 in best:
            go.append((best[i + 2][0], K['map'][s[i:i + 2]] + best[i + 2][1]))
        for m in filter(None, (re.match(p, s[i:]) for p in (r'([48|]?)(\d{3})([48|]?)', r'([48|]?)(\d{4})([48|]?)', r'([48|]?)(\d{3})()', r'([48|]?)(\d{4})()'))):
            if m[2] in C and i + m.end() in best:
                c, t = best[i + m.end()]
                go.append((c + 2 - len(m[1] + m[3]) + (m[1] + m[3] == ''), f' {C[m[2]]} ' + t))
        if go:
            best[i] = min(go, key=lambda x: x[0])
    return re.sub(' +', ' ', best[0][1]).strip()


def cedilla(s, n):                                           # x_ = read x as it stands, x^ = leave x out
    def one(m):
        c, k = m[1], m[2]
        return '' if k == '^' else c if k == '_' else cap(K['map'].get(c.lower(), c), c)
    return re.sub(r'([A-Za-z])([_^]?)', one, s)


def marked(s, n):                                            # <3> = from here each letter 3 places on; <Z> = the alphabet reversed
    a, out, step = K['alphabet'], '', None
    for t in re.findall(r'<[^>]+>|.', s, re.S):
        if t[0] == '<':
            step = t[1:-1]
            MODE[0] = step
            continue
        c = K['same'].get(t.lower(), t.lower())
        if c in a:
            step = step or MODE[0]
            i = a.index(c)
            t = cap(a[-1 - i] if step == 'Z' else a[(i - int(step)) % len(a)], t)
        out += t
    return out


MODE = [None]


def figures(s, n):                                           # numbers divided by us; codes and open numbers stand alone
    def word(t):                                             # 158:questa = the form of the word that fits, one of those in the key
        c, _, w = t.partition(':')
        v = K['codes'].get(c, c).split('/')
        assert not w or w in v, t
        return w or v[0]
    out = ''
    for t in s.split():
        out += '' if t in K['nulls'] else K['map'][t] if t in K['map'] else f" {word(t)} "
    return re.sub(' +', ' ', out).strip()


def decode(s, n):
    if K['kind'] != 'numbers':
        s = s.replace('~', '')                               # ~ marks a space or line break inside a word
    parts = re.split(r'(\{[^}]*\})', s)                      # {clear words} stay as they are
    if K['kind'] == 'blocks':
        return blocks(parts)
    f = {'letters': letters, 'numbers': numbers, 'steps': steps, 'words backwards': backwards, 'signs': signs, 'pairs': pairs, 'cedilla': cedilla, 'marked': marked, 'figures': figures}[K['kind']]
    return ''.join(p if p[:1] == '{' else f(p, n) for p in parts)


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
