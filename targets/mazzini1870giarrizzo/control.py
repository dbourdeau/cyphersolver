"""Control: does a random key text read as well as the real one? For each key (Byron, Foscolo), shuffle the letters
inside each key line (same line lengths, same letters) and decode every group again; count the cipher words that come out
exactly as the reading has them (holes and marked words excluded; a final '.' ignored). 2000 shuffles, seed 1870.
Also: the same count with Manzoni's printed line VI ('Sguardo', with the S), to show that Mazzini's 'Guardo' is
forced by the groups, not chosen to fit. Run: python control.py"""
import importlib.util, random, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py"); rp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rp)
base = rp.key()
mech = dict(rp.mechanical()); read = rp.reading()
pairs = []
rg = [l.split('\t') for l in (HERE / 'reading_groups.tsv').read_text(encoding='utf-8').splitlines()[2:]]
flat = [(lab, w) for lab, words in mech.items() for w in words]
assert len(rg) == len(flat)
for (lab, w), (_, _, r) in zip(flat, rg):
    r = r.lower().replace(' ', '').rstrip('.')
    if '[' in r or '#' in r: continue
    pairs.append((lab, w, r))
def score(table, labs=None):
    n = 0
    for lab, w, r in pairs:
        if labs and lab not in labs: continue
        n += ''.join((table.get(u) or '#') for u, _ in w) == r
    return n
def shuffled(rng):
    t = dict(base); by = {}
    for u in base:
        k, l, p = u.split('.'); by.setdefault((k, l), []).append(u)
    for us in by.values():
        vals = [base[u] for u in us]; rng.shuffle(vals); t.update(zip(us, vals))
    return t
rng = random.Random(1870)
real = score(base)
null = [score(shuffled(rng)) for _ in range(2000)]
print(f"all letters: {real}/{len(pairs)} exact words with the real keys; 2000 shuffled keys: mean {sum(null)/len(null):.2f}, max {max(null)}, >= real: {sum(x>=real for x in null)}")
alt = dict(base)
line6 = "sguardocercandoilciel"
for p, c in enumerate(line6, 1):
    if f"M.6.{p}" in alt or p <= len(line6): alt[f"M.6.{p}"] = c
print(f"with Manzoni's printed 'Sguardo' as line VI: {score(alt)} exact words (real key {real})")
for lab in mech:
    n = sum(1 for l, _, _ in pairs if l == lab)
    print(f"  {lab}: {score(base, [lab])}/{n}")
