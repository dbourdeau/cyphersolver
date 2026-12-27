import gzip, json, re, time
from pathlib import Path
import numpy as np
from numba import njit, prange

REPO_SWET = Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921")
WBH_A = Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\research\hunt_2026-12-22\wbh_a\transcripts")
OUT = Path(r"C:\Users\drajo\.gemini\antigravity\scratch\portugal-ancient-ciphers\phase55_top10\controls_12104.json")

raw_lm = np.frombuffer(gzip.decompress((REPO_SWET / "dvp.u32.gz").read_bytes()), dtype="<u4")
h, start = raw_lm[:30].astype(float), 30
prob = [None, (h + 50 / 30) / (h.sum() + 50)]
for j, weight in ((2, 50), (3, 25), (4, 12)):
    old = h
    h = raw_lm[start : start + 30**j].astype(float)
    prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
    start += len(h)
LOGP4 = np.log(prob[4]).astype(np.float32)

MAP1 = np.zeros(26, dtype=np.int32)
m_dict = {
    'a':0,'b':1,'v':2,'w':2,'g':3,'d':4,'e':5,'j':6,'z':7,'i':8,'k':9,'l':10,
    'm':11,'n':12,'o':13,'p':14,'r':15,'s':16,'t':17,'u':18,'f':19,'h':20,
    'c':21,'q':26,'y':25,'x':20
}
for k, v in m_dict.items(): MAP1[ord(k) - 97] = v

@njit(cache=True)
def score_grid(grid, n, map1, logp4):
    cyr = np.empty(n, dtype=np.int32)
    m = 0; i = 0
    while i < n:
        c0 = grid[i]
        if i + 3 < n and c0 == 19 and grid[i+1] == 18 and grid[i+2] == 2 and grid[i+3] == 7:
            cyr[m] = 22; m += 1; i += 4; continue
        if i + 2 < n and c0 == 18 and grid[i+1] == 2 and grid[i+2] == 7:
            cyr[m] = 23; m += 1; i += 3; continue
        if i + 1 < n:
            c1 = grid[i + 1]
            if c0 == 2 and c1 == 7: cyr[m] = 22; m += 1; i += 2; continue
            if c0 == 18 and c1 == 7: cyr[m] = 23; m += 1; i += 2; continue
            if c0 == 25 and c1 == 7: cyr[m] = 6; m += 1; i += 2; continue
            if c0 == 10 and c1 == 7: cyr[m] = 20; m += 1; i += 2; continue
            if c0 == 19 and c1 == 18: cyr[m] = 21; m += 1; i += 2; continue
            if (c0 == 8 or c0 == 24) and c1 == 0: cyr[m] = 29; m += 1; i += 2; continue
            if (c0 == 8 or c0 == 24) and c1 == 20: cyr[m] = 28; m += 1; i += 2; continue
        cyr[m] = map1[c0]; m += 1; i += 1
    tot = 0.0
    for k in range(m - 3):
        idx = ((cyr[k]*30 + cyr[k+1])*30 + cyr[k+2])*30 + cyr[k+3]
        tot += logp4[idx]
    return tot / (m - 3)

@njit(cache=True)
def score_b2c(arr, b2c, map1, logp4):
    n = arr.shape[0]; w = b2c.shape[0]
    H = n // w; rem = n % w
    grid = np.empty(n, dtype=np.int32)
    pos = 0
    for b in range(w):
        col = b2c[b]
        clen = H + (1 if col < rem else 0)
        idx = col
        for r in range(clen):
            grid[idx] = arr[pos]; pos += 1; idx += w
    return score_grid(grid, n, map1, logp4)

@njit(parallel=True, cache=True)
def random_key_null(arr, w, n_trials, map1, logp4, seed0):
    out = np.empty(n_trials, dtype=np.float64)
    for t in prange(n_trials):
        np.random.seed(seed0 + t * 1009)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        out[t] = score_b2c(arr, p, map1, logp4)
    return out

@njit(parallel=True, cache=True)
def shuffled_ct_null(arr, b2c, n_trials, map1, logp4, seed0):
    out = np.empty(n_trials, dtype=np.float64)
    n = arr.shape[0]
    for t in prange(n_trials):
        np.random.seed(seed0 + t * 2029)
        sh = arr.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            sh[i], sh[j] = sh[j], sh[i]
        out[t] = score_b2c(sh, b2c, map1, logp4)
    return out

@njit(parallel=True, cache=True)
def sa_search(arr, w, map1, logp4, n_restarts, n_steps, seed0):
    scores = np.empty(n_restarts, dtype=np.float64)
    for r in prange(n_restarts):
        np.random.seed(seed0 + r * 7919)
        cur = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            cur[i], cur[j] = cur[j], cur[i]
        cur_sc = score_b2c(arr, cur, map1, logp4)
        b_sc = cur_sc
        t0, t1 = 0.45, 0.004
        for st in range(n_steps):
            T = t0 * ((t1 / t0) ** (st / n_steps))
            cand = cur.copy()
            mv = np.random.randint(0, 3)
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
            else:
                i = np.random.randint(0, w - 1); j = np.random.randint(i + 1, w)
                while i < j:
                    cand[i], cand[j] = cand[j], cand[i]; i += 1; j -= 1
            c_sc = score_b2c(arr, cand, map1, logp4)
            if c_sc >= cur_sc or np.random.random() < np.exp((c_sc - cur_sc) / T):
                cur = cand; cur_sc = c_sc
                if cur_sc > b_sc: b_sc = cur_sc
        scores[r] = b_sc
    return float(np.max(scores))

