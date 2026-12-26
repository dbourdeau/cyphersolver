"""Zero-leakage statistical controls for swet1921no557 (Cat. #11193).

Runs three independent controls using ONLY the strictly external frozen
targets/swet1921/key.tsv, contacts.tsv, and DVP SSSR 4-gram model (dvp.u32.gz):
  1. Fixed-order null: 5,000 uniformly random width-23 column permutations of the
     364-digit stream (scored under both the full SWET PMI+DVP table and pure
     external DVP 4-gram log-prob alone).
  2. Search-matched refit null: 20 shuffled ciphertext streams (permuting the
     exact 5-digit payload groups while preserving group structure) re-optimized
     with the identical width-23 SA + local-polish optimizer used to recover
     Order 057.
  3. Witness-B-only blind check: evaluates the recovered Order 057 on raw
     Witness B (PDF p. 28) alone without any witness-A digit substitutions.
"""

import csv
import gzip
import json
import math
import random
import subprocess
import time
from pathlib import Path
import numpy as np
from numba import njit

REPO = r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo"
OUTDIR = Path(r"C:\Users\drajo\.gemini\antigravity\scratch\portugal-ancient-ciphers\phase42_11193_swet557")

def git_bytes(args):
    return subprocess.check_output(["git", "-C", REPO] + args)

def git_text(args):
    return git_bytes(args).decode("utf-8", errors="replace")

ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_057 = np.array([13, 19, 21, 10, 14, 20, 5, 2, 15, 6, 11, 1, 3, 12, 0, 4, 7, 17, 16, 9, 22, 18, 8], dtype=np.int32)

# Build exact frozen score_table() from targets/swet1921/indicators.py
raw = np.frombuffer(gzip.decompress(git_bytes(["show", "origin/main:targets/swet1921/dvp.u32.gz"])), dtype="<u4")
h, start = raw[:30].astype(float), 30
prob = [None, (h + 50 / 30) / (h.sum() + 50)]
for j, weight in ((2, 50), (3, 25), (4, 12)):
    old = h
    h = raw[start : start + 30**j].astype(float)
    prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
    start += len(h)
LP4_DVP = np.log(prob[4]).astype(np.float64)

ru_rows = list(csv.DictReader(git_text(["show", "origin/main:targets/swet1921/key.tsv"]).splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))
RU_KEY = {r["pair"]: r["text"] for r in ru_rows}
counts = np.array([int(r["train_N"]) + 1.0 for r in ru_rows], dtype=float)
bi = np.zeros((100, 100), dtype=float)
for r in csv.DictReader(git_text(["show", "origin/main:targets/swet1921/contacts.tsv"]).splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE):
    bi[int(r["first"]), int(r["second"])] = int(r["count"])
h2 = counts.reshape(10, 10)
digits = (h2.sum(0) + h2.sum(1)) / (2 * counts.sum())
p = counts / counts.sum()
base = np.log(p / np.outer(digits, digits).ravel())
contact = np.log((bi + 28 * p) / (bi.sum(1, keepdims=True) + 28) / p)
pairs = np.zeros((101, 101))
pairs[:100, :100] = base + 0.66 * contact
pairs[100, :100] = base

letters = [RU_KEY[f"{i:02d}"] if RU_KEY[f"{i:02d}"].isalpha() else "" for i in range(100)] + [""]
contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
prefixes = np.array([sum(ABC.index(c) * 30**i for i, c in enumerate(reversed(s))) for s in contexts], dtype=np.int64)
sizes = np.array(list(map(len, contexts)), dtype=np.int64)
gain = np.zeros((101, 101, 101), dtype=float)
for i, text in enumerate(letters[:100]):
    a, size, value = prefixes.copy(), sizes.copy(), np.zeros(len(contexts))
    for c in text:
        a = a * 30 + ABC.index(c)
        for j in range(4):
            mask = size == j
            value[mask] += np.log(prob[j + 1][a[mask]])
        a, size = a % 27000, np.minimum(size + 1, 3)
    gain[:, :, i] = np.clip(value - value[-1], -4.0, 3.5).reshape(101, 101)
TB = (0.72 * pairs[None, :, :] + 0.97 * gain).astype(np.float32)

# Collated groups (exact scan readings combining Witness A p.26 and Witness B p.28)
GROUPS_COLLATED = [
    "64560", "79057", "25509", "33540",
    "91743", "49059", "57985", "19903", "56504",
    "33408", "12753", "01812", "25620", "52105",
    "12970", "11198", "18712", "37192", "18039",
    "27688", "13914", "10288", "15111", "29753",
    "92616", "43755", "00400", "38187",
    "04154", "30194", "89011", "32157", "48352",
    "01092", "35771", "38773", "88835", "63359",
    "36119", "01628", "73529", "77290", "31130",
    "10367", "14226", "66929", "09213",
    "41240", "61043",
    "94942", "41442",
    "23213", "23908",
    "17322", "16006", "40872", "31465", "64555",
    "81489", "87057", "17520", "37080", "45751",
    "31485", "10566", "21842", "21811", "74249",
    "88575", "61918", "87020", "62025", "12028",
    "13528",
    "33314", "28867", "41820"
]

