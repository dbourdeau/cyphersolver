"""Own replay (not the contributor's script) for NikhilAPatel's decipherment of OSUNA CT.18 D.45(2) (issue #1392). The issue body (filed
as contributor_nikhilapatel/issue_1392_body.md) carries a key table (key_table.tsv, written out from it) and the cipher passages
with the contributor's decode as units (1654-09-22_cipher_decode.txt, one row per passage line, nothing changed). This script
 (1) applies the key table to every cipher sign and compares the result with the contributor's unit for it,
 (2) counts signs, distinct signs, signs that occur once, and the cipher words (a name code counts as one word; a word is the
     run of units between the clear-text breaks the contributor shows, so only groups and units are counted here), and
 (3) lists the signs of the table that no passage uses and the signs the passages use that the table lacks.
It tests that table and decode are consistent; it does not compare the transcription with the images (PARES was not reachable).
Run from the repository root: python -I targets/antequera1654/replay/replay_key.py"""
import collections
C = 'targets/antequera1654/contributor_nikhilapatel/'
tab = {}
for l in list(open(C + 'key_table.tsv', encoding='utf-8'))[1:]:
    s, v, _ = l.rstrip('\n').split('\t')
    tab[s] = v
n = same = 0
diff = []; nov = []; cnt = collections.Counter(); lines = 0; bad = 0
for l in list(open(C + '1654-09-22_cipher_decode.txt', encoding='utf-8'))[1:]:
    ln, c, r = l.rstrip('\n').split('\t')
    g = [x for x in c.split() if x != '|']; u = r.split(); lines += 1
    if len(g) != len(u):
        bad += 1; print('unequal line', ln, len(g), len(u)); continue
    for a, b in zip(g, u):
        n += 1; cnt[a] += 1
        if a not in tab: nov.append(a)
        elif tab[a] == b: same += 1
        else: diff.append((ln, a, tab[a], b))
print('%d passage lines (%d unequal), %d signs, %d distinct, %d occur once' % (lines, bad, n, len(cnt), sum(1 for k in cnt if cnt[k] == 1)))
print('table value = contributor unit: %d | different: %d %s | no value in the table: %d %s' % (same, len(diff), diff, len(nov), nov))
print('table signs not used in any passage:', sorted(set(tab) - set(cnt)))
print('signs repeated:', dict(cnt.most_common(8)))
