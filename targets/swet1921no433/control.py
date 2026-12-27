import gzip, json, re, time
from pathlib import Path
import numpy as np
from numba import njit, prange

REPO_SWET = Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921")
OUT_DIR = Path(r"C:\Users\drajo\.gemini\antigravity\scratch\portugal-ancient-ciphers\phase55_top10")
ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"

DEC = {s: str(i) for i, l in enumerate((REPO_SWET / "decimal.txt").read_text().splitlines()) for s in l.split()}
lbl = lambda s: DEC[s[:2]] + DEC[s[2:4]] + s[4]
key_map, pair_counts = {}, {}
for line in (REPO_SWET / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    p = line.split("\t")
    if len(p) >= 2 and len(p[0]) == 2 and p[0].isdigit():
        key_map[p[0]] = p[1]
        if len(p) >= 3 and p[2].isdigit(): pair_counts[p[0]] = int(p[2])
bi_counts = np.zeros((100, 100), dtype=float)
for line in (REPO_SWET / "contacts.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    p = line.split("\t")
    if len(p) >= 3 and p[0].isdigit() and p[1].isdigit(): bi_counts[int(p[0]), int(p[1])] = float(p[2])
if sum(pair_counts.values()) == 0:
    row_s = bi_counts.sum(1)
    for i in range(100): pair_counts[f"{i:02d}"] = int(row_s[i])

raw_lm = np.frombuffer(gzip.decompress((REPO_SWET / "dvp.u32.gz").read_bytes()), dtype="<u4")
h, start = raw_lm[:30].astype(float), 30
prob = [None, (h + 50 / 30) / (h.sum() + 50)]
for j, weight in ((2, 50), (3, 25), (4, 12)):
    old = h; h = raw_lm[start : start + 30**j].astype(float)
    prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
    start += len(h)

counts = np.array([pair_counts.get(f"{i:02d}", 0) + 1.0 for i in range(100)], dtype=float)
hh = counts.reshape(10, 10)
digits = (hh.sum(0) + hh.sum(1)) / (2 * counts.sum())
p = counts / counts.sum()
base = np.log(p / np.outer(digits, digits).ravel())
for i in range(100):
    if key_map.get(f"{i:02d}", "?") == "?": base[i] = min(base[i], -2.5)
contact = np.log((bi_counts + 28 * p) / (bi_counts.sum(1, keepdims=True) + 28) / p)
pairs = np.zeros((101, 101)); pairs[:100, :100] = base + 0.66 * contact; pairs[100, :100] = base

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
FULL_TB = (0.72 * pairs[None, :, :] + 0.97 * gain).astype(np.float32)

@njit(cache=True)
def score_inv(ct, col_to_blk, tb):
    n = ct.shape[0]; w = col_to_blk.shape[0]
    H = n // w; rem = n % w
    b2c = np.empty(w, dtype=np.int32)
    for col in range(w): b2c[col_to_blk[col]] = col
    starts = np.empty(w, dtype=np.int32); pos = 0
    for b in range(w):
        starts[b] = pos; pos += H + (1 if b2c[b] < rem else 0)
    grid = np.empty(n, dtype=np.int32)
    for col in range(w):
        b = col_to_blk[col]; st = starts[b]
        clen = H + (1 if col < rem else 0); idx = col
        for r in range(clen):
            grid[idx] = ct[st + r]; idx += w
    a_prev = 100; b_prev = 100; tot = 0.0; m = n // 2
    for i in range(m):
        sg = grid[2 * i] * 10 + grid[2 * i + 1]
        tot += tb[a_prev, b_prev, sg]
        a_prev = b_prev; b_prev = sg
    return tot / m

@njit(cache=True)
def polish_perm(ct, init_p, tb):
    w = init_p.shape[0]
    p = init_p.copy()
    best = score_inv(ct, p, tb)
    while True:
        improved = False
        # 1. All pairwise swaps
        for i in range(w - 1):
            for j in range(i + 1, w):
                c = p.copy(); c[i], c[j] = c[j], c[i]
                sc = score_inv(ct, c, tb)
                if sc > best + 1e-7:
                    best = sc; p = c; improved = True
        # 2. All single relocates
        for i in range(w):
            for j in range(w):
                if i == j: continue
                c = p.copy(); v = c[i]
                if i < j:
                    for k in range(i, j): c[k] = c[k + 1]
                else:
                    for k in range(i, j, -1): c[k] = c[k - 1]
                c[j] = v
                sc = score_inv(ct, c, tb)
                if sc > best + 1e-7:
                    best = sc; p = c; improved = True
        # 3. All pair-block relocates (len 2..4)
        for blen in (2, 3, 4):
            for src in range(w - blen + 1):
                for dst in range(w - blen + 1):
                    if src == dst: continue
                    c = np.empty(w, dtype=np.int32)
                    tmp = np.empty(w - blen, dtype=np.int32)
                    t = 0
                    for k in range(w):
                        if k < src or k >= src + blen: tmp[t] = p[k]; t += 1
                    for k in range(dst): c[k] = tmp[k]
                    for k in range(blen): c[dst + k] = p[src + k]
                    for k in range(dst, w - blen): c[k + blen] = tmp[k]
                    sc = score_inv(ct, c, tb)
                    if sc > best + 1e-7:
                        best = sc; p = c; improved = True
        if not improved:
            break
    return best, p

@njit(parallel=True, cache=True)
def solve_swet_w(ct, w, tb, n_restarts, n_steps, seed0):
    scores = np.empty(n_restarts, dtype=np.float64)
    perms = np.empty((n_restarts, w), dtype=np.int32)
    for r in prange(n_restarts):
        np.random.seed(seed0 + r * 7919 + w * 41)
        cur = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            cur[i], cur[j] = cur[j], cur[i]
        cur_sc = score_inv(ct, cur, tb)
        b_sc = cur_sc; b_p = cur.copy()
        t0, t1 = 0.50, 0.003
        for st in range(n_steps):
            T = t0 * ((t1 / t0) ** (st / n_steps))
            mv = np.random.randint(0, 5)
            cand = cur.copy()
            if mv == 0:
                i = np.random.randint(0, w); j = np.random.randint(0, w)
                cand[i], cand[j] = cand[j], cand[i]
            elif mv == 1:
                i = np.random.randint(0, w); j = np.random.randint(0, w)
                if i != j:
                    v = cand[i]
                    if i < j:
                        for k in range(i, j): cand[k] = cand[k + 1]
                    else:
                        for k in range(i, j, -1): cand[k] = cand[k - 1]
                    cand[j] = v
            elif mv == 2:
                sh = np.random.randint(1, w)
                for k in range(w): cand[k] = cur[(k + sh) % w]
            elif mv == 3:
                i = np.random.randint(0, w - 1); j = np.random.randint(i + 1, w)
                while i < j:
                    cand[i], cand[j] = cand[j], cand[i]; i += 1; j -= 1
            else:
                blen = np.random.randint(2, min(7, w))
                src = np.random.randint(0, w - blen + 1)
                dst = np.random.randint(0, w - blen + 1)
                if src != dst:
                    tmp = np.empty(w - blen, dtype=np.int32); t = 0
                    for k in range(w):
                        if k < src or k >= src + blen: tmp[t] = cur[k]; t += 1
                    for k in range(dst): cand[k] = tmp[k]
                    for k in range(blen): cand[dst + k] = cur[src + k]
                    for k in range(dst, w - blen): cand[k + blen] = tmp[k]
            c_sc = score_inv(ct, cand, tb)
            if c_sc >= cur_sc or np.random.random() < np.exp((c_sc - cur_sc) / T):
                cur = cand; cur_sc = c_sc
                if cur_sc > b_sc: b_sc = cur_sc; b_p = cur.copy()
        scores[r] = b_sc; perms[r] = b_p
    idx = np.argmax(scores)
    return polish_perm(ct, perms[idx], tb)

@njit(parallel=True, cache=True)
def ctrl_1a(ct, w, tb, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 101)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        out[d] = score_inv(ct, p, tb)
    return out

@njit(parallel=True, cache=True)
def ctrl_1b(ct, col_to_blk, tb, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    n = ct.shape[0]
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 131)
        s = ct.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            s[i], s[j] = s[j], s[i]
        out[d] = score_inv(s, col_to_blk, tb)
    return out

def decode_swet(digits_str, col_to_blk):
    n = len(digits_str); w = len(col_to_blk); H, rem = divmod(n, w)
    b2c = [0] * w
    for c, b in enumerate(col_to_blk): b2c[int(b)] = c
    grid = [''] * n; pos = 0
    for b in range(w):
        col = b2c[b]; clen = H + (1 if col < rem else 0)
        for r in range(clen): grid[col + r * w] = digits_str[pos]; pos += 1
    s = "".join(grid)
    pairs = [s[i:i+2] for i in range(0, len(s), 2)]
    txt = "".join(key_map.get(p, "?") for p in pairs)
    unm = sum(1 for p in pairs if key_map.get(p, "?") == "?")
    return b2c, txt, unm

rows = json.loads((OUT_DIR / "ww1_soviet.json").read_text(encoding="utf-8"))
by_id = {r[0]: r for r in rows}

# 1. POLISH #12687 (Order 046, w=26, 884 digits) TO PERFECTION + FULL CONTROLS!
b87 = re.sub(r"[\[\]]", "", by_id[12687][5])
g87 = [t[:5] for t in b87.split() if re.fullmatch(r"[0-9]{5,6}", t)]
c87 = [g for g in g87 if not (g.startswith("00") and int(g) in range(25, 500, 25))]
body87 = c87[1:]
chunks87 = [(g[:2]+g[3:]) if i < 10 else g for i, g in enumerate(body87) if i not in (len(body87)-3, len(body87)-2)]
pay87 = "".join(chunks87)[:884]
ct87 = np.array([int(x) for x in pay87], dtype=np.int32)

# Polish from our +0.6908 seed + fresh 192 restarts
b2c_seed = [18, 25, 3, 2, 15, 12, 19, 24, 8, 6, 9, 14, 16, 21, 23, 5, 13, 20, 1, 17, 22, 0, 10, 11, 7, 4]
inv_seed = np.zeros(26, dtype=np.int32)
for b, c in enumerate(b2c_seed): inv_seed[c] = b
sc1, p1 = polish_perm(ct87, inv_seed, FULL_TB)
sc2, p2 = solve_swet_w(ct87, 26, FULL_TB, 192, 60000, 999001)
if sc2 > sc1: sc1, p1 = sc2, p2
b2c87, txt87, unm87 = decode_swet(pay87, p1)
print(f"=== #12687 (Order 046, w=26) POLISHED: sc={sc1:+.6f}, unm={unm87}/442 ===")
print("KEY (b->c):", b2c87)
print("FULL PLAINTEXT:\n", txt87)

# Run full zero-leakage controls on #12687!
rk87 = ctrl_1a(ct87, 26, FULL_TB, 5000, 1111)
sh87 = ctrl_1b(ct87, p1, FULL_TB, 5000, 2222)
sa87 = []
rng = np.random.default_rng(3333)
for k in range(20):
    s = ct87.copy(); rng.shuffle(s)
    sc_n, _ = solve_swet_w(s, 26, FULL_TB, 64, 30000, 5000 + k * 777)
    sa87.append(float(sc_n))
sa87 = np.array(sa87)
ctrl87 = {
    "catalogue_id": 12687, "order": "046", "width": 26, "digits": 884, "unmapped": unm87,
    "key_b2c": b2c87, "score": round(float(sc1), 6), "plaintext": txt87,
    "random_key_5000": {"mean": round(float(rk87.mean()), 6), "std": round(float(rk87.std()), 6), "max": round(float(rk87.max()), 6), "exceed": int((rk87 >= sc1).sum()), "z": round(float((sc1 - rk87.mean()) / rk87.std()), 2)},
    "shuffled_ct_5000": {"mean": round(float(sh87.mean()), 6), "std": round(float(sh87.std()), 6), "max": round(float(sh87.max()), 6), "exceed": int((sh87 >= sc1).sum()), "z": round(float((sc1 - sh87.mean()) / sh87.std()), 2)},
    "sa_refit_20": {"mean": round(float(sa87.mean()), 6), "std": round(float(sa87.std()), 6), "max": round(float(sa87.max()), 6), "exceed": int((sa87 >= sc1).sum()), "z": round(float((sc1 - sa87.mean()) / sa87.std()), 2)},
}
(OUT_DIR / "controls_12687.json").write_text(json.dumps(ctrl87, indent=2, ensure_ascii=False), encoding="utf-8")
print("CONTROLS #12687:", json.dumps({k: v for k, v in ctrl87.items() if k != "plaintext"}, indent=2))

# 2. INSPECT #12688 (Order 003, c=784) count markers & CRACK #12672 (Order 084/074, c=210)!
print("\n=== #12688 MARKER CHECK ===")
b88 = re.sub(r"[\[\]]", "", by_id[12688][5])
g88 = [t[:5].replace(".", "0") for t in b88.split() if re.fullmatch(r"[0-9.]{5,6}", t)]
cnt = 0
for g in g88:
    if g.startswith("00") and int(g) in range(25, 500, 25):
        print(f"  marker {g} at total count={cnt}")
    else:
        cnt += 1
print("  final non-marker count:", cnt)

print("\n=== #12672 (Order 084/074, 210 digits) SWEEP w=10..30 ===")
b72 = re.sub(r"[\[\]]", "", by_id[12672][5])
g72 = [t[:5] for t in b72.split() if re.fullmatch(r"[0-9]{5,6}", t)]
c72 = [g for g in g72 if not (g.startswith("00") and int(g) in range(25, 500, 25))]
body72 = c72[1:]
chunks72 = [(g[:2]+g[3:]) if i < 10 else g for i, g in enumerate(body72) if i not in (len(body72)-3, len(body72)-2)]
pay72 = "".join(chunks72)[:210]
ct72 = np.array([int(x) for x in pay72], dtype=np.int32)
best72 = []
for w in range(10, 31):
    sc, p = solve_swet_w(ct72, w, FULL_TB, 64, 25000, 20261227)
    b2c, txt, unm = decode_swet(pay72, p)
    best72.append((sc, w, unm, b2c, txt))
    if sc > 0.35:
        print(f"  *** #12672 HIT w={w:2d} sc={sc:+.4f} unm={unm}/105 | {txt}")
best72.sort(reverse=True)
for sc, w, unm, b2c, txt in best72[:3]:
    print(f"  top w={w:2d} sc={sc:+.4f} unm={unm}/105 | key={b2c} | {txt}")
