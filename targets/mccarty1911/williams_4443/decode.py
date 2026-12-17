"""Decode the four groups of catalogue 4443 with the Clave G.A. card of this target (key.tsv). Run from the repository root:
python targets/mccarty1911/williams_4443/decode.py
Adapted from the snippet in issue #2530 (willwilliams111); stdlib only."""
rows = [l.rstrip('\n').split('\t') for l in open('targets/mccarty1911/key.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')]
ga = {rl + c: v for r in rows[1:] for rl in r[0].split() for c, v in zip(rows[0][1:], r[1:])}

def dec(s, key):
    out, i = '', 0
    while i < len(s):
        if s[i:i + 2] in key:
            out += key[s[i:i + 2]]; i += 2
        else:
            out += '?'; i += 1
    return out

for g in ['GATHINKBCB', 'BTFCOZBGQT']:
    print(g, dec(g, ga))
