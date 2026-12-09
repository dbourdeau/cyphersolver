"""Mesure objective d'un décalage Slater sur une transcription.
measure.py vocab.json hill1910.txt transcription.txt K [--witnesses N --seed S] [--top 3000]
Candidats-code = mots de la transcription ABSENTS du vocabulaire de Hill 1910 (Highways of Progress, OCR archive.org)
  et dont le n° Slater est connu (exact, sinon après retrait d'un suffixe s/es/ed/ing/ly).
Succès = mot à n−K (mod 25000) présent parmi les TOP mots les plus fréquents de Hill 1910.
S = succès / candidats (n° décodé absent du vocabulaire OCR = échec)."""
import json, sys, re, os, random, collections, argparse
ap = argparse.ArgumentParser(); ap.add_argument('vocab'); ap.add_argument('corpus'); ap.add_argument('trans'); ap.add_argument('K', type=int)
ap.add_argument('--witnesses', type=int, default=0); ap.add_argument('--seed', type=int, default=0); ap.add_argument('--top', type=int, default=3000)
ap.add_argument('--verbose', action='store_true')
a = ap.parse_args()
v = {int(k): w for k, w in json.load(open(a.vocab)).items()}
pp = os.path.join(os.path.dirname(a.vocab), 'vocab_patch.json')
if os.path.exists(pp): v.update({int(k): w for k, w in json.load(open(pp)).items()})
r = {}
for n, w in sorted(v.items()): r.setdefault(w, n)
cw = re.findall(r"[a-z]+", open(a.corpus, encoding='utf-8', errors='replace').read().lower())
freq = collections.Counter(cw); allc = set(freq); top = {w for w, _ in freq.most_common(a.top)}
toks = [t.lower() for t in re.findall(r"[A-Za-z][A-Za-z'\-]*", open(a.trans).read())]
def num(t):
    if t in r: return r[t]
    for suf in ('s', 'es', 'ed', 'ing', 'ly'):
        if t.endswith(suf) and t[:-len(suf)] in r: return r[t[:-len(suf)]]
    return None
cands = []; excl = []
for t in toks:
    if t in allc: continue
    n = num(t)
    (cands if n is not None else excl).append((t, n))
def score(K):
    ok = [(t, v.get((n - K) % 25000)) for t, n in cands]
    s = sum(1 for t, d in ok if d in top)
    return s / len(cands), ok
S, ok = score(a.K)
print(f"tokens={len(toks)} candidats={len(cands)} exclus(n° inconnu)={len(excl)} K={a.K} S={S:.3f}")
if a.verbose:
    print(' '.join(f"{t}>{d}{'' if d in top else '✗'}" for t, d in ok)); print('exclus:', ' '.join(t for t, _ in excl))
if a.witnesses:
    rng = random.Random(a.seed); ks = []
    while len(ks) < a.witnesses:
        k = rng.randrange(1, 25000)
        if abs(k - a.K) >= 5 and k not in ks: ks.append(k)
    ws = sorted((score(k)[0], k) for k in ks)
    print(f"témoins={len(ks)} max={ws[-1][0]:.3f} (K={ws[-1][1]}) médiane={ws[len(ws)//2][0]:.3f}")
    print('PASS' if S >= 0.85 and S >= ws[-1][0] + 0.30 else 'FAIL', f"(seuils : S≥0.85 et S≥max+0.30={ws[-1][0]+0.30:.3f})")
