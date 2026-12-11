"""Compare transcription.txt (this folder) with ../../decode4282/transcription.txt (George Lasry, CTTS), sign by sign.
Run from this folder:  python compare.py > comparison.txt"""
import re, pathlib, collections
here = pathlib.Path(__file__).resolve().parent
d = here.parent.parent / 'decode4282'
hkey = {}
for l in (d / 'key.txt').read_text(encoding='utf8').splitlines():
    m = re.match(r'(.*) - (\S+)$', l.strip())
    if m:
        for n in re.findall(r'\((\d+)\)', m.group(1)): hkey[n] = m.group(2)
his = [re.findall(r'\((\d+)\)', l) for l in (d / 'transcription.txt').read_text(encoding='utf8').splitlines()
       if l.strip() and not l.startswith('#')]
mine = []
for l in (here / 'transcription.txt').read_text(encoding='utf8').splitlines():
    m = re.match(r'(\d+)\s+(.*)', l)
    if not m or l.startswith('#'): continue
    b = re.sub(r'\[[^\]]*\]|\{[^}]*\}|//|[.:\-]', ' ', m.group(2))
    mine.append(list(''.join(b.split())))
print(f'lines: decode4282 {len(his)}, here {len(mine)}; signs: decode4282 {sum(map(len, his))}, here {sum(map(len, mine))}')
M = collections.defaultdict(collections.Counter)
for i, (h, m) in enumerate(zip(his, mine), 1):
    if len(h) != len(m):
        print(f'line {i}: decode4282 has {len(h)} signs, here {len(m)} (not aligned; see README.md)')
        continue
    for a, b in zip(h, m): M[b][a] += 1
print('\nsign here -> decode4282 class=value: count   (aligned lines only)')
for b in sorted(M):
    print(f'  {b}  ' + ', '.join(f'({a})={hkey.get(a)}: {c}' for a, c in M[b].most_common()))
