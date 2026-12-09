"""Own replay (not the contributor's script): compare the contributor's System 1 table with KEY_v10 of this target,
and re-apply it to the contributor's transcription of image 328. Run from the repository root:
python -I targets/bonde1676/contributor_kvant/replay/compare_keys.py"""
import collections
H = 'targets/bonde1676/'
ours = {}
for l in open(H + 'despatches/keys/KEY_v10.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if not l.startswith('#') and p[0].isdigit():
        ours[int(p[0])] = p[1]
th = {}
for l in list(open(H + 'contributor_kvant/nyckel_sys1.tsv', encoding='utf-8'))[1:]:
    p = l.rstrip('\n').split('\t')
    if p[0].isdigit():
        th[int(p[0])] = p[1]
both = [n for n in th if n in ours]
agree = [n for n in both if th[n] == ours[n]]
print('KEY_v10 values', len(ours), '| contributor values', len(th), '| shared', len(both), '| same value', len(agree))
print('differ:', ', '.join('%d %s/%s' % (n, th[n], ours[n]) for n in both if th[n] != ours[n]))
L = collections.OrderedDict()
for l in list(open(H + 'contributor_kvant/transcriptions/R0003797_00328.tsv', encoding='utf-8'))[1:]:
    p = l.rstrip('\n').split('\t')
    if p[1] == 'CH':
        L.setdefault(p[0], []).append(p[2])
tot = nov = 0
for k, v in L.items():
    for n in v:
        tot += 1
        nov += (not n.isdigit()) or int(n) not in th or th[int(n)] == ''
print('image 328: cipher tokens', tot, 'without a value in the contributor key', nov)
