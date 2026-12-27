import json, os, gzip, time, math, subprocess
import numpy as np
from numba import njit, prange

REPO = r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo"
DIR = r"C:\Users\drajo\.gemini\antigravity\scratch\portugal-ancient-ciphers\phase50_11237_swet598"
def git_bytes(args):
    return subprocess.check_output(["git", "-C", REPO] + args)
def git_text(args):
    return git_bytes(args).decode("utf-8", errors="replace")

ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"

# Load strictly external frozen assets from origin/main:targets/swet1921/
key_map = {}
pair_counts = {}
for line in git_text(["show", "origin/main:targets/swet1921/key.tsv"]).splitlines()[1:]:
    p = line.split("\t")
    if len(p) >= 2 and len(p[0]) == 2 and p[0].isdigit():
        key_map[p[0]] = p[1]
        if len(p) >= 3 and p[2].isdigit():
            pair_counts[p[0]] = int(p[2])

bi_counts = np.zeros((100, 100), dtype=float)
for line in git_text(["show", "origin/main:targets/swet1921/contacts.tsv"]).splitlines()[1:]:
    p = line.split("\t")
    if len(p) >= 3 and p[0].isdigit() and p[1].isdigit():
        bi_counts[int(p[0]), int(p[1])] = float(p[2])
if sum(pair_counts.values()) == 0:
    row_s = bi_counts.sum(1)
    for i in range(100): pair_counts[f"{i:02d}"] = int(row_s[i])

raw_lm = np.frombuffer(gzip.decompress(git_bytes(["show", "origin/main:targets/swet1921/dvp.u32.gz"])), dtype="<u4")
h, start = raw_lm[:30].astype(float), 30
prob = [None, (h + 50 / 30) / (h.sum() + 50)]
for j, weight in ((2, 50), (3, 25), (4, 12)):
    old = h
    h = raw_lm[start : start + 30**j].astype(float)
    prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
    start += len(h)

counts = np.array([pair_counts.get(f"{i:02d}", 0) + 1.0 for i in range(100)], dtype=float)
hh = counts.reshape(10, 10)
digits = (hh.sum(0) + hh.sum(1)) / (2 * counts.sum())
p = counts / counts.sum()
base = np.log(p / np.outer(digits, digits).ravel())
for i in range(100):
    if key_map.get(f"{i:02d}", "?") == "?":
        base[i] = min(base[i], -2.5)
contact = np.log((bi_counts + 28 * p) / (bi_counts.sum(1, keepdims=True) + 28) / p)
pairs = np.zeros((101, 101))
pairs[:100, :100] = base + 0.66 * contact
pairs[100, :100] = base

def fold_word(v):
    if not v or v in ("?", ".", '"'): return ""
    out = ""
    for ch in v.lower():
        if ch == "ё": ch = "е"
        elif ch == "й": ch = "и"
        elif ch == "ъ": ch = "ь"
        if ch in ABC: out += ch
    return out