# Raw Witness B (p.28) alone (no Witness A digit substitutions; only structural dup 01812 removed & 0092 -> 0?092)
GROUPS_WITNESS_B = [
    "64560", "79057", "25509", "33540",
    "81743", "49059", "57985", "19903", "56504",
    "33408", "12753", "01812", "25620", "52102",
    "12970", "11198", "18712", "37192", "18039",
    "27688", "13914", "10288", "15111", "29753",
    "92616", "43755", "00400", "38187",
    "04154", "30194", "89011", "32157", "48352",
    "0?092", "35771", "38773", "88835", "03359",
    "36119", "01628", "73929", "77290", "31130",
    "10367", "14226", "66929", "09213",
    "41240", "61043",
    "94942", "41442",
    "23213", "23908",
    "17322", "16006", "40872", "31465", "64555",
    "81489", "87057", "17520", "37080", "45751",
    "31485", "10566", "21842", "21811", "74249",
    "88575", "61918", "87020", "52025", "12028",
    "13528",
    "33314", "28867", "41820"
]

def unwrap_to_dv(grps):
    chunks = [g[:2] + g[3:] if i < 10 else g for i, g in enumerate(grps) if i not in (len(grps)-3, len(grps)-2)]
    s = "".join(chunks)[:-1]
    assert len(s) == 364
    return np.array([int(c) if c.isdigit() else -1 for c in s], dtype=np.int32)

def decode_dv(dv, order):
    n = len(dv); w = len(order)
    row = [0]*n; idx = 0
    for col in order:
        for p_ in range(col, n, w):
            row[p_] = dv[idx]; idx += 1
    pairs_out = [f"{row[i]}{row[i+1]}" if row[i] >= 0 and row[i+1] >= 0 else "??" for i in range(0, n, 2)]
    txt = "".join(RU_KEY.get(pr, "?") for pr in pairs_out)
    return pairs_out, txt

def pure_dvp_4gram_score(txt):
    ids = [ABC.index(c) for c in txt if c in ABC]
    if len(ids) < 4:
        return -10.0
    v = np.array(ids, dtype=np.int64)
    idx = ((v[:-3]*30 + v[1:-2])*30 + v[2:-1])*30 + v[3:]
    return float(LP4_DVP[idx].mean())

@njit
def score_full(dv, ord_, lenc, tb):
    n = len(dv); w = len(ord_)
    start = np.empty(w, dtype=np.int32)
    acc = 0
    for k in range(w):
        c = ord_[k]; start[c] = acc; acc += lenc[c]
    a = 100; b = 100; s = 0.0; col = 0; row = 0; x1 = -1
    for i in range(n):
        v = dv[start[col] + row]
        col += 1
        if col == w: col = 0; row += 1
        if i & 1:
            sg = 100 if (x1 < 0 or v < 0) else x1 * 10 + v
            s += tb[a, b, sg]
            a = b; b = sg
        else:
            x1 = v
    return s

