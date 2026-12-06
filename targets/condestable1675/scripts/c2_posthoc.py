"""Post hoc diagnostic (not a test): the C2 char score of key v2 on 25 Oct 1673 with the reference cut where the
held-out cipher ends ("... no puedo conformarme"). Run from the repository root: python3 -I targets/condestable1675/scripts/c2_posthoc.py"""
import sys, random
sys.path.insert(0, 'tools/holdout'); import measure as M
V = 'targets/condestable1675/verification/'
key = M.load_key(V + 'key_v2.tsv'); groups = open(V + 'holdout_v2.txt').read().split()
ref = M.norm(open(V + 'reference_v2.txt').read())
cut = ref[:ref.index('nopuedoconformarme') + len('nopuedoconformarme')]
dec = ''.join(''.join(r) for r in M.runs_of_values(groups, key))
used = [c for c in key if c in set(groups)]; values = [key[c] for c in used]
for name, r in (('full reference (as frozen)', ref), ('reference cut at the end of the held-out cipher', cut)):
    s = M.score_char(groups, key, r); rng = random.Random(16731025); ctl = []
    for _ in range(200):
        sh = values[:]; rng.shuffle(sh); k2 = dict(key); k2.update(zip(used, sh)); ctl.append(M.score_char(groups, k2, r))
    print(f'{name}: reference {len(r)} letters, decoded {len(dec)}; char {s:.4f}; best control {max(ctl):.4f}')
