"""decode1208.py KEY TRANSCRIPTION : mechanical output. Letters in a row are joined, code words stand alone,
{...} is clear text on the page, group? kept as a mark of doubt."""
import re, sys
K = {}
for l in open(sys.argv[1], encoding='utf8').read().split('\n')[1:]:
    if l: a = l.split('\t'); K[a[0]] = a[1]
let = lambda g: g in K and len(K[g]) == 1 and (not g.isdigit() or int(g) < 100)
for l in open(sys.argv[2], encoding='utf8'):
    m = re.match(r'(\d{4}[GD]) (\d+) ?(.*)', l.rstrip('\n'))
    if not m: print(); continue
    out = []; run = ''
    for t in re.findall(r'\{[^}]*\}|\[x:[^\]]*\]|\S+', m[3]):
        if t[0] == '[': continue
        g = t.replace('^', ''); q = '?' if g.endswith('?') else ''; g = g.rstrip('?')
        if let(g): run += K[g].lower() + q; continue
        if run: out.append(run); run = ''
        out.append(t if t[0] in '{(' else (K[g].lower() if g in K else '<' + g + '>') + q)
    if run: out.append(run)
    print(m[1], m[2], ' '.join(out))