@njit
def sa_optimize_w23(dv, tb, restarts, iters, seed):
    np.random.seed(seed)
    w = 23; n = len(dv)
    lenc = np.empty(w, dtype=np.int32)
    for c in range(w): lenc[c] = (n - c + w - 1) // w
    best = np.arange(w, dtype=np.int32)
    bs = -1e18
    ord_ = np.empty(w, dtype=np.int32)
    trial = np.empty(w, dtype=np.int32)
    inv = np.empty(w, dtype=np.int32)
    tinv = np.empty(w, dtype=np.int32)
    t0 = 4.5; t1 = 0.08
    for r in range(restarts):
        for k in range(w): ord_[k] = k
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            t = ord_[i]; ord_[i] = ord_[j]; ord_[j] = t
        cur = score_full(dv, ord_, lenc, tb)
        if cur > bs:
            bs = cur
            for k in range(w): best[k] = ord_[k]
        for it in range(iters):
            T = t0 * ((t1 / t0) ** (it / iters))
            mv = np.random.randint(0, 8)
            i = np.random.randint(0, w)
            j = np.random.randint(0, w - 1)
            if j >= i: j += 1
            if mv < 4:
                for k in range(w): trial[k] = ord_[k]
                if mv == 0:
                    t = trial[i]; trial[i] = trial[j]; trial[j] = t
                elif mv == 1:
                    c = trial[i]
                    if i < j:
                        for k in range(i, j): trial[k] = trial[k+1]
                    else:
                        for k in range(i, j, -1): trial[k] = trial[k-1]
                    trial[j] = c
                elif mv == 2:
                    a2, b2 = (i, j) if i < j else (j, i)
                    while a2 < b2:
                        t = trial[a2]; trial[a2] = trial[b2]; trial[b2] = t
                        a2 += 1; b2 -= 1
                else:
                    L = 2 + np.random.randint(0, 5)
                    if i + L > w: L = w - i
                    if L >= 2:
                        blk = trial[i:i+L].copy()
                        rest = np.empty(w - L, dtype=np.int32)
                        nr = 0
                        for k in range(w):
                            if k < i or k >= i + L: rest[nr] = trial[k]; nr += 1
                        pos = j if j <= nr else nr
                        q = 0
                        for k in range(pos): trial[q] = rest[k]; q += 1
                        for k in range(L): trial[q] = blk[k]; q += 1
                        for k in range(pos, nr): trial[q] = rest[k]; q += 1
            else:
                for k in range(w): inv[ord_[k]] = k
                for k in range(w): tinv[k] = inv[k]
                if mv == 4:
                    t = tinv[i]; tinv[i] = tinv[j]; tinv[j] = t
                elif mv == 5:
                    c = tinv[i]
                    if i < j:
                        for k in range(i, j): tinv[k] = tinv[k+1]
                    else:
                        for k in range(i, j, -1): tinv[k] = tinv[k-1]
                    tinv[j] = c
                elif mv == 6:
                    sh = np.random.randint(1, w)
                    for k in range(w): tinv[k] = inv[(k + sh) % w]
                else:
                    L = 2 + np.random.randint(0, 5)
                    if i + L > w: L = w - i
                    if L >= 2:
                        blk = tinv[i:i+L].copy()
                        rest = np.empty(w - L, dtype=np.int32)
                        nr = 0
                        for k in range(w):
                            if k < i or k >= i + L: rest[nr] = tinv[k]; nr += 1
                        pos = j if j <= nr else nr
                        q = 0
                        for k in range(pos): tinv[q] = rest[k]; q += 1
                        for k in range(L): tinv[q] = blk[k]; q += 1
                        for k in range(pos, nr): tinv[q] = rest[k]; q += 1
                for k in range(w): trial[tinv[k]] = k
            sc = score_full(dv, trial, lenc, tb)
            if sc >= cur or np.random.random() < math.exp((sc - cur) / T):
                for k in range(w): ord_[k] = trial[k]
                cur = sc
                if cur > bs:
                    bs = cur
                    for k in range(w): best[k] = ord_[k]
    return bs / (n // 2), best

dv_col = unwrap_to_dv(GROUPS_COLLATED)
dv_witb = unwrap_to_dv(GROUPS_WITNESS_B)
lenc23 = np.array([(364 - c + 22) // 23 for c in range(23)], dtype=np.int32)

# Observed scores
obs_tb = float(score_full(dv_col, ORDER_057, lenc23, TB) / 182.0)
_, txt_col = decode_dv(dv_col, ORDER_057)
obs_dvp = pure_dvp_4gram_score(txt_col)

witb_tb = float(score_full(dv_witb, ORDER_057, lenc23, TB) / 182.0)
_, txt_witb = decode_dv(dv_witb, ORDER_057)
witb_dvp = pure_dvp_4gram_score(txt_witb)

print("=== OBSERVED SCORES ===")
print(f"Collated (p26+p28): SWET-TB = {obs_tb:+.4f} | pure DVP 4-gram = {obs_dvp:+.4f}")
print(f"  TEXT: {txt_col}")
print(f"Witness B only    : SWET-TB = {witb_tb:+.4f} | pure DVP 4-gram = {witb_dvp:+.4f}")
print(f"  TEXT: {txt_witb}")

# CONTROL 1: 5,000 random width-23 permutations
rng = np.random.default_rng(20261226)
rand_tb = np.empty(5000)
rand_dvp = np.empty(5000)
for i in range(5000):
    perm = rng.permutation(23).astype(np.int32)
    rand_tb[i] = score_full(dv_col, perm, lenc23, TB) / 182.0
    _, t_ = decode_dv(dv_col, perm)
    rand_dvp[i] = pure_dvp_4gram_score(t_)

z_tb = (obs_tb - rand_tb.mean()) / rand_tb.std()
z_dvp = (obs_dvp - rand_dvp.mean()) / rand_dvp.std()
z_witb_tb = (witb_tb - rand_tb.mean()) / rand_tb.std()
print("\n=== CONTROL 1: 5,000 RANDOM W=23 PERMUTATIONS ===")
print(f"SWET-TB  : obs={obs_tb:+.4f} | null mean={rand_tb.mean():+.4f} sd={rand_tb.std():.4f} max={rand_tb.max():+.4f} | z={z_tb:+.2f} | ge={int((rand_tb >= obs_tb).sum())}/5000")
print(f"Pure DVP : obs={obs_dvp:+.4f} | null mean={rand_dvp.mean():+.4f} sd={rand_dvp.std():.4f} max={rand_dvp.max():+.4f} | z={z_dvp:+.2f} | ge={int((rand_dvp >= obs_dvp).sum())}/5000")
print(f"Wit-B TB : obs={witb_tb:+.4f} | z={z_witb_tb:+.2f} | ge={int((rand_tb >= witb_tb).sum())}/5000")

# CONTROL 2: 20 full SA refit controls on group-shuffled ciphertext streams!
print("\n=== CONTROL 2: 20 FULL SA REFIT CONTROLS ON SHUFFLED STREAMS (W=23, 12 restarts x 300k iters each) ===")
t0 = time.time()
chunks_4 = [g[:2] + g[3:] for g in GROUPS_COLLATED[:10]]
chunks_5 = [g for i, g in enumerate(GROUPS_COLLATED[10:]) if i not in (len(GROUPS_COLLATED)-13, len(GROUPS_COLLATED)-12)]
# Last group is kept at end (has trailing fill 0); shuffle the 10 4-digit chunks and 64 5-digit interior chunks separately!
py_rng = random.Random(11193)
refit_tb = []
refit_dvp = []
for k in range(20):
    c4 = chunks_4[:]; py_rng.shuffle(c4)
    c5 = chunks_5[:-1]; py_rng.shuffle(c5)
    s_shuf = ("".join(c4) + "".join(c5) + chunks_5[-1])[:-1]
    dv_shuf = np.array([int(c) for c in s_shuf], dtype=np.int32)
    sc_s, ord_s = sa_optimize_w23(dv_shuf, TB, 12, 300000, 9000 + k)
    _, txt_s = decode_dv(dv_shuf, ord_s)
    dvp_s = pure_dvp_4gram_score(txt_s)
    refit_tb.append(float(sc_s))
    refit_dvp.append(dvp_s)
    print(f"  shuf {k+1:2d}/20: SWET-TB={sc_s:+.4f} | pure DVP={dvp_s:+.4f} | {txt_s[:55]}")

refit_tb = np.array(refit_tb)
refit_dvp = np.array(refit_dvp)
print(f"Done 20 SA refits in {time.time()-t0:.1f}s")
print(f"Refit SWET-TB : obs={obs_tb:+.4f} vs refit max={refit_tb.max():+.4f} (mean={refit_tb.mean():+.4f}, sd={refit_tb.std():.4f}, margin={obs_tb-refit_tb.max():+.4f}, ge={int((refit_tb >= obs_tb).sum())}/20)")
print(f"Refit Pure DVP: obs={obs_dvp:+.4f} vs refit max={refit_dvp.max():+.4f} (mean={refit_dvp.mean():+.4f}, sd={refit_dvp.std():.4f}, margin={obs_dvp-refit_dvp.max():+.4f}, ge={int((refit_dvp >= obs_dvp).sum())}/20)")

res = {
    "observed": {"collated_tb": obs_tb, "collated_dvp": obs_dvp, "witness_b_tb": witb_tb, "witness_b_dvp": witb_dvp, "plaintext_collated": txt_col, "plaintext_witness_b": txt_witb},
    "control1_random_5000": {
        "tb_mean": float(rand_tb.mean()), "tb_sd": float(rand_tb.std()), "tb_max": float(rand_tb.max()), "tb_z": float(z_tb), "tb_ge": int((rand_tb >= obs_tb).sum()),
        "dvp_mean": float(rand_dvp.mean()), "dvp_sd": float(rand_dvp.std()), "dvp_max": float(rand_dvp.max()), "dvp_z": float(z_dvp), "dvp_ge": int((rand_dvp >= obs_dvp).sum()),
        "witb_tb_z": float(z_witb_tb), "witb_tb_ge": int((rand_tb >= witb_tb).sum())
    },
    "control2_sa_refit_20": {
        "tb_values": [round(x, 6) for x in refit_tb.tolist()],
        "tb_mean": float(refit_tb.mean()), "tb_sd": float(refit_tb.std()), "tb_max": float(refit_tb.max()), "tb_margin": float(obs_tb - refit_tb.max()), "tb_ge": int((refit_tb >= obs_tb).sum()),
        "dvp_values": [round(x, 6) for x in refit_dvp.tolist()],
        "dvp_mean": float(refit_dvp.mean()), "dvp_sd": float(refit_dvp.std()), "dvp_max": float(refit_dvp.max()), "dvp_margin": float(obs_dvp - refit_dvp.max()), "dvp_ge": int((refit_dvp >= obs_dvp).sum()),
    }
}
(OUTDIR / "control_results.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
print("Saved control_results.json")
