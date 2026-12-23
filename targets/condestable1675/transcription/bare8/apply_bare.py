"""Build the settled bare-letter files (SETTLE_RULE_BARE.md and its addendum). Pivot V (V_fixed/); at each differing place
(triage_B*.tsv): 'same value' and 'both outside key' -> pivot; class 'gutter' -> [lost]; class 'z/4' -> both readings kept;
class 'image' -> the decision in dec_B*.txt (pivot / W / both / lost / SET:<tokens>). 'both' is written as one token
a|b, with '+' joining the groups of a multi-group reading (decoded by scripts/judge.py and dec_bare.py: a value only if both
readings give the same letters). Usage: python3 -I apply_bare.py B034 [B073 ...]; writes settled/B*_cipher_settled.tsv and
settled/B*_decisions.tsv."""
import csv, re, sys, os
SKIP = (',', '.', ':', ';', '')
def countable(t):
    return not t.startswith('{') and t != '[cancelled]' and t.replace('?', '') not in SKIP
os.makedirs('settled', exist_ok=True)
for b in sys.argv[1:]:
    rows = []
    for l in open(f'V_fixed/{b}_cipher.tsv', encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        rows.append(f)
    # per page flat list of [row index, token index] for countable tokens
    toks = {}
    for ri, f in enumerate(rows):
        if len(f) < 4 or not f[2].isdigit(): continue
        f[3] = re.findall(r'\{[^}]*\}|\[cancelled\]|\S+', f[3])
        pg = re.search(r'(\d+)$', f[0]).group(1).lstrip('0') + f[1]
        for ti, t in enumerate(f[3]):
            if countable(t): toks.setdefault(pg, []).append((ri, ti, int(f[2])))
    dec = {}
    if os.path.exists(f'dec_{b}.txt'):
        for l in open(f'dec_{b}.txt', encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            if len(p) >= 2 and p[0].isdigit(): dec[int(p[0])] = (p[1], p[2] if len(p) > 2 else '')
    over = {}
    DM = next((m for m in ('dec2_map_checked2.tsv', 'dec2_map_checked.tsv') if os.path.exists(m)), 'dec2_map.tsv')  # latest stamped map
    if os.path.exists(DM):   # second look on whole-line crops (22 Dec), for places first left undecided
        for l in open(DM, encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            if p[0] == b and p[2] != 'both': over[int(p[1])] = (p[2], 'line crop: ' + p[3])
    tri = list(csv.reader(open(f'triage_{b}.tsv'), delimiter='\t'))[1:]
    out = []; edits = []
    for n, r in enumerate(tri, 1):
        pg, ln, pos, vr, wr = r[0], int(r[1]), int(r[2]), r[3], r[4]
        kind = r[9]; cls = r[10] if len(r) > 10 else ''
        if kind != 'decide': d, why = 'pivot', kind
        elif cls == 'gutter': d, why = 'lost', 'gutter, partly visible, read differently'
        elif cls == 'z/4': d, why = 'both', 'Z-shaped sign: z or 4 not settled by shape'
        else: d, why = dec.get(n, ('both', 'no decision recorded'))
        if n in over: d, why = over[n]
        vt = [] if vr == '-' else vr.split(); wt = [] if wr == '-' else wr.split()
        if d == 'pivot': new = vt
        elif d == 'W': new = wt
        elif d == 'lost': new = ['[lost]'] if (vt or wt) else []
        elif d.startswith('SET:'): new = d[4:].split()
        else:
            a = '+'.join(x.replace('?', '') for x in vt) or '_'; c = '+'.join(x.replace('?', '') for x in wt) or '_'
            new = [f'{a}|{c}']
        out.append([pg, str(ln), str(pos), vr, wr, kind, cls, d, ' '.join(new), why])
        if new != vt: edits.append((pg, ln, pos, len(vt), new))
    # apply edits from the end of each page so positions stay valid
    for pg, ln, pos, nv, new in sorted(edits, key=lambda e: (e[0], e[1], e[2]), reverse=True):
        L = toks[pg]
        k = next(i for i, (ri, ti, lno) in enumerate(L) if lno == ln) + pos - 1
        if nv == 0:   # insertion before position k (or at the end of the line)
            if k < len(L): ri, ti, _ = L[k]
            else: ri, ti, _ = L[-1]; ti += 1
            rows[ri][3][ti:ti] = new
            continue
        span = L[k:k + nv]
        ri0, ti0, _ = span[0]
        for ri, ti, _ in reversed(span[1:]): rows[ri][3][ti] = None
        rows[ri0][3][ti0] = ' '.join(new) if new else None
    with open(f'settled/{b}_cipher_settled.tsv', 'w', encoding='utf-8') as o:
        for f in rows:
            if len(f) >= 4 and isinstance(f[3], list):
                f[3] = ' '.join(t for t in f[3] if t)
            o.write('\t'.join(f) + '\n')
    with open(f'settled/{b}_decisions.tsv', 'w', encoding='utf-8') as o:
        o.write('page\tline(V)\tpos(V)\tV\tW\ttriage\tclass\tdecision\tsettled\treason\n')
        for r in out: o.write('\t'.join(r) + '\n')
    print(b, len(out), 'places;', len(edits), 'changed from the pivot')
