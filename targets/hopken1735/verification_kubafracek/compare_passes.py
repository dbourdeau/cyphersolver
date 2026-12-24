"""Compare pass A and pass B of the blind transcription, line by line (group, then mark).
Run from any place: python compare_passes.py"""
import pathlib, re, difflib
H = pathlib.Path(__file__).resolve().parent
def load(name):
    d = {}
    for l in (H / name).read_text(encoding='utf-8').splitlines():
        if l.startswith('#'): continue
        page, line, rest = l.split(' ', 2)
        rest = re.sub(r'\[[^\]]*\]', ' ', rest)
        d[page, line] = re.findall(r'1\d{3}[°¨]?', rest)
    return d
A, B = load('blind_transcription.txt'), load('blind_transcription_passB.txt')
n = same = marks = 0
for k, b in B.items():
    a = A[k]
    if len(a) != len(b): print(k, 'length differs', len(a), len(b))
    for x, y in zip(a, b):
        n += 1; same += x[:4] == y[:4]; marks += x == y
        if x != y: print(*k, 'A', x, 'B', y)
print(f'groups compared {n}; same digits {same} ({100*same/n:.1f}%); same digits and mark {marks} ({100*marks/n:.1f}%)')
