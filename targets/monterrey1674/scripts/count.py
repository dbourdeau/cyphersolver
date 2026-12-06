"""Counts quoted in NOTES.md and profile.json, recomputed from the files of this folder.
Usage (from the target folder): python3 -I scripts/count.py"""
import ast, json, re
def key(p):
    k = {}
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        c, v = l.rstrip('\n').split('\t')[:2]; k[c] = v
    return k
k1, k2, k3 = key('verification/key_v1.tsv'), key('verification/key_v2.tsv'), key('key.tsv')
print(f'key v1: {len(k1)} codes, {sum(1 for v in k1.values() if v == "")} nulls; key v2: {len(k2)} codes, {sum(1 for v in k2.values() if v == "")} nulls; key v3 (key.tsv): {len(k3)} codes, {sum(1 for v in k3.values() if v == "")} nulls')
for t, k, n in (('H1', k1, 'v1'), ('H2', k2, 'v2'), ('H3', k3, 'v3')):
    g = [x for x in open(f'verification/holdout_{n}.txt').read().split() if x != '|']
    ink = [x for x in g if x in k]
    nik = [x for x in g if x != '?' and x not in k]
    R = json.load(open(f'verification/RESULT_{n}.json'))
    ref = len(open(f'verification/reference_{n}.txt').read().strip())
    print(f'{t}: {len(g)} groups, {g.count("?")} illegible, {len(ink)} with a code in key {n} ({sum(1 for x in ink if k[x] == "")} nulls), '
          f'{len(nik)} groups / {len(set(nik))} codes not in the key; reference {ref} letters; score {R["score"]}, best control {R["controls"]["best"]}, '
          f'mean {R["controls"]["mean"]}, z {R["z"]}, {R["verdict"]}')
rows = [('9 May', '0509'), ('29 Jun', '0629'), ('about 16 Sep, f. 174', '0916_f174'), ('16 Sep, ff. 176-177', '0916_f176'),
        ('April, probably 27th', '04xx'), ('September, day lost, f. 247', '09xx_f247'), ('23 Sep, copy 2 (f. 262)', '0923_copy2'),
        ('29 Apr, end of the letter, image 343R', 'undated_343R'),
        ('1 Sep, French memorandum, f. 291', '0901'), ('May, f. 332 (inventory: 5 May)', '0505')]
tot = dict(groups=0, decoded=0, strict=0, dep=0, unread=0)
print('letter | groups | strict decode | strict words | words with a departure | unread stretches | read share')
for label, f in rows:
    c = ast.literal_eval(open(f'decryption/{f}.txt').read().splitlines()[1].split('counts: ', 1)[1])
    r = open(f'reading/{f}_reading.md', encoding='utf-8').read()
    m = re.search(r'\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|', r)
    if m:
        s, d, u = int(m.group(7)), int(m.group(8)), int(m.group(9))
    else:
        s, d, u = (int(re.search(rf'\| {x} \(mine\) \| (\d+) \|', r).group(1)) for x in ('strict words', 'words with a departure', 'unread stretches'))
    tot['groups'] += c['groups']; tot['decoded'] += c.get('decoded', 0); tot['strict'] += s; tot['dep'] += d; tot['unread'] += u
    print(f'{label} | {c["groups"]} | {c.get("decoded", 0)} | {s} | {d} | {u} | {s / (s + d + u):.3f}')
w = tot['strict'] + tot['dep'] + tot['unread']
print(f'total | {tot["groups"]} | {tot["decoded"]} ({tot["decoded"] / tot["groups"]:.3f}) | {tot["strict"]} | {tot["dep"]} | {tot["unread"]} | {tot["strict"] / w:.3f} '
      f'(every departure and unread stretch counted as one hole word; {w} words)')
