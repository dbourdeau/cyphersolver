"""Applies key.tsv to transcription/, compares it line by line with words.txt and counts. Maintainers' own script; it reads data files only.

    python decode.py            writes decryption/ and validation.tsv, prints the count
"""
import pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#' and not l.startswith('sign\t')}
DOCS = {'my': '1578-05-05', 'ag': '1578-08-28', 'rs': '1578-10-11', 'oc': '1578-10-17'}
CLEAR = ('[Vm]', '13', '300')


def value(t):
    """Text of one sign; '' for a dot or a cancelled sign; None for a sign cut off or a sign for a name."""
    if t == '.' or t.endswith('_'): return ''
    v = KEY.get(t.rstrip('"'))
    return v * 2 if v and t.endswith('"') else v


def rows(name):
    files = [H / name] if '.' in name else sorted((H / name).glob('*.txt'))
    return [l.split(' ', 1) for p in files for l in p.read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']


def words(p=''):
    """Words in cipher; * = a hole. Left out: 13, 300 and one V.m. (line ag6), which stand in clear."""
    t = re.sub(r'-\n', '', '\n'.join(r.replace('[V.m.] le', 'le') if n == 'ag6' else r for n, r in rows('words.txt') if n.startswith(p)))
    return [w for w in t.split() if re.search(r'[\w\[]', w) and not w.startswith(('[300]', '[13]'))]


def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return re.sub('[^a-z0-9]', '', re.sub(r'\{.*?\}|\(.*?\)', '', s.replace('(y)', 'y')).replace('y', 'i').replace('v', 'u').replace('j', 'i').replace('[u.m.]', 'um'))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    R = dict(rows('words.txt')); bad = []; out = {d: [] for d in DOCS.values()}; val = []; n = 0
    for ln, r in rows('transcription'):
        d = ''.join(t.strip('[]') if t in CLEAR else '?' if t == '?' else '[' + t + ']' if t in 'RWM' else value(t) for t in r.split())
        out[DOCS[ln[:2]]].append(ln + ' ' + d); n += sum(t not in CLEAR and t != '.' for t in r.split())
        if fold(d.replace('?', '')) != fold(R[ln]): bad.append((ln, fold(d), fold(R[ln])))
        val += [(t, value(t) or '?') for t in r.split() if value(t) != '' and t not in CLEAR]
    (H / 'decryption').mkdir(exist_ok=True)
    for d, v in out.items():
        (H / 'decryption' / f'{d}.txt').write_text('# key.tsv on the signs, no word division. ? = cut off by the margin; [R] the queen, [W] La Motte, [M] Gravelines: signs for names (names.tsv)\n' + '\n'.join(v) + '\n', encoding='utf-8', newline='\n')
    (H / 'validation.tsv').write_text('# model: es-golden-age\n# source: transcription/ and key.tsv; signs for names and signs cut off are left as ?; dots, cancelled signs and clear signs are left out\n' +
        ''.join(f'{t}\t{v}\n' for t, v in val), encoding='utf-8', newline='\n')
    print('signs', n, '; lines that differ:', bad or 0)
    for p, d in [('', 'all')] + list(DOCS.items()):
        w = words(p); h = sum('*' in x for x in w); print(f'{d}: words {len(w)}, whole {len(w) - h} = {100 * (len(w) - h) / len(w):.1f}%')
