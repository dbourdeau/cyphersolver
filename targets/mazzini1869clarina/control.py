"""Control: does a random key text read as well as the real one? For each key (Byron, Foscolo), shuffle the letters
inside each key line (same line lengths, same letters) and decode every group again; count the cipher words that come out
exactly as the reading has them (holes and marked words excluded; a final '.' ignored). 2000 shuffles, seed 1870.
Also: Berchet's second key, I profughi di Parga, named in the same 1870 letter for another correspondent, is not
tested (no text loaded); the shuffle is the control. Run: python control.py"""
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
for lab in mech:
    n = sum(1 for l, _, _ in pairs if l == lab)
    print(f"  {lab}: {score(base, [lab])}/{n}")
