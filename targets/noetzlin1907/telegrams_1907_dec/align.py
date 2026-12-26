"""Compares the words of the forms (forms.txt) with the code column of the typed lists of 1907 (../telegrams_1904/second_copy/lists_1907.tsv).
Run: python align.py. Writes alignment.tsv (only the places that differ) and prints the counts."""
import collections, difflib, pathlib, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
LIST = {'206': '1907-12-17', '173': '1907-12-25', '48': '1907-12-29', '348': '1907-12-31'}
def nz(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum())
forms, cable = collections.OrderedDict(), None
for l in (H / 'forms.txt').read_text(encoding='utf-8').splitlines():
    m = re.match(r'# cable (\d+), sheet ([\d-]+)', l)
    if m: cable, sheet = m[1], m[2]; forms.setdefault(cable, [])
    elif not l.startswith('#'): forms[cable] += [(sheet, w) for w in l.split() if nz(w)]
rows = collections.defaultdict(list)
for l in (H.parent / 'telegrams_1904/second_copy/lists_1907.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    n, r, c, v = l.split('\t')[:4]
    rows[n] += [(r, w, v) for w in c.split() if nz(w)]
out = ['cable\tsheet\tform\trank\tlist\tvalue']
for c, n in LIST.items():
    F = [x for x in forms[c] if nz(x[1]) not in ('limantour', 'mexico')]; L = rows[n]
    s = difflib.SequenceMatcher(None, [nz(x[1]) for x in F], [nz(x[1]) for x in L], autojunk=False)
    eq = sum(b.size for b in s.get_matching_blocks())
    print(f'cable {c}: form {len(F)} words, list {len(L)} words, equal {eq}')
    for op, a, b, d, e in s.get_opcodes():
        if op != 'equal':
            out.append('\t'.join([c, F[min(a, len(F) - 1)][0], ' '.join(x[1] for x in F[a:b]), L[d][0] if d < len(L) else '', ' '.join(x[1] for x in L[d:e]), ' | '.join(x[2] for x in L[d:e])]))
(H / 'alignment.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
