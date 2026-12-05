"""Own replay (not the contributor's script). Applies the contributor's System 2 table (contributor_kvant/nyckel_sys2.tsv)
(1) to the contributor's transcription of 114 left and (2) to this folder's transcriptions (Dudout, pass 3 for 114 left,
pass 4 for 113 right L01-L18), and compares the two transcriptions of 114 left. Run from the repository root:
python -I targets/bonde1675code246/contributor_kvant/replay/replay_sys2.py"""
import collections, difflib
H = 'targets/bonde1675code246/'
key = {}
for l in list(open(H + 'contributor_kvant/nyckel_sys2.tsv', encoding='utf-8'))[1:]:
    p = l.rstrip('\n').split('\t')
    if p[0].isdigit():
        key[int(p[0])] = p[1]
def dec(nums):
    return ''.join(key.get(int(n), '?') if n.isdigit() else '?' for n in nums)
mine = collections.OrderedDict()
for l in list(open(H + 'contributor_kvant/transcriptions/R0003797_00114.tsv', encoding='utf-8'))[1:]:
    p = l.rstrip('\n').split('\t')
    if p[1] == 'CH':
        mine.setdefault(p[0], []).append(p[2])
dud = {}
for l in open(H + 'transcriptions/114L_G01-G32_pass3_final.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    dud['L' + p[0][1:]] = p[1].split('.')
tot = eq = 0
for k, v in mine.items():
    sm = difflib.SequenceMatcher(None, v, dud[k], autojunk=False)
    eq += sum(b.size for b in sm.get_matching_blocks())
    tot += max(len(v), len(dud[k]))
print('114 left: two transcriptions agree on %d of %d numbers (%.4f)' % (eq, tot, eq / tot))
print('--- 114 left, contributor transcription')
for k, v in mine.items():
    print(k, dec(v))
print('--- 114 left, Dudout pass 3')
for k, v in dud.items():
    print(k, dec(v))
print('--- 113 right L01-L18, Dudout pass 4')
for l in open(H + 'transcriptions/113R_L01-L18_pass4_final.tsv', encoding='utf-8'):
    p = l.split('\t')
    print(p[0], dec(p[1].split('.')))
