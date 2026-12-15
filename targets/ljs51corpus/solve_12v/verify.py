"""Verify 12v.8 and 12v.11 against the two verses of Abd al-Samad ibn al-Muadhdhal (Ashaar corpus, aldiwan / DCT Abu
Dhabi diwan poem 53826). Prints the sign->letter key, homophones, conflicts and group-length agreement.
12v.11: X = the grey ring sign in the gutter at the end of l.12 (not in the earlier eye inventory), read as ث."""
from collections import defaultdict
CASES = {
 '12v.8': ("S1 S2 S3 S4 S5 S6 | S7 S8 S3 S7 S3 | S5 S4 S9 S6 | S3 S10 S11 S12 S7 | S13 S12 S7 S5 | S10 S3 S6 S12 S7 | S7 S5 | S14 S12 S15 S5 | S15 S1 S2 S16 S17 S7",
           "تكلفني اذلال نفسي لعزها وهان عليها ان اهان لتكرما"),
 '12v.11': ("S1 S2 S3 S4 | S5 S4 | S6 S4 | S7 S8 S9 S3 S10 | S11 S12 S13 S13 | S6 S14 S15 | S6 S16 X | S7 | S10 S2 S4 S1 | S5 S4 S13 S17 | S9 S14",
           "تقول سل ال معروف يحيي ابن اكث م فقلت سليه رب"),
}
for cid, (cip, pt) in CASES.items():
    G = [g.split() for g in cip.split('|')]; W = pt.split()
    print(f'\n{cid}: {sum(map(len,G))} signs, {len(G)} groups; plaintext {sum(map(len,W))} letters, {len(W)} words')
    print('  group lengths', [len(g) for g in G]); print('  word lengths ', [len(w) for w in W])
    m = defaultdict(list); r = defaultdict(set)
    for g, w in zip(G, W):
        assert len(g) == len(w), (g, w)
        for s, c in zip(g, w): m[s].append(c); r[c].add(s)
    key = {s: max(set(v), key=v.count) for s, v in m.items()}
    agree = sum(v.count(key[s]) for s, v in m.items()); n = sum(len(v) for v in m.values())
    print(f'  one key per sign: {agree}/{n} signs agree ({100*agree/n:.1f}%)')
    print('  key:', ' '.join(f'{s}={key[s]}' for s in sorted(key, key=lambda x: (len(x), x))))
    print('  signs with two letters:', {s: v for s, v in m.items() if len(set(v)) > 1})
    print('  letters with two signs (homophones/variants):', {c: sorted(v) for c, v in r.items() if len(v) > 1})
