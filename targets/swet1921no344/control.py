"""Zero-leakage external statistical controls for Catalogue #6252 (swet1921no344).

Uses strictly external frozen targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}
(zero #6252 leakage), with the 38 physically scissored digits at the bottom of
CAW-WBH I.301.8.660/3 p. 47 and the single typewriter dot in 5.174 masked (-1):
  - Ctrl 1a: 5,000 random width-20 column permutations (SWET-TB + pure DVP 4-gram)
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 066 (SWET-TB + pure DVP 4-gram)
  - Ctrl 2 : 20 search-matched SA refits on shuffled CTs (W=20, 48 restarts x 25,000 steps)
  - Blind check: naive first-5 truncation of the three 6-digit groups (30094/63202/97340)
"""
import gzip
import json
import sys
import time
from pathlib import Path
import numpy as np
from numba import njit, prange

ROOT = Path(__file__).resolve().parent
REPO_SWET = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921"
)
ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_066 = np.array([5, 12, 17, 0, 7, 14, 16, 1, 8, 11, 4, 3, 6, 18, 19, 15, 13, 9, 2, 10], dtype=np.int32)
N_TOTAL = 628
W = 20

RAW_LINES = [
    "26084 24348 34783 52164 46434 70634 91583",
    "29120 86313 80411 41818 01461 93022 90426 41792 36118 08940 07546 40351 11983",
    "83955 01666 84114 56911 21195 00025 15114 300094 24802 36394 56507 94660 74572",
    "21379 95232 38158 79238 55981 93194 42985 34952 00059 35596 42712 81291 99555",
    "10055 5?174 632023 61944 40274 00050 94124 04119 16868 32512 15027 71820 72129",
    "19532 37300 21703 73433 70627 26867 68372 38413 12700 91521 39283 91030 82905",
    "29396 79369 02949 00516 32753 00075 67799 62662 38682 63431 43282 84534 85815",
    "08991 30520 99950 20932 02009 75608 92957 56084 51069 93868 51674 38037 23169",
    "41822 80533 01520 973409 92743 00100 24487 11217 81339 78973 14612 22403 51144",
    "51375 00415 03428 25259 07432 54644 24408 84577 93564 29921 64149 10624 74528",
    "12019",
]
COUNTERS = {"00025", "00050", "00075", "00100"}


def build_payload(six_map):
    toks = " ".join(RAW_LINES).split()[1:]
    fields = [six_map.get(t, t) for t in toks if t not in COUNTERS]
    seq = "".join((f[:2] + f[3:]) if i < 10 else f for i, f in enumerate(fields))
    assert len(seq) == 590
    pad = seq + "?" * (N_TOTAL - len(seq))
    return np.array([-1 if ch == "?" else int(ch) for ch in pad], dtype=np.int32)


