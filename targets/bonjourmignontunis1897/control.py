"""Statistical validation (Control 1 + Control 2) for bonjourmignontunis1897.
Evaluates the recovered 25-letter monoalphabetic bijection against frozen repo French LMs
(lang/cache/fr-modern.o4.ns.npy and lang/cache/fr-modern.o5.sp.npy).
"""
import json, os, re, sys, unicodedata
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
CACHE = Path(os.environ.get("CYPHERSOLVER_CACHE", str(REPO / "lang" / "cache")))


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def load_lm(name):
    meta = json.loads((CACHE / f"{name}.json").read_text(encoding="utf-8"))
    arr = np.load(CACHE / f"{name}.npy").astype(np.float32).ravel()
    al = meta["alpha"]
    return al, arr, {c: i for i, c in enumerate(al)}


def score_o4(s, arr, V, am):
    b = [am[c] for c in strip_accents(s).lower() if c in am]
    V2 = V * V; V3 = V2 * V
    return sum(float(arr[b[i]*V3 + b[i+1]*V2 + b[i+2]*V + b[i+3]]) for i in range(len(b) - 3)) / (len(b) - 3)


def score_o5(s, arr, V, am, sp):
    cl = re.sub(r"\s+", " ", re.sub(r"[^a-z ]", " ", strip_accents(s).lower())).strip()
    b = [am.get(c, sp) for c in (" " + cl + " ")]
    V2 = V * V; V3 = V2 * V; V4 = V3 * V
    return sum(float(arr[b[i]*V4 + b[i+1]*V3 + b[i+2]*V2 + b[i+3]*V + b[i+4]]) for i in range(len(b) - 4)) / (len(b) - 4)


def apply_map(s, mp):
    s = strip_accents(s)
    return "".join((mp[c.lower()].upper() if c.isupper() else mp[c.lower()]) if c.lower() in mp else c for c in s)


def sa_solve_o5(spaced_ct, arr5, al5, V5, sp5, am5, seed=0, restarts=12, steps=2500):
    clean = re.sub(r"\s+", " ", re.sub(r"[^a-z ]", " ", spaced_ct.lower())).strip()
    ct_u = sorted(set(clean.replace(" ", "")))
    U = len(ct_u)
    idx = np.array([ct_u.index(c) if c != " " else 26 for c in (" " + clean + " ")], dtype=np.int32)
    a2i = [am5[chr(97 + k)] for k in range(26)]
    V2 = V5 * V5; V3 = V2 * V5; V4 = V3 * V5

    def sc(p):
        b = p[idx]
        return float(arr5[b[:-4]*V4 + b[1:-3]*V3 + b[2:-2]*V2 + b[3:-1]*V5 + b[4:]].mean())

    rng = np.random.default_rng(seed)
    best = -99.0
    for _ in range(restarts):
        p = np.array(list(rng.permutation(a2i)) + [sp5], dtype=np.int32)
        cur = sc(p)
        for st in range(steps):
            T = 0.9 * (0.015 ** (st / steps))
            i = int(rng.integers(0, U)); j = int(rng.integers(0, 26))
            if i == j:
                continue
            p[i], p[j] = p[j], p[i]
            ns = sc(p)
            if ns >= cur or rng.random() < np.exp((ns - cur) / T):
                cur = ns
                if cur > best:
                    best = cur
            else:
                p[i], p[j] = p[j], p[i]
    return best


def main():
    if not (CACHE / "fr-modern.o5.sp.npy").exists():
        print("Frozen French LM cache not found at", CACHE)
        sys.exit(1)
    key_obj = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    c2p = key_obj["key"]
    lines = [
        line.split("\t")[1]
        for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
        if line.strip() and line[0] != "#"
    ]
    ct_only = " ".join(re.sub(r"\{[^}]*\}", " ", x).strip() for x in lines)

    al4, arr4, am4 = load_lm("fr-modern.o4.ns")
    al5, arr5, am5 = load_lm("fr-modern.o5.sp")
    sp5 = al5.index(" ")
    V4, V5 = len(al4), len(al5)

    real_pt = apply_map(ct_only, c2p)
    r4_real = score_o4(real_pt, arr4, V4, am4)
    r5_real = score_o5(real_pt, arr5, V5, am5, sp5)

    rng = np.random.default_rng(20270101)
    occ_keys = sorted(set(re.sub(r"[^a-z]", "", strip_accents(ct_only).lower())))
    a26 = list("abcdefghijklmnopqrstuvwxyz")
    c1_4, c1_5 = [], []
    for _ in range(2000):
        mp = dict(zip(occ_keys, rng.choice(a26, size=len(occ_keys), replace=False)))
        cand = apply_map(ct_only, mp)
        c1_4.append(score_o4(cand, arr4, V4, am4))
        c1_5.append(score_o5(cand, arr5, V5, am5, sp5))
    c1_4, c1_5 = np.array(c1_4), np.array(c1_5)
    z1_4 = (r4_real - c1_4.mean()) / c1_4.std()
    z1_5 = (r5_real - c1_5.mean()) / c1_5.std()

    clean_ct = re.sub(r"\s+", " ", re.sub(r"[^a-z ]", " ", strip_accents(ct_only).lower())).strip()
    chars_only = list(clean_ct.replace(" ", ""))
    w_lens = [len(w) for w in clean_ct.split()]
    c2_scores = []
    for trial in range(25):
        shuf = list(rng.permutation(chars_only))
        out = []; pos = 0
        for L in w_lens:
            out.append("".join(shuf[pos:pos + L])); pos += L
        c2_scores.append(sa_solve_o5(" ".join(out), arr5, al5, V5, sp5, am5, seed=5000 + trial))
    c2 = np.array(c2_scores)
    z2 = (r5_real - c2.mean()) / c2.std()

    print(f"Real score: o4.ns={r4_real:+.4f}, o5.sp={r5_real:+.4f}")
    print(f"Control 1 (2000 random keys): o4.ns z={z1_4:+.2f} ({int((c1_4>=r4_real).sum())}/2000), o5.sp z={z1_5:+.2f} ({int((c1_5>=r5_real).sum())}/2000)")
    print(f"Control 2 (25 matched gibberish ciphertexts, SA on o5.sp): mean={c2.mean():+.4f} sd={c2.std():.4f} max={c2.max():+.4f} z={z2:+.2f} ({int((c2>=r5_real).sum())}/25)")
    assert (c1_5 >= r5_real).sum() == 0 and (c2 >= r5_real).sum() == 0
    print("ALL CONTROLS PASSED.")


if __name__ == "__main__":
    main()
