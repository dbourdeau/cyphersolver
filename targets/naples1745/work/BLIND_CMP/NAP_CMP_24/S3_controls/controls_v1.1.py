# NAP-CMP-24 step 3 controls v1.1 (from NAP-CMP-23 controls_v1.0.py; changes: N1 inputs, R8093 P2 per line, blind-only page R8092 P1 on its own line; argv[1] = module, argv[2] = suffix). Metric as in every stage: mean log-prob per character of the decoded cipher words under lang model it-cinquecento.
# Run log: run 1 built R8093 P2 as one stream on the blind side (page name kept its newline), 871 units against 870 in read_figures; fixed (strip newline) and re-run; run 2 is the result.
# Blind words are rebuilt from the stamped S3_decode files (blind_tokenised_A_<suffix>.txt through the record's frozen decoder; blind_rawformat_<suffix>.txt digits through common2.parse for B/C).
# 5,000 class-preserving key shuffles (values permuted among 2-digit groups and among 4-digit groups) at seed 20261112 and at seed 7, on the blind decode.
# Our first-pass true score is given beside it (same metric, frozen transcription). python3 -I controls_v1.1.py nap v1.1
from pathlib import Path
_HERE = Path(__file__).resolve().parent
import sys, os, re, json, random, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'S1_align')); import importlib; nap = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else 'nap')
SUF = sys.argv[2] if len(sys.argv) > 2 else 'v1.1'
sys.path.insert(0, str(_HERE.parents[5])); from lang import lm
os.chdir(HERE)
m = lm.load('it-cinquecento')
def load(path, keypath, name):
    sys.argv = [path, keypath]; sys.path.insert(0, os.path.dirname(path))
    spec = importlib.util.spec_from_file_location(name, path); mm = importlib.util.module_from_spec(spec); spec.loader.exec_module(mm)
    sys.path.pop(0); return mm
DEC = {}
def decoder(rec):
    s, key, raw, dec, tx, role = nap.REC[rec]
    if dec not in DEC: DEC[dec] = load(dec, nap.KEYS[key], 'dec%d' % len(DEC))
    return DEC[dec]
SD = os.path.join(HERE, '..', 'S3_decode')
def blind_tok_file(rec):
    out = []; on = False
    for ln in open(os.path.join(SD, 'blind_tokenised_A_%s.txt' % SUF), encoding='utf-8'):
        if ln.startswith('#'): continue
        if ln.startswith('['): on = ln[1:].split()[0] == rec
        if on: out.append(ln)
    p = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'napctl24_%s.txt' % rec); open(p, 'w').write(''.join(out)); return p
def blind_bc_digits(rec):
    pages = []; on = False
    for ln in open(os.path.join(SD, 'blind_rawformat_%s.txt' % SUF), encoding='utf-8'):
        if ln.startswith('#'): continue
        if ln.startswith('['):
            on = ln[1:].split()[0] == rec; pg = ln.split('|')[-1].strip(' ]\n')
            if on: pages.append([]) if not (rec == 'R8093' and pg == 'P2') else pages.append(None)
            perline = on and rec == 'R8093' and pg == 'P2'; continue
        if on:
            dg = re.sub(r'[^0-9]', '', re.sub(r'\{[^}]*\}', '', ln))
            if perline: pages.append([dg])
            else: pages[-1].append(dg)
    return [''.join(p) for p in pages if p is not None]  # R8093 P2: one entry per line, as common2.words_of
def text(ws, k): return ' '.join(x for x in (''.join((k.get(c) or '') for c in w).lower() for w in ws) if x)
def score(ws, k):
    t = lm.norm(text(ws, k), 'early'); return m.per_char(t) if len(t) > 3 else -9
def shuffled_key(key, rng):
    k2 = [c for c in key if len(c) == 2]; k4 = [c for c in key if len(c) == 4]
    v2 = [key[c] for c in k2]; v4 = [key[c] for c in k4]; rng.shuffle(v2); rng.shuffle(v4)
    k = dict(zip(k2, v2)); k.update(zip(k4, v4)); return k
import hashlib
for k, p in nap.KEYS.items(): assert hashlib.sha256(open(p, 'rb').read()).hexdigest() == nap.KEY_SHA[k], 'hash commitment fails for ' + k
EXTRA = [h[1:].split()[0] for h in open(os.path.join(SD, 'blind_tokenised_A_%s.txt' % SUF), encoding='utf-8') if h.startswith('[') and 'blindonly' in h.split()[0]]
res = {}
for rec in nap.ORDER + EXTRA:
    base = rec.split('-')[0]
    s, key, raw, decp, tx, role = nap.REC[base]
    d = decoder(base); K = d.key
    if s == 'A':
        p = blind_tok_file(rec)
        wb = [[c[1] for c in x[1]] for h, u in d.parse(p) for x in d.words(u) if x[0] == 'w']; os.remove(p)
        wo = [[c[1] for c in x[1]] for h, u in d.parse(tx) if h[1:].split()[0] == rec for x in d.words(u) if x[0] == 'w'] if rec == base else []
    else:
        import common2
        wb = [[g for g in w if '!' not in g] for pg in blind_bc_digits(rec) for w in common2.parse(pg)]; wb = [w for w in wb if w]
        wo = [[g for g, v in w if '!' not in g] for w in d.units(rec, skip_damaged=False)]; wo = [w for w in wo if w]
    tb = score(wb, K); to = score(wo, K) if wo else None
    out = {'role': role, 'key': key, 'blind_true': round(tb, 4), 'ours_true': round(to, 4) if to is not None else None, 'blind_units': sum(len(w) for w in wb)}
    for seed in (20261112, 7):
        rng = random.Random(seed); sc = [score(wb, shuffled_key(K, rng)) for _ in range(5000)]
        out['key_shuffle_seed_%d' % seed] = {'n': 5000, 'max': round(max(sc), 4), 'mean': round(sum(sc) / len(sc), 4), 'n_ge_true': sum(1 for x in sc if x >= tb), 'rank_of_true': 1 + sum(1 for x in sc if x > tb)}
    res[rec] = out; print(rec, json.dumps(out), flush=True)
json.dump(res, open('controls_%s.json' % SUF, 'w'), indent=1)
