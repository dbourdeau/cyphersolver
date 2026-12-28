"""98v.10: could S15 and S17 both be dal? How often does LJS 51 give one letter two signs when the letter occurs exactly twice in a cipher
(and how often for dal / tha)? From sign_catalogue.json (keyed ciphers only)."""
import json, collections
d = json.load(open('targets/ljs51corpus/sign_catalogue.json', encoding='utf8'))['chains']
two = collections.Counter(); per = collections.defaultdict(collections.Counter); both = []
for cid, shapes in d.items():
    L = collections.defaultdict(list)
    for lab, s in shapes.items():
        for c, k in s.get('letters', {}).items(): L[c] += [lab] * k
    for c, v in L.items():
        if len(v) == 2:
            two[len(set(v))] += 1; per[c][len(set(v))] += 1
    D, T = set(L.get('د', [])), set(L.get('ث', []))
    if D and T: both.append((cid, bool(D & T)))
print('letters occurring twice: one sign', two[1], 'two signs', two[2], f'= {two[2]/sum(two.values()):.1%}')
print('dal:', dict(per['د']), 'tha:', dict(per['ث']))
print('ciphers with both dal and tha:', len(both), 'sharing a sign:', [c for c, x in both if x])