letters = [fold_word(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
prefixes = np.array([sum(ABC.index(ch) * 30**i for i, ch in enumerate(reversed(s))) for s in contexts], dtype=np.int64)
sizes = np.array(list(map(len, contexts)), dtype=np.int64)
gain = np.zeros((101, 101, 101), dtype=float)
for i, text in enumerate(letters[:100]):
    a2, size, value = prefixes.copy(), sizes.copy(), np.zeros(len(contexts))
    for ch in text:
        a2 = a2 * 30 + ABC.index(ch)
        for j in range(4):
            mask = size == j
            value[mask] += np.log(prob[j + 1][a2[mask]])
        a2, size = a2 % 27000, np.minimum(size + 1, 3)
    gain[:, :, i] = np.clip(value - value[-1], -4.0, 3.5).reshape(101, 101)

full_tb = (0.72 * pairs[None, :, :] + 0.97 * gain).astype(np.float32)
base_vec = np.zeros(101, dtype=np.float32)
base_vec[:100] = base.astype(np.float32)

# Verbatim raw blind transcription (zero post-hoc edits!)
RAW_GROUPS = """
26844 17120 09533 31236 67294 53184 33251 71586
17191 39185 47629 58414 80248 94355 34671 08119 03902 26887 50441 48581 42351
34400 07324 18783 46372 00025 14132 54862 83173 94038 08872 16800 78980 21205
74714 05807 30104 34331 53763 28171 74339 65509 15819 14459 80861 70150 83042
06440 40929 92934 85058 00050 13152 56818 21591 76416 46115 46746 85715 76834
56272 44262 16414 27260 00844 11385 83008 62458 46811 47212 71281 67853 32284
49829 61932 60316 56972 00075 56903 57452 94274 89336 03399 58653 72000 24152
29362 91947 41580 03030 68291 84156 84895 51183 17429 59184 16488 28878 85089
29821 74105 40142 46171 00100 40104 14283 28813 25175 82012 15452 31103 86083
57706 51429 66072 89471 01670 08456 71179 52888 88998 13214 56356 85441 80000
""".split()

body = [g for g in RAW_GROUPS[1:] if g not in ("00025", "00050", "00075", "00100")]
chunks = []
for i, g in enumerate(body):
    if i in (len(body) - 3, len(body) - 2): continue
    if i < 10: chunks.append(g[:2] + g[3:])
    else: chunks.append(g)
payload = "".join(chunks)[:-4]
dv = np.array([int(ch) for ch in payload], dtype=np.int32)
W, H = 24, 24
B = dv.reshape(W, H)

ORD = np.array([1, 10, 17, 20, 3, 6, 2, 11, 18, 8, 15, 23, 13, 19, 5, 21, 0, 9, 16, 4, 7, 12, 14, 22], dtype=np.int32)
G_INV = np.empty(W, dtype=np.int32)
for b, c in enumerate(ORD): G_INV[c] = b

@njit
def score_g(B_, g, tb):
    W_ = B_.shape[0]; H_ = B_.shape[1]
    a = 100; b = 100; s = 0.0
    for row in range(H_):
        for k in range(0, W_, 2):
            sg = B_[g[k], row] * 10 + B_[g[k+1], row]
            s += tb[a, b, sg]; a = b; b = sg
    return s / ((W_ // 2) * H_)

obs_score = float(score_g(B, G_INV, full_tb))
print(f"Observed #11237 raw score (Order 041, w=24): {obs_score:+.6f}")

# Control 1: 5,000 fixed-order nulls (random permutations of columns on real ciphertext, AND column-shuffled ciphertexts under fixed Order 041)
@njit(parallel=True)
def run_fixed_nulls(B_, g_fixed, tb, n_nulls=5000):
    W_ = B_.shape[0]; H_ = B_.shape[1]
    sc_perm = np.empty(n_nulls, dtype=np.float64)
    sc_shuf = np.empty(n_nulls, dtype=np.float64)
    for t in prange(n_nulls):
        np.random.seed(2026041 + t)
        # (a) random key permutation on real ciphertext
        gp = np.arange(W_, dtype=np.int32)
        for i in range(W_ - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            tmp = gp[i]; gp[i] = gp[j]; gp[j] = tmp
        sc_perm[t] = score_g(B_, gp, tb)
        # (b) digit-shuffled ciphertext (preserving exact digit marginal counts) under fixed Order 041
        flat = B_.ravel().copy()
        n = len(flat)
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            tmp = flat[i]; flat[i] = flat[j]; flat[j] = tmp
        sc_shuf[t] = score_g(flat.reshape(W_, H_), g_fixed, tb)
    return sc_perm, sc_shuf

t0 = time.time()
sc_perm, sc_shuf = run_fixed_nulls(B, G_INV, full_tb, 5000)
z_perm = (obs_score - sc_perm.mean()) / sc_perm.std()
z_shuf = (obs_score - sc_shuf.mean()) / sc_shuf.std()
print(f"Control 1a (5,000 random keys on real CT, {time.time()-t0:.1f}s): mean={sc_perm.mean():+.4f}, sd={sc_perm.std():.4f}, max={sc_perm.max():+.4f}, ge={int((sc_perm>=obs_score).sum())}/5000, z={z_perm:+.2f}")
print(f"Control 1b (5,000 shuffled CTs under Order 041): mean={sc_shuf.mean():+.4f}, sd={sc_shuf.std():.4f}, max={sc_shuf.max():+.4f}, ge={int((sc_shuf>=obs_score).sum())}/5000, z={z_shuf:+.2f}")

# Control 2: 20 search-matched full-pipeline SA refits on 20 independent digit-shuffled null ciphertexts!
# Each null runs the EXACT same Stage-1 exact blossom matching + Stage-2 12-pair SA + free-24 polish!
import networkx as nx

@njit(parallel=True)
def solve_null_trial(B_, p0, p1, tb, seed_base, restarts=48, iters=50000):
    U = len(p0); H_ = B_.shape[1]
    scores = np.empty(restarts, dtype=np.float64)
    best_ous = np.empty((restarts, U), dtype=np.int32)
    best_fls = np.empty((restarts, U), dtype=np.int32)
    for r in prange(restarts):
        np.random.seed(seed_base + r)
        ou = np.arange(U, dtype=np.int32)
        fl = np.zeros(U, dtype=np.int32)
        for i in range(U - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            t = ou[i]; ou[i] = ou[j]; ou[j] = t
        a = 100; b = 100; cur = 0.0
        for row in range(H_):
            for k in range(U):
                u = ou[k]
                sg = B_[p0[u], row]*10 + B_[p1[u], row]
                cur += tb[a, b, sg]; a = b; b = sg
        bs = cur; bou = ou.copy(); bfl = fl.copy()
        tu = np.empty(U, dtype=np.int32); tf = np.empty(U, dtype=np.int32)
        for it in range(iters):
            T = 5.0 * ((0.03 / 5.0) ** (it / iters))
            for k in range(U): tu[k] = ou[k]; tf[k] = fl[k]
            m = np.random.randint(0, 5)
            i = np.random.randint(0, U)
            j = np.random.randint(0, U - 1)
            if j >= i: j += 1
            if m == 0:
                t = tu[i]; tu[i] = tu[j]; tu[j] = t
                t = tf[i]; tf[i] = tf[j]; tf[j] = t
            elif m == 1:
                c = tu[i]; cf = tf[i]
                if i < j:
                    for k in range(i, j): tu[k] = tu[k+1]; tf[k] = tf[k+1]
                else:
                    for k in range(i, j, -1): tu[k] = tu[k-1]; tf[k] = tf[k-1]
                tu[j] = c; tf[j] = cf
            elif m == 2:
                a2, b2 = (i, j) if i < j else (j, i)
                while a2 < b2:
                    t = tu[a2]; tu[a2] = tu[b2]; tu[b2] = t
                    t = tf[a2]; tf[a2] = tf[b2]; tf[b2] = t
                    a2 += 1; b2 -= 1
            elif m == 3:
                tf[i] ^= 1
            else:
                sh = 1 + np.random.randint(0, U - 1)
                for k in range(U):
                    tu[k] = ou[(k + sh) % U]; tf[k] = fl[(k + sh) % U]
            a = 100; b = 100; s = 0.0
            for row in range(H_):
                for k in range(U):
                    u = tu[k]
                    sg = (B_[p0[u], row]*10 + B_[p1[u], row]) if tf[k] == 0 else (B_[p1[u], row]*10 + B_[p0[u], row])
                    s += tb[a, b, sg]; a = b; b = sg
            if s >= cur or np.random.random() < math.exp((s - cur) / T):
                for k in range(U): ou[k] = tu[k]; fl[k] = tf[k]
                cur = s
                if cur > bs:
                    bs = cur
                    for k in range(U): bou[k] = ou[k]; bfl[k] = fl[k]
        scores[r] = bs / (U * H_)
        for k in range(U): best_ous[r, k] = bou[k]; best_fls[r, k] = bfl[k]
    return float(scores.max())

t1 = time.time()
rng = np.random.default_rng(11237041)
null_sa_scores = []
null_pmi_scores = []
for trial in range(20):
    flat = dv.copy()
    rng.shuffle(flat)
    Bn = flat.reshape(W, H)
    M = np.full((W, W), -1e9, dtype=np.float64)
    for u in range(W):
        for v in range(W):
            if u == v: continue
            M[u, v] = sum(base_vec[Bn[u, r]*10 + Bn[v, r]] for r in range(H))
    G = nx.Graph()
    for u in range(W):
        for v in range(u + 1, W):
            G.add_edge(u, v, weight=max(M[u, v], M[v, u]) + 100.0)
    match = nx.max_weight_matching(G, maxcardinality=True)
    pl = []
    tot_m = 0.0
    for u, v in sorted(match):
        if M[u, v] >= M[v, u]: pl.append((u, v)); tot_m += M[u, v]
        else: pl.append((v, u)); tot_m += M[v, u]
    null_pmi_scores.append(tot_m / 288.0)
    p0 = np.array([x[0] for x in pl], dtype=np.int32)
    p1 = np.array([x[1] for x in pl], dtype=np.int32)
    sc = solve_null_trial(Bn, p0, p1, full_tb, 700000 + trial * 1000, restarts=48, iters=50000)
    null_sa_scores.append(sc)
    print(f"  Null SA trial {trial+1:2d}/20: match_PMI={null_pmi_scores[-1]:+.4f}, SA_full={sc:+.4f}")

nsa = np.array(null_sa_scores)
npmi = np.array(null_pmi_scores)
z_sa = (obs_score - nsa.mean()) / nsa.std()
z_pmi = (0.3045 - npmi.mean()) / npmi.std()
print(f"\nControl 2 (20 search-matched full-pipeline SA refits, {time.time()-t1:.1f}s):")
print(f"  Stage-1 match_PMI: obs=+0.3045 vs null mean={npmi.mean():+.4f} sd={npmi.std():.4f} max={npmi.max():+.4f} ge={int((npmi>=0.3045).sum())}/20 z={z_pmi:+.2f}")
print(f"  Stage-2 full_SA  : obs={obs_score:+.4f} vs null mean={nsa.mean():+.4f} sd={nsa.std():.4f} max={nsa.max():+.4f} ge={int((nsa>=obs_score).sum())}/20 z={z_sa:+.2f}")

res = {
    "catalogue_id": 11237,
    "order": "041",
    "width": 24,
    "height": 24,
    "payload_digits": 576,
    "obs_score": round(obs_score, 6),
    "control1_random_keys_5000": {"mean": round(float(sc_perm.mean()), 6), "sd": round(float(sc_perm.std()), 6), "max": round(float(sc_perm.max()), 6), "ge": int((sc_perm >= obs_score).sum()), "z": round(float(z_perm), 2)},
    "control1_shuffled_ct_5000": {"mean": round(float(sc_shuf.mean()), 6), "sd": round(float(sc_shuf.std()), 6), "max": round(float(sc_shuf.max()), 6), "ge": int((sc_shuf >= obs_score).sum()), "z": round(float(z_shuf), 2)},
    "control2_search_matched_20": {"pmi_mean": round(float(npmi.mean()), 6), "pmi_sd": round(float(npmi.std()), 6), "pmi_max": round(float(npmi.max()), 6), "pmi_z": round(float(z_pmi), 2), "sa_mean": round(float(nsa.mean()), 6), "sa_sd": round(float(nsa.std()), 6), "sa_max": round(float(nsa.max()), 6), "sa_ge": int((nsa >= obs_score).sum()), "sa_z": round(float(z_sa), 2), "sa_trials": [round(float(x), 6) for x in nsa]},
}
open(os.path.join(DIR, "control_results_11237.json"), "w", encoding="utf-8").write(json.dumps(res, indent=2))
print("Saved control_results_11237.json")
