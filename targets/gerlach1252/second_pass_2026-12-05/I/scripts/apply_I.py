"""apply_I.py (apply_F.py with I paths; unknown units also cover BLIND '#' tokens): write BLIND_I_pass2.tsv = frozen first-pass I/BLIND.tsv with IMAGE_CHECK_I.tsv applied.
IMAGE_CHECK_I.tsv rows: page line idx old new class note crop; idx = 0-based index among lettered sign tokens of the line
(dividers , = ; : . and {..} [..] # are not counted). new '-' deletes the sign; a space-separated new inserts several."""
import collections
W = '/home/claude/gsp/I'
rows = [l.rstrip('\n').split('\t') for l in open(f'{W}/first_pass/BLIND.tsv', encoding='utf-8')]
hdr, body = rows[0], [r + [''] * (5 - len(r)) for r in rows[1:] if any(x.strip() for x in r)]
R = [l.rstrip('\n').split('\t') for l in open(f'{W}/IMAGE_CHECK_I.tsv', encoding='utf-8') if l.strip()][1:]
plan = collections.defaultdict(dict)
for p, ln, i, old, new, cls, note, crop in R:
    plan[(p, ln)][int(i)] = (old, new)
NL = {',', '=', ';', ':', '.', '#'}
# unknown units (judged-N signs with no lettered token, BLIND '[...]', '[...2]', '#'): IMAGE_CHECK_I_unknown.tsv, new '-' deletes
UNK = {(f[0], f[1]): f[3] for f in (l.rstrip('\n').split('\t') for l in open(f'{W}/IMAGE_CHECK_I_unknown.tsv', encoding='utf-8').readlines()[1:] if l.strip())}
edits = 0
for r in body:
    ch = plan.get((r[0], r[1]), {})
    if not ch and (r[0], r[1]) not in UNK: continue
    out, k = [], 0
    for t in r[2].split():
        if (t.startswith('[...') or t == '#') and (r[0], r[1]) in UNK:
            new = UNK.pop((r[0], r[1]))
            if new != t: edits += 1
            if new != '-': out += new.split()
            continue
        if t in NL or t.startswith('{') or t.startswith('['):
            out.append(t); continue
        if k in ch:
            old, new = ch.pop(k)
            assert t == old, (r[0], r[1], k, t, old)
            if new != old: edits += 1
            if new != '-': out += new.split()
        else:
            out.append(t)
        k += 1
    assert not ch, (r[0], r[1], ch)
    r[2] = ' '.join(out)
open(f'{W}/BLIND_I_pass2.tsv', 'w', encoding='utf-8').write('\n'.join('\t'.join(x[:5]) for x in [hdr] + body) + '\n')
assert not UNK, UNK
print('rows', len(R), 'token edits', edits, dict(collections.Counter(x[5] for x in R)))
