"""Compare the two contributed transcriptions with ours, group by group (figures only). python -I compare.py"""
import difflib, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
TOP = HERE.parent


def ours(path, skip='-'):
    out = []
    for line in (TOP / path).read_text(encoding='utf-8').splitlines():
        if re.match(r'f\d+[rv]\.\d+\s', line) and not line.startswith(skip):
            label, *gs = line.partition('  #')[0].split()
            out += [(label, g) for g in gs if '{' not in g]
    return out


def theirs(name):
    out = []
    for line in (HERE / name).read_text(encoding='utf-8').splitlines():
        m = re.match(r'(f\d+[rv]) L(\w+): (.*)', line)
        if m:
            out += [(f'{m[1]}.{m[2]}', g) for g in re.findall(r"(?<!\w)\d{1,3}(?:_\d|[,'?]+)?(?=[\s.;:,'—]|$)", m[3])]
    return out


for name, a, b in (('1775', ours('supplement_2026-12-24/cipher.txt'), theirs('1775_cipher_warrofua.txt')),
                   ('1758', ours('transcriptions/1758_cipher_settled.txt', 'f91r'), theirs('1758_cipher_warrofua.txt'))):
    fig = lambda x: re.match(r'[\dx]+', x[1])[0]
    s = difflib.SequenceMatcher(None, [fig(x) for x in a], [fig(x) for x in b], autojunk=False)
    print(f"{name}: ours {len(a)} groups, theirs {len(b)}, same figures {sum(m.size for m in s.get_matching_blocks())}")
    for tag, i, j, k, l in s.get_opcodes():
        if tag != 'equal':
            print('  ', ' '.join(f'{p} {g}' for p, g in a[i:j]) or '-', '|', ' '.join(g for _, g in b[k:l]) or '-')
