"""Own replay (not the contributor's script) for NikhilAPatel's decipherment of catalogue 4018 (issue #1387). The issue body (filed
as contributor_nikhilapatel/issue_1387_body.md) carries a key table (key_table.tsv, written out from it), the cipher groups of the
letter of 9 April 1650 and of the letter of 28 April 1650 with the contributor's decode as units. This script
 (1) applies the key table to the groups of both letters and compares the result with the contributor's unit for each group
     (overbarred groups ~NN and (NN) are void and skipped; b and v are folded, since the b/v family stands for both),
 (2) counts the groups of each letter that have no value in the table, and
 (3) counts how many distinct groups of the 9 April letter also occur in the 28 April letter (the key source).
It tests that table and decode are consistent and that the 28 April letter covers the 9 April groups; it does not compare either
transcription with the images (PARES was not reachable). Run from the repository root:
python -I targets/grana1650/replay/replay_key.py"""
import collections
C = 'targets/grana1650/contributor_nikhilapatel/'
tab = {}
for l in list(open(C + 'key_table.tsv', encoding='utf-8'))[1:]:
    n, k, v = l.rstrip('\n').split('\t')
    tab[int(n)] = v
def fold(u):
    return u.lower().replace('v', 'b').replace('/', '')
def load(f):
    rows = []
    for l in list(open(C + f, encoding='utf-8'))[1:]:
        ln, c, r = l.rstrip('\n').split('\t')
        rows.append((ln, c.split(), r.split()))
    return rows
used = {}
for f in ('1650-04-09_cipher_decode.txt', '1650-04-28_cipher_decode.txt'):
    rows = load(f); n = same = diff = void = novalue = lines_bad = 0; nov = collections.Counter(); dif = collections.Counter()
    groups = set()
    for ln, c, r in rows:
        if len(c) != len(r):
            lines_bad += 1; continue
        for g, u in zip(c, r):
            if g.startswith('~') or g.startswith('('):
                void += 1; continue
            n += 1
            if not g.isdigit():
                novalue += 1; nov[g] += 1; continue
            groups.add(int(g))
            if int(g) not in tab:
                novalue += 1; nov[g] += 1
            elif fold(tab[int(g)]) == fold(u):
                same += 1
            else:
                diff += 1; dif[(g, tab[int(g)], u)] += 1
    used[f] = groups
    print('%s: %d lines (%d with unequal counts), %d groups counted (+%d overbarred void), distinct %d' % (f, len(rows), lines_bad, n, void, len(groups)))
    print('   table value = contributor unit: %d | different: %d %s | no value in the table: %d %s' % (same, diff, dict(dif.most_common(8)), novalue, dict(nov.most_common(8))))
a, b = used['1650-04-09_cipher_decode.txt'], used['1650-04-28_cipher_decode.txt']
print('distinct groups of the 9 April letter:', len(a), '| also in the 28 April letter:', len(a & b), '| only in the 9 April letter:', sorted(a - b))
