import gzip, json, time
from pathlib import Path
import numpy as np
from numba import njit, prange

REPO_SWET = Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921")
OUT_DIR = Path(r"C:\Users\drajo\.gemini\antigravity\scratch\portugal-ancient-ciphers\phase54_raion")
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
m_dict = {'a':0,'b':1,'v':2,'w':2,'g':3,'d':4,'e':5,'j':6,'z':7,'i':8,'k':9,'l':10,'m':11,'n':12,'o':13,'p':14,'r':15,'s':16,'t':17,'u':18,'f':19,'h':20,'c':21,'q':26,'y':25,'x':20}
for k, v in m_dict.items(): MAP1[ord(k) - 97] = v

@njit(cache=True)
def score_grid_ger_rus(grid, n, map1, logp4):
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
            if c0 == 19 and c1 == 18: cyr[m] = 21; m += 1; i += 2; continue
            if (c0 == 8 or c0 == 24) and c1 == 0: cyr[m] = 29; m += 1; i += 2; continue
            if (c0 == 8 or c0 == 24) and c1 == 20: cyr[m] = 28; m += 1; i += 2; continue
        cyr[m] = map1[c0]; m += 1; i += 1
    if m < 4: return -99.0
    tot = 0.0
    for k in range(m - 3):
        idx = ((cyr[k] * 30 + cyr[k + 1]) * 30 + cyr[k + 2]) * 30 + cyr[k + 3]
        tot += logp4[idx]
    return tot / (m - 3)

@njit(cache=True)
def score_inv(arr, col_to_blk, map1, logp4):
    n = arr.shape[0]; w = col_to_blk.shape[0]
    H = n // w; rem = n % w
    blk_to_col = np.empty(w, dtype=np.int32)
    for col in range(w): blk_to_col[col_to_blk[col]] = col
    starts = np.empty(w, dtype=np.int32)
    pos = 0
    for b in range(w):
        starts[b] = pos
        pos += H + (1 if blk_to_col[b] < rem else 0)
    grid = np.empty(n, dtype=np.int32)
    for col in range(w):
        b = col_to_blk[col]; st = starts[b]
        clen = H + (1 if col < rem else 0)
        idx = col
        for r in range(clen):
            grid[idx] = arr[st + r]; idx += w
    return score_grid_ger_rus(grid, n, map1, logp4)

@njit(parallel=True, cache=True)
def ctrl_1a(arr, w, map1, logp4, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 101)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        out[d] = score_inv(arr, p, map1, logp4)
    return out

@njit(parallel=True, cache=True)
def ctrl_1b(arr, col_to_blk, map1, logp4, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    n = arr.shape[0]
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 131)
        s = arr.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            s[i], s[j] = s[j], s[i]
        out[d] = score_inv(s, col_to_blk, map1, logp4)
    return out

@njit(parallel=True, cache=True)
def sa_one(arr, w, map1, logp4, n_restarts, n_steps, seed0):
    scores = np.empty(n_restarts, dtype=np.float64)
    for r in prange(n_restarts):
        np.random.seed(seed0 + r * 7919)
        cur = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            cur[i], cur[j] = cur[j], cur[i]
        cur_sc = score_inv(arr, cur, map1, logp4)
        b_sc = cur_sc; b_p = cur.copy()
        t0, t1 = 0.5, 0.002
        for st in range(n_steps):
            T = t0 * ((t1 / t0) ** (st / n_steps))
            mv = np.random.randint(0, 4)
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
            else:
                i = np.random.randint(0, w - 1); j = np.random.randint(i + 1, w)
                while i < j:
                    cand[i], cand[j] = cand[j], cand[i]; i += 1; j -= 1
            c_sc = score_inv(arr, cand, map1, logp4)
            if c_sc >= cur_sc or np.random.random() < np.exp((c_sc - cur_sc) / T):
                cur = cand; cur_sc = c_sc
                if cur_sc > b_sc: b_sc = cur_sc; b_p = cur.copy()
        imp = True
        while imp:
            imp = False
            for i in range(w):
                for j in range(i + 1, w):
                    cand = b_p.copy(); cand[i], cand[j] = cand[j], cand[i]
                    sc = score_inv(arr, cand, map1, logp4)
                    if sc > b_sc + 1e-7: b_sc = sc; b_p = cand; imp = True
        scores[r] = b_sc
    return float(np.max(scores))

# --- #12111 (RAW BLIND TRANSCRIPT, ZERO EDITS!) ---
ct11_raw = "otveshteiecesdroosieeparkteinetiupdloeqsihrpnpoanaaloteaqnopugstanhpmsutrsintilvceoqrue" + "snmate"
assert len(ct11_raw) == 93
arr11 = np.array([ord(c) - 97 for c in ct11_raw], dtype=np.int32)
c2b_11 = np.array([4, 7, 11, 12, 10, 1, 3, 0, 2, 9, 5, 13, 8, 6], dtype=np.int32)

