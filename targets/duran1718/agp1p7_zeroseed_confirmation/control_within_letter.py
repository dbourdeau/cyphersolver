"""5,000-trial within-initial-letter shuffled null control for duran1718 zero-seed blind maps.

Shuffles assigned plaintext values ONLY within each initial letter bucket (preserving
the alphabetical structure of the one-part codebook!) so that any signal above zero
cannot come from alphabetical monotonicity alone.

Evaluates every saved run in zeroseed_v4_results.json and zeroseed_v5_results.json
(plus the reference ../key_ciphertext_only.tsv / ../key.tsv ceiling) against
../ciphertext.tsv using the repository's ../../../lang/lexicons/es.json.gz 4-gram LM.
"""
import gzip
import json
import math
import random
import re
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TARGET_DIR = HERE.parent
REPO_ROOT = TARGET_DIR.parent.parent
ES_LEXICON = REPO_ROOT / "lang" / "lexicons" / "es.json.gz"

ALPH = "abcdefghijklmnopqrstuvwxyz"
C2I = {c: i for i, c in enumerate(ALPH)}


def normalize_es(text):
    trans = str.maketrans("áéíóúüñÁÉÍÓÚÜÑ", "aeiouunaeiouun")
    return re.sub(r"[^a-z]", "", text.translate(trans).lower())


def build_lm4(lexicon_path=ES_LEXICON):
    with gzip.open(lexicon_path, "rt", encoding="utf-8") as fh:
        lex = json.load(fh)
    c4 = np.zeros(26**4, dtype=np.float64)
    c3 = np.zeros(26**3, dtype=np.float64)
    c2 = np.zeros(26**2, dtype=np.float64)
    c1 = np.zeros(26, dtype=np.float64)
    for w, cnt in lex.items():
        wn = normalize_es(w)
        if not wn:
            continue
        arr = [C2I[c] for c in wn]
        for a in arr:
            c1[a] += cnt
        for i in range(len(arr) - 1):
            c2[arr[i] * 26 + arr[i + 1]] += cnt
        for i in range(len(arr) - 2):
            c3[(arr[i] * 26 + arr[i + 1]) * 26 + arr[i + 2]] += cnt
        for i in range(len(arr) - 3):
            c4[((arr[i] * 26 + arr[i + 1]) * 26 + arr[i + 2]) * 26 + arr[i + 3]] += cnt
    p1 = (c1 + 1.0) / (c1.sum() + 26.0)
    p2 = (c2.reshape(26, 26) + 0.5 * p1[None, :]) / (c2.reshape(26, 26).sum(axis=1, keepdims=True) + 0.5)
    p3 = (c3.reshape(26**2, 26) + 0.5 * np.tile(p2, (26, 1))) / (c3.reshape(26**2, 26).sum(axis=1, keepdims=True) + 0.5)
    p4 = (c4.reshape(26**3, 26) + 0.5 * np.tile(p3, (26, 1))) / (c4.reshape(26**3, 26).sum(axis=1, keepdims=True) + 0.5)
    return np.log(p4).reshape(26**4).astype(np.float32)


def find_key_path(target_dir=TARGET_DIR):
    for name in ("key_ciphertext_only.tsv", "key.tsv"):
        p = target_dir / name
        if p.exists():
            return p
    raise FileNotFoundError(f"Neither key_ciphertext_only.tsv nor key.tsv found in {target_dir}")


