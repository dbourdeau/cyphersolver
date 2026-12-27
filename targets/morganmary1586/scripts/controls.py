"""Controls for MQS-CMP-02 held-out block (copied from MQS-CMP-01b controls_b.py, logic unchanged). python3 -I controls.py key transcription ref decoder.py
Score = difflib ratio between decoded letter string and reference letter string (decoder's normalisation).
(a) key shuffles: values permuted among one-letter labels only (word codes, nulls, nomenclator fixed), 5,000 at seed 20261112 and 7;
(b) shuffled ciphertext: token order of the block permuted, real key, 5,000 at each seed. Reports rank of the real score."""
import sys, random, importlib.util, difflib
sys.argv = [sys.argv[4], sys.argv[1], sys.argv[2], sys.argv[3]] + sys.argv[5:]
spec = importlib.util.spec_from_file_location('d', sys.argv[0]); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
toks = d.segs['H']; ref = d.norm(d.refs['H'])
def dec(tokens, key):
    out = []
    for t in tokens:
        if t == 'UNR' or t.startswith('UNK'): continue
        v = key.get(t)
        if v in (None, '?', 'null'): continue
        out.append(d.norm(v))
    return ''.join(out)
def score(s): return difflib.SequenceMatcher(None, s, ref, autojunk=False).ratio()
real = score(dec(toks, d.key)); print(f'real score: {real:.4f}  (tokens {len(toks)}, ref letters {len(ref)})')
let = [k for k, v in d.key.items() if len(v) == 1 and v.isalpha()]
for sd in (20261112, 7):
    r = random.Random(sd); best = 0; ge = 0; tot = 0
    for _ in range(5000):
        v = [d.key[k] for k in let]; r.shuffle(v); k2 = dict(d.key); k2.update(zip(let, v))
        z = score(dec(toks, k2)); best = max(best, z); ge += z >= real; tot += z
    print(f'key shuffles seed {sd}: mean {tot/5000:.4f}; best of 5000 {best:.4f}; at or above real {ge} (real rank {ge+1} of 5001)')
for sd in (20261112, 7):
    r = random.Random(sd); best = 0; ge = 0; tot = 0
    for _ in range(5000):
        t2 = toks[:]; r.shuffle(t2); z = score(dec(t2, d.key)); best = max(best, z); ge += z >= real; tot += z
    print(f'shuffled ciphertext seed {sd}: mean {tot/5000:.4f}; best of 5000 {best:.4f}; at or above real {ge} (real rank {ge+1} of 5001)')
# AI-checked; no person has checked this by hand.
