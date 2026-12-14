"""runpage.py <scan> <page> <tag> <lines e.g. L01,L03> [centres override 'L01:716,...'] : compute centres, make strips"""
import sys, subprocess, json, os
sys.path.insert(0, '/home/claude/gsp/E/scripts')
from linesJ import centres
s, page, tag, lines = sys.argv[1:5]
top, pk = centres(s)
pk = [y for y in pk if 600 < y < 4400]
rule = pk[0]; body = pk[1:]
sp = sorted(b - a for a, b in zip(body, body[1:]))[len(body) // 2]
if body[0] - rule > 1.3 * sp: body = [body[0] - sp] + body
C = {f'L{i+1:02d}': y for i, y in enumerate(body)}
if len(sys.argv) > 5:
    for p in sys.argv[5].split(','):
        a, b = p.split(':'); C[a] = int(b)
json.dump(C, open(f'/home/claude/gsp/E/tmp/centres_{page}.json', 'w'))
odd = {'0083': (960, 2830), '0085': (930, 2840), '0087': (925, 2840), '0089': (945, 2860), '0091': (950, 2850),
       '0084': (530, 2420), '0086': (540, 2440), '0088': (515, 2420), '0090': (515, 2410), '0092': (540, 2440)}[s]
spec = ','.join(f'{l}:{C[l]}' for l in lines.split(','))
subprocess.run(['python3', '-I', '/home/claude/gsp/E/scripts/stripsJ.py', s, page, tag, f'{odd[0]}-{odd[1]}', spec])
print('sp', sp, 'n', len(body), C)
