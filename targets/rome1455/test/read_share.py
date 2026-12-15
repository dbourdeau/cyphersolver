"""Share of each letter read, by layer. For every value-bearing sign position (dividers 'sl' and points 'dot' excluded),
count it as read when the letter the agreed reading (reading2/<rec>_reading2.md) has at that place equals the value
the layer gives the sign. Alignment of decode and reading letters: difflib, letters only, u/v and i/j merged.
Layers: A = frozen R5523 key; C = A + post-freeze values graded sure/probable in reading2/VALUES.md (section 1,
'+' as null); G = C + the further values graded sure/probable in VALUES.md sections 2-3."""
import re, csv, difflib, json
from transfer_test import load_tokens

key = {r['shape']: r['value_majority'] for r in csv.DictReader(open('shape_key_R5523.tsv'), delimiter='\t')}
C = {'8': 'e', '1': 'g', 'gl': 'r', 'gam': 't', 'gam^': 't', 'f': 'q', '+': '', 'r': 'g', 'dia': 'q', 'dot': ''}
G = dict(C); G.update({'x': 'o', 'p+': 'm', 'k': 'g', 'k^': 'g', 'B^': 's', 'a': 'a', 'p': 't', 'H': '', 'phi': ''})


def seq(toks, layer):
    out, k = [], 0
    while k < len(toks):
        t = toks[k]
        if t in ('sl', 'dot'):
            k += 1; continue
        nxt = toks[k + 1] if k + 1 < len(toks) else None
        if layer != 'A' and t == '2' and nxt == 'o':
            out.append('u'); out.append(''); k += 2; continue
        if layer == 'G' and t == '2' and nxt == 'w':
            out.append('u'); out.append('i' if False else ''); k += 2; continue
        if layer == 'G' and t == '2':
            out.append('b'); k += 1; continue
        m = {'A': {}, 'C': C, 'G': G}[layer]
        v = m.get(t, key.get(t, '?'))
        out.append(v if v not in ('·',) else '')
        k += 1
    return out


def reading_letters(rec):
    rows = [l for l in open(f'reading2/{rec}_reading2.md') if re.match(r'\| L\d+', l)]
    txt = ' '.join(r.split('|')[2] for r in rows)
    txt = re.sub(r'\[-[^\]]*\]', '', txt)
    txt = re.sub(r'\[\.\.\.\d*\]', '#', txt)
    txt = txt.replace('[', '').replace(']', '').lower()
    txt = txt.replace('v', 'u').replace('j', 'i').replace('y', 'i')
    return re.sub('[^a-z#]', '', txt)


def norm(s):
    return s.replace('v', 'u').replace('j', 'i')


res = {}
for rec in ['R5535', 'R5537', 'R5520', 'R5541']:
    toks = load_tokens(f'{rec}_settled.txt', drop=())
    npos = sum(1 for t in toks if t not in ('sl', 'dot'))
    rd = reading_letters(rec)
    res[rec] = {'value_positions': npos}
    for layer in ('A', 'C', 'G'):
        dec = norm(''.join(x if x else '' for x in seq(toks, layer)))
        sm = difflib.SequenceMatcher(None, dec, rd, autojunk=False)
        m = sum(b.size for b in sm.get_matching_blocks())
        res[rec][layer] = round(m / npos, 3)
json.dump(res, open('READ_SHARE.json', 'w'), indent=1)
print(json.dumps(res, indent=1))