# Scan-verified 379-letter transcription (using r19.passA + scan-checked iurud, eskos, neott, erlrv, rlbst, zakum, olrad, eqveq, qvri)
groups_scan = [
    "igdsi", "otili", "oltei",
    "griph", "vrotg", "ooaok", "sietr", "bvant", "oooni",
    "esvae", "nesnu", "eskos", "sipol", "osokr", "tkokp",
    "iurud", "apras", "ogtiz", "aeovp", "redht", "uaras",
    "rpgis", "onsve", "nriam", "iastr", "deevi", "neott",
    "ygaas", "kvopp", "vesso", "erlrv", "drakt", "hekso",
    "rlbst", "nvihs", "viiog", "rhant", "zakum", "tchdi",
    "nsvaa", "vnsan", "lkoeo", "tpopf", "ordti", "rkdub",
    "otiue", "qadti", "emrut", "eothv", "rpmyl", "ikyru",
    "loiai", "tatat", "aohud", "dyood", "tosed", "olrad",
    "eqveq", "istut", "avine", "dqegg", "inagv", "enaoq",
    "rbzel", "dalaa", "jlizt", "otsoz", "essay", "egoag",
    "trbhh", "ksoae", "ogapo", "tkreq", "uriie", "orkog",
    "qvri"
]
ct_scan = "".join(groups_scan)
arr_scan = np.array([ord(c)-97 for c in ct_scan], dtype=np.int32)
b2c_scan = np.array([9, 15, 8, 2, 4, 11, 13, 17, 18, 7, 14, 10, 5, 3, 0, 1, 12, 16, 6], dtype=np.int32)

# Raw blind r19.passA (378 letters, verbatim before scan inspection)
rawA = (WBH_A / "r19.passA.txt").read_text(encoding='utf-8')
gA = [g for ln in rawA.splitlines() if ln.strip() and not ln.startswith('#') and not ln.startswith('==') for g in ln.split()][1:]
ct_raw = "".join(gA)
arr_raw = np.array([ord(c)-97 for c in ct_raw], dtype=np.int32)
b2c_raw = np.array([7, 13, 6, 17, 2, 9, 11, 15, 18, 5, 12, 8, 3, 1, 0, 16, 10, 14, 4], dtype=np.int32)

results = {}
for label, arr, b2c in [("raw_blind_378", arr_raw, b2c_raw), ("scan_verified_379", arr_scan, b2c_scan)]:
    t0 = time.time()
    sc = float(score_b2c(arr, b2c, MAP1, LOGP4))
    rk = random_key_null(arr, 19, 5000, MAP1, LOGP4, 1001)
    sh = shuffled_ct_null(arr, b2c, 5000, MAP1, LOGP4, 2002)
    sa_nulls = []
    rng = np.random.default_rng(3003)
    for k in range(20):
        s_arr = arr.copy()
        rng.shuffle(s_arr)
        sa_nulls.append(sa_search(s_arr, 19, MAP1, LOGP4, 48, 25000, 4000 + k * 500))
    sa_nulls = np.array(sa_nulls)
    res = {
        "n_chars": int(len(arr)),
        "score": round(sc, 6),
        "random_key_5000": {
            "mean": round(float(rk.mean()), 6), "std": round(float(rk.std()), 6),
            "max": round(float(rk.max()), 6), "exceed": int((rk >= sc).sum()),
            "z": round(float((sc - rk.mean()) / rk.std()), 2)
        },
        "shuffled_ct_5000": {
            "mean": round(float(sh.mean()), 6), "std": round(float(sh.std()), 6),
            "max": round(float(sh.max()), 6), "exceed": int((sh >= sc).sum()),
            "z": round(float((sc - sh.mean()) / sh.std()), 2)
        },
        "sa_refit_20": {
            "mean": round(float(sa_nulls.mean()), 6), "std": round(float(sa_nulls.std()), 6),
            "max": round(float(sa_nulls.max()), 6), "exceed": int((sa_nulls >= sc).sum()),
            "z": round(float((sc - sa_nulls.mean()) / sa_nulls.std()), 2)
        },
        "elapsed_s": round(time.time() - t0, 1)
    }
    results[label] = res
    print(f"\n=== {label} ===")
    print(json.dumps(res, indent=2))

# Also print the clean scan-verified plaintext!
grid = [''] * len(ct_scan)
H, rem = divmod(len(ct_scan), 19)
pos = 0
for b in range(19):
    col = int(b2c_scan[b]); clen = H + (1 if col < rem else 0)
    for r in range(clen):
        grid[col + r * 19] = ct_scan[pos]; pos += 1
pt = "".join(grid)
print("\n=== CLEAN SCAN-VERIFIED PLAINTEXT (379 chars) ===")
for r in range(20):
    print(f"R{r:02d}: {pt[r*19:(r+1)*19]}")
OUT.write_text(json.dumps(results, indent=2), encoding="utf-8")