def load_external_models():
    km, pc = {}, {}
    for line in (REPO_SWET / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 2 and len(p[0]) == 2 and p[0].isdigit():
            km[p[0]] = p[1]
            if len(p) >= 3 and p[2].isdigit():
                pc[p[0]] = int(p[2])
    bi = np.zeros((100, 100), dtype=float)
    for line in (REPO_SWET / "contacts.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 3 and p[0].isdigit() and p[1].isdigit():
            bi[int(p[0]), int(p[1])] = float(p[2])

    raw = np.frombuffer(gzip.decompress((REPO_SWET / "dvp.u32.gz").read_bytes()), dtype="<u4")
    h, start = raw[:30].astype(float), 30
    prob = [None, (h + 50.0 / 30.0) / (h.sum() + 50.0)]
    for j, wt in ((2, 50.0), (3, 25.0), (4, 12.0)):
        old = h
        h = raw[start:start + 30**j].astype(float)
        prob.append((h + wt * np.tile(prob[-1], 30)) / np.repeat(old + wt, 30))
        start += len(h)
    lp4 = np.log(prob[4]).astype(np.float32)

    counts = np.array([pc.get(f"{i:02d}", 0) + 1.0 for i in range(100)], dtype=float)
    hh = counts.reshape(10, 10)
    digits = (hh.sum(0) + hh.sum(1)) / (2 * counts.sum())
    pv = counts / counts.sum()
    base = np.log(pv / np.outer(digits, digits).ravel())
    for i in range(100):
        if km.get(f"{i:02d}", "?") == "?":
            base[i] = min(base[i], -2.8)
    contact = np.log((bi + 28 * pv) / (bi.sum(1, keepdims=True) + 28) / pv)
    pairs = np.zeros((101, 101))
    pairs[:100, :100] = base + 0.66 * contact
    pairs[100, :100] = base

    def fold(v):
        if not v or v in ("?", ".", '"'):
            return ""
        out = ""
        for ch in v.lower():
            if ch == "ё": ch = "е"
            elif ch == "й": ch = "и"
            elif ch == "ъ": ch = "ь"
            if ch in ABC: out += ch
        return out

    letters = [fold(km.get(f"{i:02d}", "")) for i in range(100)] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array([sum(ABC.index(ch) * (30**i) for i, ch in enumerate(reversed(s))) for s in contexts], dtype=np.int64)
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
    tb = (0.72 * pairs[None, :, :] + 0.97 * gain).astype(np.float32)
    tb[:, :, 100] = 0.0

    din_len = np.zeros(100, dtype=np.int32)
    din_ch = np.full((100, 4), -1, dtype=np.int32)
    for i, text in enumerate(letters[:100]):
        din_len[i] = len(text)
        for j, ch in enumerate(text[:4]):
            din_ch[i, j] = ABC.index(ch)

    return tb, lp4, din_len, din_ch


@njit(cache=True)
def score_tb_masked(ct, col_to_blk, tb):
    n = ct.shape[0]; w = col_to_blk.shape[0]
    H = n // w; rem = n % w
    b2c = np.empty(w, dtype=np.int32)
    for col in range(w): b2c[col_to_blk[col]] = col
    starts = np.empty(w, dtype=np.int32)
    pos = 0
    for b in range(w):
        starts[b] = pos
        pos += H + (1 if b2c[b] < rem else 0)
    grid = np.empty(n, dtype=np.int32)
    for col in range(w):
        b = col_to_blk[col]; st = starts[b]
        clen = H + (1 if col < rem else 0)
        idx = col
        for r in range(clen):
            grid[idx] = ct[st + r]; idx += w
    a_prev = 100; b_prev = 100; tot = 0.0; valid = 0; m = n // 2
    for i in range(m):
        d1 = grid[2 * i]; d2 = grid[2 * i + 1]
        if d1 < 0 or d2 < 0:
            a_prev = 100; b_prev = 100
        else:
            sg = d1 * 10 + d2
            tot += tb[a_prev, b_prev, sg]
            valid += 1
            a_prev = b_prev; b_prev = sg
    return tot / valid if valid > 20 else -10.0


@njit(cache=True)
def score_dvp4_masked(ct, col_to_blk, lp4, din_len, din_ch):
    n = ct.shape[0]; w = col_to_blk.shape[0]
    H = n // w; rem = n % w
    b2c = np.empty(w, dtype=np.int32)
    for col in range(w): b2c[col_to_blk[col]] = col
    starts = np.empty(w, dtype=np.int32)
    pos = 0
    for b in range(w):
        starts[b] = pos
        pos += H + (1 if b2c[b] < rem else 0)
    grid = np.empty(n, dtype=np.int32)
    for col in range(w):
        b = col_to_blk[col]; st = starts[b]
        clen = H + (1 if col < rem else 0)
        idx = col
        for r in range(clen):
            grid[idx] = ct[st + r]; idx += w
    letters = np.empty(n * 2, dtype=np.int32)
    nlet = 0; run = 0; tot = 0.0; cnt = 0; m = n // 2
    for i in range(m):
        d1 = grid[2 * i]; d2 = grid[2 * i + 1]
        if d1 < 0 or d2 < 0:
            run = 0
            continue
        sg = d1 * 10 + d2
        L = din_len[sg]
        if L == 0:
            run = 0
            continue
        for j in range(L):
            letters[nlet] = din_ch[sg, j]
            nlet += 1; run += 1
            if run >= 4:
                idx = ((letters[nlet-4]*30 + letters[nlet-3])*30 + letters[nlet-2])*30 + letters[nlet-1]
                tot += lp4[idx]
                cnt += 1
    return tot / cnt if cnt > 10 else -10.0


@njit(parallel=True, cache=True)
def sa_refit_w20(ct, tb, n_restarts, n_steps, seed0):
    w = 20
    scores = np.empty(n_restarts, dtype=np.float64)
    perms = np.empty((n_restarts, w), dtype=np.int32)
    for r in prange(n_restarts):
        np.random.seed(seed0 + r * 7919)
        cur = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            cur[i], cur[j] = cur[j], cur[i]
        cur_sc = score_tb_masked(ct, cur, tb)
        b_sc = cur_sc; b_p = cur.copy()
        t0, t1 = 0.50, 0.004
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
                blen = np.random.randint(2, 7)
                src = np.random.randint(0, w - blen + 1)
                dst = np.random.randint(0, w - blen + 1)
                if src != dst:
                    tmp = np.empty(w - blen, dtype=np.int32)
                    t = 0
                    for k in range(w):
                        if k < src or k >= src + blen: tmp[t] = cur[k]; t += 1
                    for k in range(dst): cand[k] = tmp[k]
                    for k in range(blen): cand[dst + k] = cur[src + k]
                    for k in range(dst, w - blen): cand[k + blen] = tmp[k]
            c_sc = score_tb_masked(ct, cand, tb)
            if c_sc >= cur_sc or np.random.random() < np.exp((c_sc - cur_sc) / T):
                cur = cand; cur_sc = c_sc
                if cur_sc > b_sc: b_sc = cur_sc; b_p = cur.copy()
        improved = True
        while improved:
            improved = False
            for i in range(w - 1):
                for j in range(i + 1, w):
                    cand = b_p.copy()
                    cand[i], cand[j] = cand[j], cand[i]
                    c_sc = score_tb_masked(ct, cand, tb)
                    if c_sc > b_sc + 1e-6:
                        b_sc = c_sc; b_p = cand; improved = True
        scores[r] = b_sc
        for k in range(w): perms[r, k] = b_p[k]
    bi = int(np.argmax(scores))
    return scores[bi], perms[bi]


def main():
    t0 = time.time()
    tb, lp4, din_len, din_ch = load_external_models()
    ct_obs = build_payload({"300094": "30094", "632023": "62023", "973409": "73409"})
    ct_naive = build_payload({"300094": "30094", "632023": "63202", "973409": "97340"})

    c2b = np.empty(W, dtype=np.int32)
    for b, c in enumerate(ORDER_066):
        c2b[c] = b

    obs_tb = float(score_tb_masked(ct_obs, c2b, tb))
    obs_dvp = float(score_dvp4_masked(ct_obs, c2b, lp4, din_len, din_ch))
    naive_tb = float(score_tb_masked(ct_naive, c2b, tb))
    naive_dvp = float(score_dvp4_masked(ct_naive, c2b, lp4, din_len, din_ch))
    print(f"Observed Order 066: SWET-TB={obs_tb:+.4f}, DVP4={obs_dvp:+.4f}", flush=True)
    print(f"Naive 6->5 trunc  : SWET-TB={naive_tb:+.4f}, DVP4={naive_dvp:+.4f}", flush=True)

    # Ctrl 1a: 5,000 random width-20 permutations
    rng = np.random.default_rng(625201)
    r1a_tb = np.empty(5000); r1a_dvp = np.empty(5000)
    for k in range(5000):
        p = rng.permutation(W).astype(np.int32)
        r1a_tb[k] = score_tb_masked(ct_obs, p, tb)
        r1a_dvp[k] = score_dvp4_masked(ct_obs, p, lp4, din_len, din_ch)
    z1a_tb = float((obs_tb - r1a_tb.mean()) / r1a_tb.std())
    z1a_dvp = float((obs_dvp - r1a_dvp.mean()) / r1a_dvp.std())
    print(f"Ctrl 1a (5,000 random W=20): TB mean={r1a_tb.mean():+.4f} sd={r1a_tb.std():.4f} max={r1a_tb.max():+.4f} z={z1a_tb:+.2f} exc={int(np.sum(r1a_tb>=obs_tb))}/5000", flush=True)
    print(f"Ctrl 1a DVP4 alone         : mean={r1a_dvp.mean():+.4f} sd={r1a_dvp.std():.4f} max={r1a_dvp.max():+.4f} z={z1a_dvp:+.2f} exc={int(np.sum(r1a_dvp>=obs_dvp))}/5000", flush=True)

    # Ctrl 1b: 5,000 shuffled ciphertexts (preserving exact mask locations!)
    vis_idx = np.where(ct_obs >= 0)[0]
    vis_vals = ct_obs[vis_idx].copy()
    r1b_tb = np.empty(5000); r1b_dvp = np.empty(5000)
    buf = ct_obs.copy()
    for k in range(5000):
        buf[vis_idx] = rng.permutation(vis_vals)
        r1b_tb[k] = score_tb_masked(buf, c2b, tb)
        r1b_dvp[k] = score_dvp4_masked(buf, c2b, lp4, din_len, din_ch)
    z1b_tb = float((obs_tb - r1b_tb.mean()) / r1b_tb.std())
    z1b_dvp = float((obs_dvp - r1b_dvp.mean()) / r1b_dvp.std())
    print(f"Ctrl 1b (5,000 shuf CTs)   : TB mean={r1b_tb.mean():+.4f} sd={r1b_tb.std():.4f} max={r1b_tb.max():+.4f} z={z1b_tb:+.2f} exc={int(np.sum(r1b_tb>=obs_tb))}/5000", flush=True)
    print(f"Ctrl 1b DVP4 alone         : mean={r1b_dvp.mean():+.4f} sd={r1b_dvp.std():.4f} max={r1b_dvp.max():+.4f} z={z1b_dvp:+.2f} exc={int(np.sum(r1b_dvp>=obs_dvp))}/5000", flush=True)

    # Ctrl 2: 20 search-matched SA refits on shuffled CTs (48 restarts x 25,000 steps each)
    r2_tb = []; r2_dvp = []
    for t in range(20):
        buf = ct_obs.copy()
        buf[vis_idx] = rng.permutation(vis_vals)
        sc_t, perm_t = sa_refit_w20(buf, tb, 48, 25000, 6252000 + t * 1000)
        dvp_t = float(score_dvp4_masked(buf, perm_t, lp4, din_len, din_ch))
        r2_tb.append(float(sc_t)); r2_dvp.append(dvp_t)
    r2_tb_a = np.array(r2_tb); r2_dvp_a = np.array(r2_dvp)
    print(f"Ctrl 2 (20 SA refits 48x25k): TB mean={r2_tb_a.mean():+.4f} sd={r2_tb_a.std():.4f} max={r2_tb_a.max():+.4f} margin={obs_tb-r2_tb_a.max():+.4f} exc={int(np.sum(r2_tb_a>=obs_tb))}/20", flush=True)
    print(f"Ctrl 2 DVP4 alone           : mean={r2_dvp_a.mean():+.4f} sd={r2_dvp_a.std():.4f} max={r2_dvp_a.max():+.4f} margin={obs_dvp-r2_dvp_a.max():+.4f} exc={int(np.sum(r2_dvp_a>=obs_dvp))}/20", flush=True)

    res = {
        "target": "swet1921no344",
        "catalogue_id": 6252,
        "width": W,
        "payload_digits": N_TOTAL,
        "visible_digits": 589,
        "masked_digits": 39,
        "order_066": ORDER_066.tolist(),
        "observed": {
            "swet_tb": round(obs_tb, 4),
            "dvp4": round(obs_dvp, 4),
        },
        "naive_first5_truncation_blind": {
            "swet_tb": round(naive_tb, 4),
            "dvp4": round(naive_dvp, 4),
            "z_vs_ctrl1a_tb": round(float((naive_tb - r1a_tb.mean()) / r1a_tb.std()), 2),
            "exceed_ctrl1a_tb": f"{int(np.sum(r1a_tb >= naive_tb))}/5000",
        },
        "ctrl1a_5000_random_orders": {
            "n": 5000,
            "swet_tb": {
                "mean": round(float(r1a_tb.mean()), 4),
                "sd": round(float(r1a_tb.std()), 4),
                "max": round(float(r1a_tb.max()), 4),
                "z": round(z1a_tb, 2),
                "exceedances": int(np.sum(r1a_tb >= obs_tb)),
                "p_upper": 0.0002 if int(np.sum(r1a_tb >= obs_tb)) == 0 else round(float(np.mean(r1a_tb >= obs_tb)), 6),
            },
            "dvp4": {
                "mean": round(float(r1a_dvp.mean()), 4),
                "sd": round(float(r1a_dvp.std()), 4),
                "max": round(float(r1a_dvp.max()), 4),
                "z": round(z1a_dvp, 2),
                "exceedances": int(np.sum(r1a_dvp >= obs_dvp)),
            },
        },
        "ctrl1b_5000_shuffled_cts": {
            "n": 5000,
            "swet_tb": {
                "mean": round(float(r1b_tb.mean()), 4),
                "sd": round(float(r1b_tb.std()), 4),
                "max": round(float(r1b_tb.max()), 4),
                "z": round(z1b_tb, 2),
                "exceedances": int(np.sum(r1b_tb >= obs_tb)),
            },
            "dvp4": {
                "mean": round(float(r1b_dvp.mean()), 4),
                "sd": round(float(r1b_dvp.std()), 4),
                "max": round(float(r1b_dvp.max()), 4),
                "z": round(z1b_dvp, 2),
                "exceedances": int(np.sum(r1b_dvp >= obs_dvp)),
            },
        },
        "ctrl2_20_sa_refits_48x25000": {
            "n": 20,
            "restarts": 48,
            "steps_per_restart": 25000,
            "swet_tb": {
                "mean": round(float(r2_tb_a.mean()), 4),
                "sd": round(float(r2_tb_a.std()), 4),
                "max": round(float(r2_tb_a.max()), 4),
                "margin": round(float(obs_tb - r2_tb_a.max()), 4),
                "exceedances": int(np.sum(r2_tb_a >= obs_tb)),
            },
            "dvp4": {
                "mean": round(float(r2_dvp_a.mean()), 4),
                "sd": round(float(r2_dvp_a.std()), 4),
                "max": round(float(r2_dvp_a.max()), 4),
                "margin": round(float(obs_dvp - r2_dvp_a.max()), 4),
                "exceedances": int(np.sum(r2_dvp_a >= obs_dvp)),
            },
        },
        "elapsed_seconds": round(time.time() - t0, 1),
    }
    (ROOT / "control_results.json").write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Saved control_results.json in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
