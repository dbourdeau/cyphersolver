"""Apply the blind image settler's decisions to reader A's tokens.
Usage: python3 -I apply_settler.py A.tsv DECISIONS.tsv PIVOT(A|B) OUT.tsv
decision A -> A's tokens; B -> B's; 'other: x' -> x; 'same sign' -> A's (naming only); undecided -> the pivot's.
Then names unified to the training names: j->f, #obar->#theta, z->~z and #neq->+ (Monterrey only; SYSTEM=C keeps z), '|' '(' ')' -> '.'; '^' and '?' dropped."""
import sys, re, collections, os
A, D, PIV, OUT = sys.argv[1:5]
NAMES = {'j': 'f', '#obar': '#theta', 'z': '~z', '#neq': '+', '|': '.', '(': '.', ')': '.'}
if os.environ.get('SYSTEM') == 'C':  # the Constable's training names keep plain z (only Monterrey's barred z is ~z)
    NAMES.pop('z'); NAMES.pop('#neq')
def canon(t):
    if t.startswith('{') or t == '??': return t
    t = t.replace('?', '').replace('^', '')
    if t == '': return '??'
    s = t.lstrip('~'); pre = '~' if t.startswith('~') else ''
    v = NAMES.get(s, s)
    if v.startswith('~') or v == '.': return v
    return pre + v
rows = collections.defaultdict(list); tally = collections.Counter()
for l in list(open(D, encoding='utf-8'))[1:]:
    f = l.rstrip('\n').split('\t')
    if len(f) < 8 or not f[0].isdigit(): continue
    rows[(f[0], f[1], int(f[2]))].append((int(f[3]), f[4].split(), f[5].split(), f[7].strip()))
out = open(OUT, 'w', encoding='utf-8')
for l in open(A, encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) < 4 or l.startswith('#'): continue
    toks = re.findall(r'\{[^}]*\}|\S+', f[3]); clear = [t for t in toks if t.startswith('{')]
    g = [t for t in toks if not t.startswith('{')]
    for pos, a, b, dec in sorted(rows.get((f[0], f[1], int(f[2])), []), key=lambda r: -r[0]):
        kind = dec.split(':')[0].strip().lower()
        if kind == 'undecided': kind = PIV.lower()
        if kind == 'a': new = a
        elif kind == 'b': new = b
        elif kind == 'other': new = dec.split(':', 1)[1].split()
        else: new = a
        tally[dec.split(':')[0].strip()] += 1
        assert g[pos:pos + len(a)] == a, (f[:3], pos, a, g[pos:pos+len(a)])
        g[pos:pos + len(a)] = new
    # keep clear words at the start/end of the line where they were (lines here have clear only at ends)
    lead = [t for t in toks[:len(toks)] if t.startswith('{')]
    first_clear = toks and toks[0].startswith('{')
    body = ' '.join(canon(t) for t in g)
    cl = ' '.join(clear)
    line = (cl + ' ' + body if first_clear else body + (' ' + cl if cl else '')).strip()
    out.write('\t'.join(f[:3] + [line]) + '\n')
print(dict(tally), file=sys.stderr)