# Also check scan-verified reading of cursive letters (eparh, tcine, toeqs, alotc)
ct11_scan = "otveshteiecesdroosieeparhtcinetiupdtoeqsihrpnpoanaalotcaqnopugstanhpmsutrsintilvceoqruesnmate"
assert len(ct11_scan) == 93
arr11_scan = np.array([ord(c) - 97 for c in ct11_scan], dtype=np.int32)

t0 = time.time()
obs_raw = float(score_inv(arr11, c2b_11, MAP1, LOGP4))
obs_scan = float(score_inv(arr11_scan, c2b_11, MAP1, LOGP4))
print(f"#12111 observed (RAW blind): {obs_raw:+.5f} | (scan-verified t/c/h): {obs_scan:+.5f}")

# Run controls on RAW BLIND transcript (most conservative!) AND scan-verified!
for tag, arr, obs in [("12111_raw_blind", arr11, obs_raw), ("12111_scan_verified", arr11_scan, obs_scan)]:
    c1a = ctrl_1a(arr, 14, MAP1, LOGP4, 5000, 202612271)
    c1b = ctrl_1b(arr, c2b_11, MAP1, LOGP4, 5000, 202612272)
    rng = np.random.default_rng(202612273)
    c2 = []
    for k in range(20):
        sh = arr.copy(); rng.shuffle(sh)
        c2.append(sa_one(sh, 14, MAP1, LOGP4, 128, 35000, 500000 + k * 10000))
    c2 = np.array(c2)
    print(f"\n[{tag}] obs={obs:+.5f}")
    print(f"  1a (5k rand keys): mean={c1a.mean():+.4f} sd={c1a.std():.4f} max={c1a.max():+.4f} ge={int((c1a>=obs).sum())}/5000 z={(obs-c1a.mean())/c1a.std():+.2f}")
    print(f"  1b (5k shuf CTs) : mean={c1b.mean():+.4f} sd={c1b.std():.4f} max={c1b.max():+.4f} ge={int((c1b>=obs).sum())}/5000 z={(obs-c1b.mean())/c1b.std():+.2f}")
    print(f"  2  (20 SA nulls) : mean={c2.mean():+.4f} sd={c2.std():.4f} max={c2.max():+.4f} ge={int((c2>=obs).sum())}/20 z={(obs-c2.mean())/c2.std():+.2f}")

# --- #12110 (RAW BLIND TRANSCRIPT: catzn, eeigk, 62 chars, w=6 surviving of 7) ---
ct10 = "yohdhmaoshmvkctcanricatznvdimsyndpeeigkklaptlkleruiiuiaalrait"
# wait check length: eeigk (5) -> let's count!
ct10 = "yohdhmaoshmvkctcanricatznvdimsyndpeeeigkklaptlkleruiiuiaalrait"
assert len(ct10) == 62
arr10 = np.array([ord(c) - 97 for c in ct10], dtype=np.int32)
# b->c = [1, 0, 5, 2, 3, 4] => c->b = [1, 0, 3, 4, 5, 2]
c2b_10 = np.array([1, 0, 3, 4, 5, 2], dtype=np.int32)
obs10 = float(score_inv(arr10, c2b_10, MAP1, LOGP4))
c1a_10 = ctrl_1a(arr10, 6, MAP1, LOGP4, 5000, 202612274)
c1b_10 = ctrl_1b(arr10, c2b_10, MAP1, LOGP4, 5000, 202612275)
# Exact exhaustive null over all 6!=720 permutations on 100 shuffled CTs!
import itertools
rng10 = np.random.default_rng(202612276)
all_p6 = np.array(list(itertools.permutations(range(6))), dtype=np.int32)
c2_10 = []
for k in range(50):
    sh = arr10.copy(); rng10.shuffle(sh)
    best_null = max(float(score_inv(sh, p, MAP1, LOGP4)) for p in all_p6)
    c2_10.append(best_null)
c2_10 = np.array(c2_10)
print(f"\n[12110_raw_blind] obs={obs10:+.5f}")
print(f"  1a (5k rand keys): mean={c1a_10.mean():+.4f} sd={c1a_10.std():.4f} max={c1a_10.max():+.4f} ge={int((c1a_10>=obs10).sum())}/5000 z={(obs10-c1a_10.mean())/c1a_10.std():+.2f}")
print(f"  1b (5k shuf CTs) : mean={c1b_10.mean():+.4f} sd={c1b_10.std():.4f} max={c1b_10.max():+.4f} ge={int((c1b_10>=obs10).sum())}/5000 z={(obs10-c1b_10.mean())/c1b_10.std():+.2f}")
print(f"  2  (50 EXACT 6! nulls): mean={c2_10.mean():+.4f} sd={c2_10.std():.4f} max={c2_10.max():+.4f} ge={int((c2_10>=obs10).sum())}/50 z={(obs10-c2_10.mean())/c2_10.std():+.2f}")
print(f"\nDone in {time.time()-t0:.1f}s")
