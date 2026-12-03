"""Decode of the second pass (4 Dec 2026): frozen TRANSCRIPTION.tsv + the 1 Dec 2026 layer + the 4 Dec 2026 layer,
with the frozen KEY.tsv. Nothing frozen is edited. Run from targets/ostermann1737/:
    python second_pass_2026-12-04/decode_secondpass.py > second_pass_2026-12-04/DECODE_secondpass.txt
"""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
T = HERE.parent if (HERE.parent / 'KEY.tsv').exists() else pathlib.Path(sys.argv[1])

key = {r['label']: r['value'] for r in csv.DictReader(open(T / 'KEY.tsv', encoding='utf-8'), delimiter='\t')}


def rows(path):
    return [l.rstrip('\n').split('\t') for l in open(path, encoding='utf-8') if l.strip() and not l.startswith('#')]


tx = {}
for r in rows(T / 'TRANSCRIPTION.tsv')[1:]:
    toks = r[2].split(' ')
    groups, cur, tail = [], [], []
    for t in toks:
        if t == '|':
            groups.append(cur); cur = []
        else:
            cur.append(t)
    groups.append(cur)
    tx[int(r[1])] = groups

def sign_tokens(g):
    """indices of sign tokens in a group (brace text and marks excluded)"""
    out, inbrace = [], False
    for i, t in enumerate(g):
        if t.startswith('{'):
            inbrace = not t.endswith('}')
            continue
        if inbrace:
            inbrace = not t.endswith('}')
            continue
        out.append(i)
    return out

# layer of 1 Dec 2026: S03 -> S04 at four places
for r in rows(T / 'transcription_corrections_2026-12-01.tsv')[1:]:
    line, grp, sg, old, new = int(r[0]), int(r[1]), int(r[2]), r[3], r[4]
    g = tx[line][grp - 1]; i = sign_tokens(g)[sg - 1]
    assert g[i].rstrip('?') == old, (line, grp, sg, g[i], old)
    g[i] = new

# layer of 4 Dec 2026 (applied right to left within a group so indices hold)
lay = rows(HERE / 'transcription_corrections_2026-12-04_secondpass.tsv')[1:]
for r in sorted(lay, key=lambda r: (int(r[0]), int(r[1]), -(999 if r[2] == 'end' else int(r[2])))):
    line, grp, sg, op, old, new = int(r[0]), int(r[1]), r[2], r[3], r[4], r[5]
    g = tx[line][grp - 1]
    if op == 'mark_to_sign':
        s = ' '.join(g); assert s.endswith(old), (line, grp, s, old)
        n = len(old.split(' '))
        del g[-n:]; g.append(new + '^')          # ^ = written above the line
    else:
        i = sign_tokens(g)[int(sg) - 1]
        assert g[i] == old, (line, grp, sg, g[i], old)
        if op == 'delete':
            del g[i]
        else:
            g[i] = new

def dec(t):
    if t.startswith('{'):
        return t
    if t == '[...]':
        return '[...]'
    lab = t.rstrip('?^')
    v = key[lab]
    return v

def render(g):
    out, inbrace = [], False
    for i, t in enumerate(g):
        if t.startswith('{') or inbrace:
            inbrace = not t.endswith('}')
            out.append(t + (' ' if t.endswith('}') else ' '))
        else:
            out.append(dec(t))
    return ''.join(out).strip()


print('# second-pass decode (4 Dec 2026): TRANSCRIPTION.tsv + 1 Dec layer + 4 Dec layer, frozen KEY.tsv; / = divider, // = flourish')
n = 0
for line in sorted(tx):
    words = []
    for g in tx[line]:
        words.append(render(g))
        n += sum(1 for i in sign_tokens(g) if g[i] != '[...]' and key[g[i].rstrip('?^')] not in ('/', '//'))
    print(f'{line:2d}\t' + ' '.join(words))
print(f'# letter signs: {n}')
