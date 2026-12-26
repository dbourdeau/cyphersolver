"""context.py: context test for the unread 33/9 entries (METHODS.md, 26 Dec 2026).
  python3 -I context.py freeze            -> ../blind/frozen/image_allowed.tsv : every reading any blind reader allowed
                                             (T1-T5 and the merged line, brackets expanded), per unread entry
  python3 -I context.py test KEY [shuffles] -> context_test.tsv : columns image | context, and the second figure
Context rule (fixed before running): an entry is settled by context only if, among the image-allowed readings plus
readings one sign away by the near-sign pairs below, exactly one distinct dictionary headword results AND it starts with
the column letter AND it sits in alphabetical order between the nearest read neighbours of its column (first two letters).
Two or more candidate words: stays open. The strict image count is not changed."""
import sys, os, csv, json, re, itertools, hashlib, random
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import solve
F = os.path.join(H, '..', 'blind', 'frozen')
CL = {'{e}': '{c}', '{C}': '{c}', '{Z}': '{z}', 'SEV': '{T}'}
EQ1 = {'Z1': 'D3', 'Z3': 'D4', 'Z4': '{T}', '{x}': 'CROSS', '{v}': 'V', 'Z11': 'PDESC'}
EQ2 = {'Z2': 'D3', 'Z7': 'D4', 'Z5': '{T}', 'Z12': 'CROSS', '{V}': 'V', 'Z6': 'PDESC'}
NEAR = [('II', 'III'), ('I', 'II'), ('I', '{l}'), ('Ib', 'Ibb'), ('Ib', 'X'), ('aI', 'aaI'), (':I', '.I'), (':I', 'I.'),
        (':', 'D3'), ('D3', 'D4'), ('{T}', '{r}'), ('{u}', 'II'), ('Ibd', 'Ib'), ('{F}', 'Ibb')]
def toks(s, eq):
    out = []
    for t in s.replace('^', '').split():
        if t.startswith('[') and t.endswith(']'):
            out.append('[' + '|'.join(CL.get(eq.get(a, a), eq.get(a, a)) for a in t[1:-1].split('|')) + ']')
        else:
            out.append(CL.get(eq.get(t, t), eq.get(t, t)))
    return ' '.join(out)
def load(p, eq):
    return {(r['region'], r['line']): toks((r.get('signs') or '').strip(), eq)
            for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t') if (r.get('signs') or '').strip()}
def unread_keys():
    return [(l.split()[0], l.split()[1]) for l in open(os.path.join(H, 'run6_tiers.txt'))
            if len(l.split()) > 3 and l.split()[2] in ('T2', 'T3') and l.split()[0] != 'RX']
def freeze():
    src = {'T1': (os.path.join(F, 'T1_transcription.tsv'), EQ1), 'T2': (os.path.join(F, 'T2_transcription.tsv'), EQ2),
           'T3': (os.path.join(F, 'T3_transcription.tsv'), {}), 'T4': (os.path.join(F, 'T4_transcription.tsv'), {}),
           'T5': (os.path.join(F, 'T5_transcription.tsv'), {}), 'merged': (os.path.join(F, 'merged2.tsv'), {})}
    D = {k: load(*v) for k, v in src.items()}
    out = os.path.join(F, 'image_allowed.tsv')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('region\tline\treader\tsigns\n')
        for k in unread_keys():
            for name, d in D.items():
                if k in d and not d[k].startswith('HEAD'):
                    f.write('%s\t%s\t%s\t%s\n' % (k[0], k[1], name, d[k]))
    h = hashlib.sha256(open(out, 'rb').read()).hexdigest()
    open(out + '.sha256', 'w').write(h + '  image_allowed.tsv\n'); print('frozen', out, h)
def group1(s): return s.split(' / ')[0].split()
def readings(tokens, key, W, near=True):
    """all dictionary words obtainable from the token list (alternatives expanded, plus one near-sign change)"""
    base = []
    for t in tokens:
        base.append(t[1:-1].split('|') if t.startswith('[') else [t])
    variants = [base]
    if near:
        for i, alts in enumerate(base):
            for a, b in NEAR:
                for x, y in ((a, b), (b, a)):
                    if x in alts: variants.append(base[:i] + [[y]] + base[i + 1:])
    words = set()
    for v in variants:
        for combo in itertools.islice(itertools.product(*v), 2000):
            w = solve.decode_group(list(combo), key, W)
            if w[1]: words.add(w[0])
    return words
def test(kp, shuffles=0):
    W = solve.load_lex(); key = json.load(open(kp))
    reg = {r['region']: r['note'] for r in csv.DictReader(open(os.path.join(H, '..', 'blind', 'regions.tsv')), delimiter='\t')}
    col = {k: (re.search(r'column headed (\w)', v) or re.search(r'below column (\w)', v) or [None, None])[1] for k, v in reg.items()}
    col['R25'] = 'G'
    tiers = {}
    for l in open(os.path.join(H, 'run6_tiers.txt')):
        p = l.split()
        if len(p) > 3 and p[0] != 'entries': tiers[(p[0], p[1])] = (p[2], p[3])
    allowed = {}
    for r in csv.DictReader(open(os.path.join(F, 'image_allowed.tsv'), encoding='utf-8'), delimiter='\t'):
        allowed.setdefault((r['region'], r['line']), []).append(r['signs'])
    def run(key, write):
        settled = 0; rows = []
        for k, lines in allowed.items():
            c = col.get(k[0]); want = ('i' if c == 'Y' else c.lower()) if c else None
            words = set()
            for s in lines: words |= readings(group1(s), key, W)
            if want: words = {w for w in words if w[0] == want}
            # alphabetical neighbours in the same region (read entries only)
            ln = int(k[1]); prev = nxt = None
            for (rg, l2), (tier, w) in tiers.items():
                if rg != k[0] or tier != 'T1': continue
                l2 = int(l2)
                if l2 < ln and (prev is None or l2 > prev[0]): prev = (l2, w)
                if l2 > ln and (nxt is None or l2 < nxt[0]): nxt = (l2, w)
            fit = {w for w in words if (not prev or w[:2] >= prev[1][:2]) and (not nxt or w[:2] <= nxt[1][:2])}
            ok = len(fit) == 1
            settled += ok
            rows.append((k[0], k[1], tiers.get(k, ('', ''))[1], ' '.join(sorted(words)) or '-', ' '.join(sorted(fit)) or '-', 'settled' if ok else ('open: several' if len(fit) > 1 else 'open: none')))
        if write:
            with open(os.path.join(H, 'context_test.tsv'), 'w') as f:
                f.write('region\tline\timage_reading\tcandidate_words\tfit_order_and_column\tcontext\n')
                for r in rows: f.write('\t'.join(r) + '\n')
        return settled, len(rows)
    s, n = run(key, True); print('context-settled %d of %d unread entries' % (s, n))
    if shuffles:
        toks_ = [t for t in key if key[t] != '?']; vals = [key[t] for t in toks_]; rnd = random.Random(11); res = []
        for _ in range(shuffles):
            v = vals[:]; rnd.shuffle(v); k2 = dict(key); k2.update(zip(toks_, v)); res.append(run(k2, False)[0])
        res.sort(); print('null (shuffled keys, n=%d): max %d, median %d' % (shuffles, res[-1], res[len(res) // 2]))
if __name__ == '__main__':
    if sys.argv[1] == 'freeze': freeze()
    else: test(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0)
