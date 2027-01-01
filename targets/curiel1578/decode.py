"""Applies key.tsv to transcription.txt, compares it line by line with words.txt and counts. Maintainers' own script; it reads data files only.

    python decode.py            writes decryption.txt and validation.tsv, prints the count
"""
import pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
C, L, V, VR, W = {}, {}, {}, {}, {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if not l or l[0] == '#' or l.startswith('sign\t'): continue
    s, v, use = l.split('\t')[:3]
    if use.startswith('consonant, with'): C[s] = v
    elif use == 'alone': L[s] = v
    elif use == 'vowel mark': (V if len(v) == 1 else VR)[s] = v
    elif use.startswith('word'): W[s] = v


def value(t):
    """Text of one sign; '' for a cancelled sign or punctuation; None when the key has no value or the sign is not seen."""
    t = t.rstrip('?')
    if t in W: return W[t]
    if t == '1' or t.endswith('O]'): return ''           # a stroke of punctuation; a sign cancelled by the clerk
    if t == 'e"': return 'n'
    if re.fullmatch(r'\[\d+A\]', t): return None          # a number in clear (12, 6, 4): shown by show()
    if not t or t[0] == '[' or t == 'N': return None
    b, r = t[0], t[1:]
    if not r: return L.get(b)
    c = C[b]
    if '2' in r: c = 'rr' if c == 'r' else c + c; r = r.replace('2', '')
    if ':' in r: c += 'r'; r = r.replace(':', '')
    if '.' in r: c += 'l'; r = r.replace('.', '')
    if r == '^X': return c + 'ar'
    if r in VR: return c + VR[r]
    end = ''
    if len(r) == 2 and "'" in r: end = 'n'; r = r.replace("'", '')
    return c if not r else c + V[r] + end if r in V else None


def show(t):
    m = re.fullmatch(r'\[(\d+)A\]', t)
    return m[1] if m else '/' if t == '1' else '' if t.endswith('O]') else '…' if t == '[..]' else value(t) or '<' + t.strip('[]') + '>'


def rows(name): return [l.split(' ', 1) for l in (H / name).read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']


def tokens(s): return s.split()


def words():
    """[(passage, word of the contributor's reading)]; * = a hole."""
    out = []
    for p in dict.fromkeys(n[0] for n, _ in rows('words.txt')):
        t = re.sub(r'-\n', '', '\n'.join(r for n, r in rows('words.txt') if n[0] == p))
        out += [(p, w) for w in t.split() if re.search(r'[\w\[]', w)]
    return out


def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return re.sub('[^a-z0-9]', '', re.sub(r'\[[^\]]*\]|\{.*?\}|\(.*?\)|<.*?>', '', s).replace('v', 'u').replace('j', 'i'))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    T, R = rows('transcription.txt'), dict(rows('words.txt'))
    dec = [(n, ''.join(show(t) for t in tokens(r))) for n, r in T]
    (H / 'decryption.txt').write_text('# key.tsv on transcription.txt, no word division. … = in the binding; <..> = a sign without a value; / = a stroke of punctuation; numbers stand in clear\n' +
        ''.join(f'{n} {d}\n' for n, d in dec), encoding='utf-8', newline='\n')
    (H / 'validation.tsv').write_text('# model: es-golden-age\n# source: transcription.txt and key.tsv; signs not seen, numbers in clear and signs without a value are left as ?; punctuation and cancelled signs are left out\n' +
        ''.join(f'{t}\t{value(t) or "?"}\n' for _, r in T for t in tokens(r) if value(t) != ''), encoding='utf-8', newline='\n')
    print('lines', len(T), 'signs', sum(t[0] != '[' for _, r in T for t in tokens(r)), 'lines that differ', [n for n, d in dec if fold(d) != fold(R[n])] or 0)
    ws = words()
    for p in [None] + list(dict.fromkeys(p for p, _ in ws)):
        x = [w for q, w in ws if p in (None, q)]; h = sum('*' in w for w in x)
        print(f"{p or 'all'}: words {len(x)}, whole {len(x) - h} = {100 * (len(x) - h) / len(x):.1f}%")
