"""monterrey1674 bare letters for scripts/judge.py (22 Dec 2026). For each letter the two blind readers' files are aligned page
by page (difflib on the group names); agreeing groups are kept, differing places are written as a|b ('+' joins groups, '_' none),
and the fifth round's third blind calls (calls_old.tsv, places listed in call_old.md) are applied where the call's group is one
side of a dispute on the line the call names (a call of two groups, written "14 47", matches the joined side "14+47", and a
call of "-", nothing written, matches the side "_"; before 22 Dec 2026 such calls were not matched: three of two groups and six of "-").
Where several disputes on the named lines could take a call, the one whose neighbours agree best with the call sheet's BEFORE and
AFTER groups takes it (before 22 Dec 2026 the first did: K0509-07 went to the wrong place). Letters with one reader (undated 343R) take that reader. The May letter (0505) is
put on one line, as its reading is one paragraph. Usage: python3 -I build_m1674.py RAWDIR CALLS.md CALLS.tsv OUTDIR
As run (from the target folder): python3 -I scripts/build_m1674.py transcription/raw transcription/judge/third_calls/call_old.md
    transcription/judge/third_calls/calls_old.tsv transcription/judge"""
import difflib, os, re, sys
RAW, CMD, CTSV, OUT = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)
LET = {'0509': ('0509_160R_R1.tsv', '0509_160R_R4.tsv'), '0629': ('0629_192R_R1.tsv', '0629_192R_R4.tsv'),
       '04xx': ('0427_340R_R2.tsv', '04xx_340R_R5.tsv'), '09xx_f247': ('0918_251R_R2.tsv', '0918_251R_R5.tsv'),
       'undated_343R': ('undated_343R_R2.tsv', None), '0505': ('0505_A.tsv', '0505_B.tsv')}
def load(fn):
    rows = []
    for l in open(os.path.join(RAW, fn), encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or not f[2].isdigit(): continue
        toks = [t for t in re.findall(r'\{[^}]*\}|\S+', f[3]) if not t.startswith('{') and t not in ('.', ',', ':', '=', '-')]
        rows.append((f[0] + f[1], int(f[2]), toks))
    return rows
calls = {}
for l in open(CTSV, encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if f and f[0].startswith('K') and len(f) > 1: calls[f[0]] = f[1].strip()
places = {}
for l in open(CMD, encoding='utf-8'):
    m = re.match(r'\|\s*(K\S+)\s*\|\s*(\d+[LR])\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|', l)
    if m: places[m.group(1)] = (m.group(2), [int(x) for x in re.findall(r'\d+', m.group(3))],
                                [t for t in m.group(4).replace('[other place]', ' ').split()],
                                [t for t in m.group(5).replace('[other place]', ' ').split()])
def fits(tok, name):
    """A merged token agrees with a group named in the call sheet's context (doubt marks ignored; a dispute if either side does)."""
    return name.replace('?', '') in [s for side in tok.replace('?', '').split('|') for s in side.split('+')]
def context(merged, k, before, after):
    """How many of the call sheet's BEFORE groups (nearest first) and AFTER groups stand next to merged[k]."""
    n = 0
    for x, name in enumerate(reversed(before)):
        if k - 1 - x < 0 or not fits(merged[k - 1 - x][1], name): break
        n += 1
    for x, name in enumerate(after):
        if k + 1 + x >= len(merged) or not fits(merged[k + 1 + x][1], name): break
        n += 1
    return n
applied = 0
for doc, (fa, fb) in LET.items():
    A = load(fa); B = load(fb) if fb else None
    out = []
    pages = sorted({p for p, _, _ in A}, key=lambda p: (int(re.match(r'\d+', p).group()), p[-1]))
    for pg in pages:
        a = [(ln, t) for p, ln, ts in A if p == pg for t in ts]
        if B is None:
            merged = [(ln, t) for ln, t in a]
        else:
            b = [t for p, ln, ts in B if p == pg for t in ts]
            merged = []
            sm = difflib.SequenceMatcher(None, [t.replace('?', '') for _, t in a], [t.replace('?', '') for t in b], autojunk=False)
            for op, i1, i2, j1, j2 in sm.get_opcodes():
                if op == 'equal':
                    merged += a[i1:i2]; continue
                ln = a[i1][0] if i1 < len(a) else a[-1][0]
                sa = '+'.join(t.replace('?', '') for _, t in a[i1:i2]) or '_'
                sb = '+'.join(t.replace('?', '') for t in b[j1:j2]) or '_'
                merged.append((ln, f'{sa}|{sb}'))
        # third calls for this page
        for cid, (cp, lines, before, after) in places.items():
            if not cid.startswith({'09xx_f247': 'Kf247', 'undated_343R': 'K343'}.get(doc, 'K' + doc[:4])) or cp != pg or cid not in calls: continue
            v = calls[cid]
            v = '_' if v == '-' else '+'.join(v.split())   # the calls write joined groups with spaces and "nothing" as -
            cands = [k for k, (ln, t) in enumerate(merged) if '|' in t and ln in lines and v in t.split('|')]
            if cands:   # the place whose neighbours agree best with the call sheet's BEFORE and AFTER groups (22 Dec 2026;
                k = max(cands, key=lambda k: context(merged, k, before, after))   # before, the first on the line)
                merged[k] = (merged[k][0], ' '.join(v.split('+')) if v != '_' else ''); applied += 1
        lines = {}
        for ln, t in merged:
            if t: lines.setdefault(ln, []).append(t)
        if doc == '0505':
            out.append(f'{pg[:-1]}\t{pg[-1]}\t1\t' + ' '.join(t for ln in sorted(lines) for t in lines[ln]))
        else:
            out += [f'{pg[:-1]}\t{pg[-1]}\t{ln}\t' + ' '.join(lines[ln]) for ln in sorted(lines)]
    open(os.path.join(OUT, f'{doc}_merged.tsv'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('third calls applied:', applied, 'of', len(calls))
