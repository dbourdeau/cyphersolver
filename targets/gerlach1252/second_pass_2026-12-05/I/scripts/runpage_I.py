"""runpage_I.py (runpage_F.py with I paths) <scan> <page> <tag> <lines e.g. L01,L03|all> [overrides 'L01:716,...'] : line centres (frame rules dropped,
gaps over 1.5 x median spacing filled), then native strips via stripsJ.py. Prints the centre map; check strip 1 against L01 tokens."""
import sys, subprocess, json, collections
sys.path.insert(0, '/home/claude/gsp/I/scripts')
from linesJ import centres
s, page, tag, lines = sys.argv[1:5]
top, pk = centres(s)
n = collections.Counter(l.split('\t')[0] for l in open('/home/claude/gsp/I/first_pass/BLIND.tsv').readlines()[1:] if l.strip())[page]
import os
body = [y for y in pk if 640 < y < 4400]
if os.environ.get('INS'): body = sorted(body + [int(v) for v in os.environ['INS'].split(',')])
if os.environ.get('DROP'): body = [y for y in body if y not in {int(v) for v in os.environ['DROP'].split(',')}]
sp = sorted(b - a for a, b in zip(body, body[1:]))[len(body) // 2]
fill = [body[0]]
for y in body[1:]:
    while y - fill[-1] > 1.5 * sp: fill.append(fill[-1] + sp)
    fill.append(y)
C = {f'L{i+1:02d}': y for i, y in enumerate(fill)}
if len(sys.argv) > 5 and sys.argv[5]:
    for p in sys.argv[5].split(','):
        a, b = p.split(':'); C[a] = int(b)
json.dump(C, open(f'/home/claude/gsp/I/tmp/centres_{page}.json', 'w'))
odd = int(s) % 2 == 1
xr = (700, 2950) if odd else (380, 2560)
if os.environ.get('XR'): xr = tuple(map(int, os.environ['XR'].split('-')))
if lines == 'all': lines = ','.join(f'L{i+1:02d}' for i in range(n))
spec = ','.join(f'{l}:{C[l]}' for l in lines.split(','))
subprocess.run(['python3', '-I', '/home/claude/gsp/I/scripts/stripsJ.py', s, page, tag, f'{xr[0]}-{xr[1]}', spec])
print('sp', sp, 'detected', len(fill), 'BLIND lines', n, C)