def load_pages(target_dir=TARGET_DIR):
    pages = defaultdict(list)
    with open(target_dir / "ciphertext.tsv", encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("folio\t"):
                continue
            parts = line.split("\t")
            if len(parts) >= 4 and parts[3].isdigit():
                pages[parts[0]].append(int(parts[3]))
    return pages


def load_orig_key(target_dir=TARGET_DIR):
    key = {}
    with open(find_key_path(target_dir), encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("code\t"):
                continue
            c, v, _n, _fl = line.split("\t")
            key[int(c)] = "" if v == "(empty)" else normalize_es(v)
    return key


def eval_4g(toks, kmap, logp4):
    spans, cur = [], []
    for t in toks:
        if t in kmap:
            cur.append(kmap[t])
        else:
            if cur:
                spans.append("".join(cur))
                cur = []
    if cur:
        spans.append("".join(cur))
    tot = 0.0
    cnt = 0
    for sp in spans:
        arr = [C2I[c] for c in sp if c in C2I]
        if len(arr) >= 4:
            for i in range(len(arr) - 3):
                idx = ((arr[i] * 26 + arr[i + 1]) * 26 + arr[i + 2]) * 26 + arr[i + 3]
                tot += float(logp4[idx])
                cnt += 1
    return (tot / cnt if cnt else -10.0), cnt


def within_initial_shuffle(codes, kmap, rng):
    buckets = defaultdict(list)
    for c in codes:
        v = kmap[c]
        buckets[v[0] if v else ""].append(c)
    pmap = {}
    for bcodes in buckets.values():
        vals = [kmap[c] for c in bcodes]
        rng.shuffle(vals)
        for c, v in zip(bcodes, vals):
            pmap[c] = v
    return pmap


def evaluate_map(toks, kmap, orig_key, logp4, n_trials=5000, seed=2026):
    used = sorted(set(t for t in toks if t in kmap))
    real_sc, n4 = eval_4g(toks, kmap, logp4)
    rng = random.Random(seed)
    nulls = []
    beats = 0
    for _ in range(n_trials):
        pmap = within_initial_shuffle(used, kmap, rng)
        sc, _ = eval_4g(toks, pmap, logp4)
        nulls.append(sc)
        if sc >= real_sc:
            beats += 1
    mu = float(np.mean(nulls))
    sd = float(np.std(nulls))
    z = (real_sc - mu) / sd if sd > 0 else 0.0
    exact_types = sum(1 for c, v in kmap.items() if c in orig_key and orig_key[c] == v)
    tok_exact = sum(1 for t in toks if t in kmap and t in orig_key and kmap[t] == orig_key[t])
    tok_cov = sum(1 for t in toks if t in kmap)
    return {
        "real_4g": round(real_sc, 4),
        "n4": n4,
        "null_mu": round(mu, 4),
        "null_sd": round(sd, 4),
        "z_within_letter": round(z, 2),
        "beats": beats,
        "trials": n_trials,
        "p_empirical": round(beats / n_trials, 4),
        "exact_types": exact_types,
        "active_types": len(kmap),
        "type_agreement": round(exact_types / max(1, len(kmap)), 4),
        "heldout_tok_exact": tok_exact,
        "heldout_tok_cov": tok_cov,
        "heldout_tok_agreement": round(tok_exact / max(1, tok_cov), 4),
    }


def main():
    logp4 = build_lm4()
    pages = load_pages()
    orig_key = load_orig_key()

    for ver in ("v4", "v5"):
        res_path = HERE / f"zeroseed_{ver}_results.json"
        if not res_path.exists():
            continue
        runs = json.loads(res_path.read_text(encoding="utf-8"))
        print(f"=== {ver.upper()} (within-initial-letter 5,000-trial null) ===")
        zs = []
        for run in runs:
            h = run["holdout"]
            kmap = {int(k): v for k, v in run["kmap"].items()}
            s = evaluate_map(pages[h], kmap, orig_key, logp4, n_trials=5000, seed=2026)
            zs.append(s["z_within_letter"])
            print(
                f"  {ver} {h:3s}: real={s['real_4g']:.4f} (n4={s['n4']}) vs "
                f"within-init null={s['null_mu']:.4f}+/-{s['null_sd']:.4f} -> "
                f"z={s['z_within_letter']:+.2f}, beats={s['beats']}/{s['trials']} "
                f"(p={s['p_empirical']:.4f}) | exact_types={s['exact_types']}/{s['active_types']} "
                f"({s['type_agreement']:.1%}), heldout_toks={s['heldout_tok_exact']}/{s['heldout_tok_cov']} "
                f"({s['heldout_tok_agreement']:.1%})"
            )
        stouffer = sum(zs) / math.sqrt(len(zs))
        print(f"  {ver} combined Stouffer Z (within-initial-letter, 3-fold): {stouffer:+.2f}")

    print("=== Reference key_ciphertext_only.tsv (within-initial-letter 5,000-trial null) ===")
    for h in ("P4", "f2r", "f2v"):
        s = evaluate_map(pages[h], orig_key, orig_key, logp4, n_trials=5000, seed=2026)
        print(
            f"  ref {h:3s}: real={s['real_4g']:.4f} (n4={s['n4']}) vs "
            f"within-init null={s['null_mu']:.4f}+/-{s['null_sd']:.4f} -> "
            f"z={s['z_within_letter']:+.2f}, beats={s['beats']}/{s['trials']} (p={s['p_empirical']:.4f})"
        )


if __name__ == "__main__":
    main()
