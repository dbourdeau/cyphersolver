"""REPLAY of scripts/run_mesure.py (NOT the official measurement, which was a single run: sortie/mesure.json).
Same code, same parameters, same seeds; only the output path differs (replay/mesure.json). python3 -I -B scripts/replay_mesure.py
Written by the packager of this folder; not covered by the PREREG hashes."""
import sys, os, json, hashlib, datetime, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import align_lib as a

ROOT = a.ROOT
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
exp = open(os.path.join(ROOT, "PREREG.sha256")).read().split()[0]
assert sha(os.path.join(ROOT, "PREREG.md")) == exp, "PREREG modifié"
os.makedirs(os.path.join(ROOT, "replay"), exist_ok=True)
out_json = os.path.join(ROOT, "replay", "mesure.json")   # replay: the official run wrote sortie/mesure.json
assert not os.path.exists(out_json), "replay déjà exécuté"
assert max(a.load_lines(range(1, 12))) == 11

ALPHA, BETA, SWEEPS, NSEEDS, MINSUP = 0.2, 2.0, 25, 30, 1
train = a.load_lines(range(1, 12))
test = a.load_lines(range(12, 15))
sc, sd, m = a.best_fit(train, ALPHA, BETA, range(1, NSEEDS + 1), SWEEPS)
lexfull = m.lexicon(MINSUP)
lex = {n: v[0] for n, v in lexfull.items()}

ntok = sum(len(t) for t, _ in test.values())
nj = sum(1 for t, _ in test.values() for x in t if x is a.JOKER)
good, predl, ncov, nnonj = a.evaluate(lex, test)
M = good / predl
C = ncov / ntok
per_line = {}
for lid, tl in test.items():
    g, p, c, n = a.evaluate(lex, {lid: tl}); per_line[lid] = dict(good=g, pred=p, covered=c, nonjoker=n)

perm = []
for w in range(1, 201):
    g, p, _, _ = a.evaluate(lex, test, perm=a.permuted_lexicon(lex, w))
    perm.append(g / p if p else 0.0)

ids = sorted(train)
shifted = {i: (train[i][0], train[ids[(k + 1) % len(ids)]][1]) for k, i in enumerate(ids)}
shift = []
for w in range(1, 51):
    _, _, m2 = a.best_fit(shifted, ALPHA, BETA, range(1000 + NSEEDS * w + 1, 1000 + NSEEDS * (w + 1) + 1), SWEEPS)
    lex2 = {n: v[0] for n, v in m2.lexicon(MINSUP).items()}
    g, p, _, _ = a.evaluate(lex2, test)
    shift.append(g / p if p else 0.0)

allw = perm + shift
res = dict(time_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           params=dict(alpha=ALPHA, beta=BETA, sweeps=SWEEPS, nseeds=NSEEDS, minsup=MINSUP, best_seed=sd, train_logscore=sc),
           n_tokens_test=ntok, n_jokers_test=nj, n_nonjoker_test=nnonj, n_covered=ncov, lex_size=len(lex),
           C=C, M_reel=M, letters_good=good, letters_pred=predl, per_line=per_line,
           M_perm=perm, M_shift=shift,
           perm=dict(max=max(perm), mean=statistics.mean(perm), p95=sorted(perm)[189]),
           shift=dict(max=max(shift), mean=statistics.mean(shift)),
           max_all=max(allw), n_witness_ge_real=sum(1 for x in allw if x >= M),
           criterion_initial=dict(ok=(M >= 0.85 and M >= max(allw) + 0.30 and C >= 0.40)))
with open(out_json, "x") as f:
    json.dump(res, f, indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ("M_perm", "M_shift")}, indent=1))
