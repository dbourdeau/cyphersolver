# Writes ../key-places.tsv: for each of the 122 values in ../key-stage1.tsv, every place it comes from, read off the three
# stage-one alignments (../no13-align.tsv, ../no55-align.tsv, ../no62-align.tsv) and located on the scans with the line
# labels of the cipher files. Then checks that the places give, value by value, the same letter:word evidence and the same
# class as key-stage1.tsv. Claude Code (Claude Opus 5.5) for Team CIARA, 25 Dec 2026. Run from tools/: python places.py
import os, re, unicodedata
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def norm(s):   # as in align.py
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return s.replace('ij', 'y')
def ok(t, w, p, k):   # the stage-one class rule, as in probe.py: does key token t fit word w at position p of k groups?
    if k == 1: return t == w or (len(t) >= 2 and t in w)
    if p == 0: return w.startswith(t)
    if p == k - 1: return w.endswith(t)
    return t in w
SCANS = {'13': [(1, 15, '91R'), (16, 24, '92L')], '55': [(1, 12, '239R')],
         '62': [(1, 14, '268R'), (15, 32, '269L'), (33, 49, '272R')]}
def where(letter):   # 0-based group index -> "scan Lnn.position"
    out = []
    for l in open(os.path.join(D, f'no{letter}-cipher.txt'), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        lab, *gs = l.split(); n = int(lab[1:])
        scan = next(s for a, b, s in SCANS[letter] if a <= n <= b)
        out += [f'{scan} {lab}.{i + 1}' for i in range(len(gs))]
    return out
key = {}
for l in open(os.path.join(D, 'key-stage1.tsv'), encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    g, t, c, ev = l.rstrip('\n').split('\t'); key[g] = (t, c, ev.split())
places = {g: [] for g in key}
for letter in ('55', '13', '62'):        # the order key-stage1.tsv lists its evidence in
    loc = where(letter)
    for l in open(os.path.join(D, f'no{letter}-align.tsv'), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        i, gs, ws, flag = l.rstrip('\n').split('\t')
        if flag not in ('K', 'c'): continue            # nulls and words with no group carry no evidence
        gs = gs.split(); w = ws.replace(' ', '')
        for p, g in enumerate(gs):
            if g in places:
                places[g].append((letter, w, loc[int(i) + p], ok(norm(key[g][0].strip('-')), w, p, len(gs))))
bad = 0
with open(os.path.join(D, 'key-places.tsv'), 'w', encoding='utf-8') as f:
    f.write('# The 122 values of key-stage1.tsv with every place each comes from (written by tools/places.py from the three stage-one alignments).\n')
    f.write('# place = letter, scan (NA 2.01.08 inv. 249), line and position in our transcription, the clerk\'s word there, and + where the value fits that word or - where it clashes.\n')
    f.write('# class as in key-stage1.tsv: X = fits at every occurrence (2 or more); X- = fits at 2 or more but clashes at least once; S = one occurrence, fixed between key words.\n')
    f.write('value\tkey\tclass\tplaces\n')
    for g, (t, c, ev) in key.items():
        ps = places[g]
        good = sum(x[3] for x in ps)
        cls = 'X' if good >= 2 and good == len(ps) else 'X-' if good >= 2 else 'S' if good == 1 else 'bad'
        if [f'{x[0]}:{x[1]}' for x in ps] != ev or cls != c:
            bad += 1; print('MISMATCH', g, t, c, ev, ps)
        f.write(f"{g}\t{t}\t{c}\t" + '; '.join(f"No {x[0]} {x[2]} {x[1]} {'+' if x[3] else '-'}" for x in ps) + '\n')
print(f'{len(key)} values, {sum(map(len, places.values()))} places; evidence and class as in key-stage1.tsv for {len(key) - bad} of {len(key)}')
