"""Applies key.tsv to transcription/, compares it line by line with words.txt and counts. Maintainers' own script; it reads data files only.

    python decode.py            writes decryption/ and validation.tsv, prints the count
"""
import pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
KEY = {l.split('\t')[0]: l.split('\t')[1].replace('a or z', 'A') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#' and not l.startswith('sign\t')}
TOKEN = re.compile(r"8c|8=|8-|7=|7x|3=|6o|9o|2e|Z|''|[0-9]|_|\|")
DOCS = {'092': '1578-05-27', '160': '1579-01-15', '170': '1579-02-11', '171': '1579-02-11', '174': '1579-02-23', '175': '1579-02-23', '176': '1579-02-26', '184': '1579-03-31', '185': '1579-03-31'}


def rows(name):
    files = [H / name] if '.' in name else sorted((H / name).glob('*.txt'))
    return dict(l.split(' ', 1) for p in files for l in p.read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#')


def groups(line):
    """The groups of a line; a bracket (clear text or cancelled signs) is one group."""
    return re.sub(r'\[[^\]]*\]', lambda m: ' ' + m[0].replace(' ', '~') + ' ', line).split()


def signs(g):
    """Signs of one group: [(sign, value)]; A = 26, a or z; None = not legible."""
    if g[0] == '[' or not g.strip('.,;'): return []
    s = TOKEN.findall(g.replace('?', '')); o = []; i = 0
    while i < len(s):
        a, b = s[i], s[i + 1] if i + 1 < len(s) else ''
        if a == '|': pass
        elif a == '1' and re.fullmatch('[0-9]', b) or a == '2' and re.fullmatch('[0-6]', b): a += b; i += 1; o.append([a, KEY[a]])
        elif a == "''": o[-1] = [o[-1][0] + a, o[-1][1] * 2]
        elif a == '6' and o and o[-1][0] == '6': o[-1] = ['66', 'i']
        elif a == '_' or a == '1' and i == len(s) - 1 or a not in KEY: o.append([a, None])
        else: o.append([a, KEY[a]])
        i += 1
    return [tuple(x) for x in o]


def words(doc=''):
    """Words in cipher with * for a hole. A z read from sign 26 by the sense is a hole too. Words wholly in clear are left out."""
    t = re.sub(r'-\n', '', '\n'.join(r for n, r in rows('words.txt').items() if DOCS[n[:3]].startswith(doc)))
    out = []
    for w in t.split():
        if not re.search(r'[\w\[]', w): continue
        if not re.search('[a-zA-Zñ]', re.sub(r'\[.*?\]|\{.*?\}|[*().,;]', '', w)) and '*' not in w: continue
        if 'z' in re.sub(r'\{.*?\}', '', w) and '*' not in w: w += '*'
        out.append(w)
    return out


def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return re.sub('[^a-z]', '', re.sub(r'\[.*?\]|\{.*?\}|\(.*?\)', '', s).replace('v', 'u').replace('j', 'i'))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    R = rows('words.txt'); out, val, bad, n = {d: [] for d in DOCS.values()}, [], [], 0
    for ln, r in rows('transcription').items():
        d, x = [], ''
        for g in groups(r):
            if g[0] == '[':
                if not g.startswith('[×') and '1.' not in g: d.append('<' + g.strip('[]').replace('~', ' ') + '>')
                continue
            s = signs(g); n += len(s)
            if s: d.append(''.join(v or '?' for _, v in s))
            x += ''.join(v or '' for _, v in s)
            val += [(a, '?' if v is None else v.lower()) for a, v in s]
        out[DOCS[ln[:3]]].append(ln + ' ' + ' '.join(d))
        if not re.fullmatch(x.replace('A', '[az]').replace('j', 'i'), fold(R[ln])): bad.append((ln, x, fold(R[ln])))
    (H / 'decryption').mkdir(exist_ok=True)
    for d, v in out.items():
        (H / 'decryption' / f'{d}.txt').write_text('# key.tsv on the signs, in the groups of the copy. A = 26, a or z; ? = not legible; <..> = in clear\n' + '\n'.join(v) + '\n', encoding='utf-8', newline='\n')
    (H / 'validation.tsv').write_text('# model: es-golden-age\n# source: transcription/ and key.tsv; 26 is taken as a throughout; the clear syllables and cancelled signs are left out\n' +
        ''.join(f'{t}\t{v}\n' for t, v in val), encoding='utf-8', newline='\n')
    print('signs', n, '; lines that differ:', bad or 0)
    for d in [''] + list(out):
        w = words(d); h = sum('*' in x for x in w); print(f'{d or "all"}: words {len(w)}, whole {len(w) - h} = {100 * (len(w) - h) / len(w):.1f}%')
