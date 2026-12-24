import os, re, json, math, random, time
import numpy as np
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

SCRATCH = r"C:\Users\agp1p\.gemini\antigravity\brain\71da382a-6e97-411a-9c21-a5a36d18b095\scratch\decode_179\target_355"

# 100% generic Spanish syllable inventory (zero Sicily/Messina/war/1718 vocabulary)
VOCAB = sorted(set([
    "a","b","c","d","e","f","g","h","i","l","m","n","o","p","q","r","s","t","u","y",
    "al","an","ar","as",
    "ba","be","bi","bo","bu",
    "ca","ce","ci","co","cu",
    "da","de","di","do","du",
    "el","en","er","es",
    "fa","fe","fi","fo","fu",
    "ga","ge","gi","go","gu",
    "ha","he","hi",
    "la","le","li","lo","lu",
    "ma","me","mi","mo","mu",
    "na","ne","ni","no","nu",
    "ol","on","or","os",
    "pa","pe","pi","po","pu",
    "ra","re","ri","ro","ru",
    "sa","se","si","so","su",
    "ta","te","ti","to","tu",
    "ya","yo",
    "que","con","por","los","les","cion","men","ren","ran","tar","tra","dad","tad","nos","mas","man","par","pre","pro","sen"
]))

FIRST_RANK = {
    'a':0,'b':1,'c':2,'d':3,'e':4,'f':5,'g':6,'h':7,
    'l':8,'m':9,'n':10,'o':11,'p':12,'q':13,'r':14,
    's':15,'t':16,'u':17,'v':18,'i':19,'y':19
}

VOCAB_CHARS = [tuple(ord(c) - 97 for c in s) for s in VOCAB]
VOCAB_R1 = [FIRST_RANK[s[0]] for s in VOCAB]
V_SIZE = len(VOCAB)

VOCAB_CC = []
for chs in VOCAB_CHARS:
    cc = [0] * 26
    for c in chs:
        cc[c] += 1
    VOCAB_CC.append(tuple(cc))

INV_MAT = [[0.0] * V_SIZE for _ in range(V_SIZE)]
DIFF_R1 = [[0] * V_SIZE for _ in range(V_SIZE)]
for u in range(V_SIZE):
    for v in range(V_SIZE):
        if VOCAB_R1[u] != VOCAB_R1[v]:
            DIFF_R1[u][v] = 1
        if VOCAB_R1[u] > VOCAB_R1[v]:
            INV_MAT[u][v] = 1.0 + 0.18 * (VOCAB_R1[u] - VOCAB_R1[v])
        elif VOCAB_R1[u] == VOCAB_R1[v] and VOCAB[u] > VOCAB[v]:
            INV_MAT[u][v] = 0.15

def build_quijote_models():
    raw = open(os.path.join(SCRATCH, "don_quijote.txt"), encoding="utf-8", errors="ignore").read()
    s = raw.find("En un lugar de la Mancha")
    e = raw.find("End of the Project Gutenberg")
    raw = raw[s:e if e != -1 else len(raw)]
    trans = str.maketrans("áéíóúüñÁÉÍÓÚÜÑ", "aeiouunaeiouun")
    clean_words = re.findall(r"[a-z]+", raw.translate(trans).lower())

    # Unigram char distribution
    all_chars = "".join(clean_words)
    ccnt = Counter(all_chars)
    ctot = sum(ccnt.values())
    es_uni = [max(1e-5, ccnt.get(chr(97 + i), 0) / ctot) for i in range(26)]

    # Word + bigram lexicon (with 17th-18th c. Spanish v->b orthographic variant)
    wcnt = Counter()
    for w in clean_words:
        wcnt[w] += 1
        wb = w.replace("v", "b")
        if wb != w: wcnt[wb] += 1
    tot_w = len(clean_words)
    VALID_1 = {"a", "y", "o", "e"}
    wlogp = {w: math.log(c / tot_w) for w, c in wcnt.items() if c >= 2 and (len(w) >= 2 or w in VALID_1)}

    bgcnt = Counter()
    for i in range(len(clean_words) - 1):
        w1, w2 = clean_words[i], clean_words[i + 1]
        bgcnt[w1 + w2] += 1
        w1b, w2b = w1.replace("v", "b"), w2.replace("v", "b")
        if (w1b, w2b) != (w1, w2):
            bgcnt[w1b + w2b] += 1
    for phr, c in bgcnt.items():
        if c >= 8 and len(phr) >= 4:
            lp = math.log(c / tot_w) + 1.2
            if phr not in wlogp or lp > wlogp[phr]:
                wlogp[phr] = lp
    return es_uni, wlogp

_LM4 = None
_LM5 = None
_ES_UNI = None
_WLOGP = None

def _init_worker(es_uni, wlogp):
    global _LM4, _LM5, _ES_UNI, _WLOGP
    _LM4 = np.load(os.path.join(SCRATCH, "es_lm4_interp.npy"), mmap_mode="r")
    _LM5 = np.load(os.path.join(SCRATCH, "es_lm5_interp.npy"), mmap_mode="r")
    _ES_UNI = es_uni
    _WLOGP = wlogp

def viterbi_span(text, wlogp):
    n = len(text)
    if n == 0:
        return 0.0
    dp = [-1e9] * (n + 1)
    dp[0] = 0.0
    for i in range(n):
        base = dp[i]
        v1 = base - 4.5
        if v1 > dp[i + 1]:
            dp[i + 1] = v1
        end = n if i + 14 > n else i + 14
        for j in range(i + 1, end + 1):
            lp = wlogp.get(text[i:j])
            if lp is not None:
                val = base + lp - 1.5
                if val > dp[j]:
                    dp[j] = val
    return dp[n]

def score_span_5g(chars, lm4, lm5):
    L = len(chars)
    if L >= 5:
        tot = 0.0
        c0, c1, c2, c3 = chars[0], chars[1], chars[2], chars[3]
        idx = ((c0 * 26 + c1) * 26 + c2) * 26 + c3
        for k in range(4, L):
            c4 = chars[k]
            tot += float(lm5[idx * 26 + c4])
            idx = ((idx % 17576) * 26) + c4
        return tot, L - 4
    elif L == 4:
        idx = ((chars[0] * 26 + chars[1]) * 26 + chars[2]) * 26 + chars[3]
        return float(lm4[idx]), 1
    return 0.0, 0

def kl_div(cc, tot_c, es_uni):
    if tot_c <= 0:
        return 5.0
    kl = 0.0
    inv_t = 1.0 / tot_c
    for i in range(26):
        c = cc[i]
        if c > 0:
            p = c * inv_t
            kl += p * math.log(p / es_uni[i])
    return kl

def run_chain(args):
    chain_id, seed, train_spans, active_codes, code_freqs, steps, lam_mono, lam_gap, lam_kl, max_nulls = args
    lm4, lm5, es_uni, wlogp = _LM4, _LM5, _ES_UNI, _WLOGP
    rng = random.Random(seed)
    M = len(active_codes)

    close_pairs = [[] for _ in range(M)]
    for i in range(M):
        for j in range(M):
            if i != j and abs(active_codes[i] - active_codes[j]) <= 6:
                close_pairs[i].append(j)

    code_spans = [[] for _ in range(M)]
    for si, sp in enumerate(train_spans):
        for cidx in set(sp):
            code_spans[cidx].append(si)

    # Strictly ZERO-SEED random initialization
    chosen = rng.sample(range(V_SIZE), M)
    chosen.sort(key=lambda v: (VOCAB_R1[v], VOCAB[v]))
    assign = chosen[:]
    used = [False] * V_SIZE
    for v in assign:
        used[v] = True
    n_nulls = 0

    def eval_span(si):
        parts = []
        chars = []
        for cidx in train_spans[si]:
            v = assign[cidx]
            if v >= 0:
                parts.append(VOCAB[v])
                chars.extend(VOCAB_CHARS[v])
        txt = "".join(parts)
        vsc = viterbi_span(txt, wlogp)
        c5, n5 = score_span_5g(chars, lm4, lm5)
        return vsc, len(txt), c5, n5

    n_sp = len(train_spans)
    sp_vsc = [0.0] * n_sp
    sp_len = [0] * n_sp
    sp_c5 = [0.0] * n_sp
    sp_n5 = [0] * n_sp
    tot_vsc = 0.0
    tot_len = 0
    tot_c5 = 0.0
    tot_n5 = 0
    for si in range(n_sp):
        vsc, ln, c5, n5 = eval_span(si)
        sp_vsc[si], sp_len[si], sp_c5[si], sp_n5[si] = vsc, ln, c5, n5
        tot_vsc += vsc; tot_len += ln; tot_c5 += c5; tot_n5 += n5

    cc = [0] * 26
    tot_c = 0
    for i in range(M):
        v = assign[i]
        if v >= 0:
            f = code_freqs[i]
            vcc = VOCAB_CC[v]
            for c in range(26):
                if vcc[c]:
                    cc[c] += vcc[c] * f
                    tot_c += vcc[c] * f

    inv_sum = 0.0
    for i in range(M):
        vi = assign[i]
        if vi < 0: continue
        row = INV_MAT[vi]
        for j in range(i + 1, M):
            vj = assign[j]
            if vj >= 0:
                inv_sum += row[vj]

    gap_pen = 0
    for i in range(M):
        vi = assign[i]
        if vi < 0: continue
        for j in close_pairs[i]:
            if j > i:
                vj = assign[j]
                if vj >= 0 and DIFF_R1[vi][vj]:
                    gap_pen += 1

    norm_pairs = M * (M - 1) / 2.0
    norm_close = max(1, sum(len(x) for x in close_pairs) // 2)

    def calc_obj(vsc, ln, c5, n5, inv, gp, nn, kl):
        avg_v = vsc / max(1, ln)
        avg_5 = c5 / max(1, n5)
        return 0.72 * avg_v + 0.28 * avg_5 - lam_mono * (inv / norm_pairs) - lam_gap * (gp / norm_close) - lam_kl * kl - 0.05 * (nn / M)

    cur_kl = kl_div(cc, tot_c, es_uni)
    cur_obj = calc_obj(tot_vsc, tot_len, tot_c5, tot_n5, inv_sum, gap_pen, n_nulls, cur_kl)
    best_obj = cur_obj
    best_assign = assign[:]

    T0 = 0.06
    T1 = 0.0003
    log_ratio = math.log(T1 / T0)

    def inv_contrib(idx, val):
        if val < 0: return 0.0
        s = 0.0
        for k in range(idx):
            vk = assign[k]
            if vk >= 0:
                s += INV_MAT[vk][val]
        row = INV_MAT[val]
        for k in range(idx + 1, M):
            vk = assign[k]
            if vk >= 0:
                s += row[vk]
        return s

    def gap_contrib(idx, val):
        if val < 0: return 0
        g = 0
        row = DIFF_R1[val]
        for nb in close_pairs[idx]:
            vnb = assign[nb]
            if vnb >= 0 and row[vnb]:
                g += 1
        return g

    def update_cc(v_old, v_new, freq, sign=1):
        nonlocal tot_c
        if v_old >= 0:
            vcc = VOCAB_CC[v_old]
            for c in range(26):
                if vcc[c]:
                    d = vcc[c] * freq * sign
                    cc[c] -= d
                    tot_c -= d
        if v_new >= 0:
            vcc = VOCAB_CC[v_new]
            for c in range(26):
                if vcc[c]:
                    d = vcc[c] * freq * sign
                    cc[c] += d
                    tot_c += d

    for step in range(steps):
        if (step & 511) == 0:
            T = T0 * math.exp(log_ratio * (step / steps))

        if rng.random() < 0.50:
            i = rng.randrange(M)
            if rng.random() < 0.70:
                d = rng.randint(1, min(8, M - 1))
                j = i + d if i + d < M else i - d
            else:
                j = rng.randrange(M)
            if i == j: continue
            if i > j: i, j = j, i
            vi, vj = assign[i], assign[j]
            if vi == vj: continue

            old_inv = inv_contrib(i, vi) + inv_contrib(j, vj)
            if vi >= 0 and vj >= 0: old_inv -= INV_MAT[vi][vj]
            old_gap = gap_contrib(i, vi) + gap_contrib(j, vj)
            is_close = (j in close_pairs[i])
            if is_close and vi >= 0 and vj >= 0 and DIFF_R1[vi][vj]:
                old_gap -= 1

            assign[i], assign[j] = vj, vi
            update_cc(vi, vj, code_freqs[i], 1)
            update_cc(vj, vi, code_freqs[j], 1)
            new_kl = kl_div(cc, tot_c, es_uni)

            new_inv = inv_contrib(i, vj) + inv_contrib(j, vi)
            if vi >= 0 and vj >= 0: new_inv -= INV_MAT[vj][vi]
            new_gap = gap_contrib(i, vj) + gap_contrib(j, vi)
            if is_close and vi >= 0 and vj >= 0 and DIFF_R1[vj][vi]:
                new_gap -= 1

            affected = set(code_spans[i]) | set(code_spans[j])
            dv = dc5 = 0.0
            dl = dn5 = 0
            new_vals = []
            for si in affected:
                vsc, ln, c5, n5 = eval_span(si)
                dv += vsc - sp_vsc[si]
                dl += ln - sp_len[si]
                dc5 += c5 - sp_c5[si]
                dn5 += n5 - sp_n5[si]
                new_vals.append((si, vsc, ln, c5, n5))

            nv = tot_vsc + dv; nl = tot_len + dl; nc5 = tot_c5 + dc5; nn5 = tot_n5 + dn5
            ninv = inv_sum + (new_inv - old_inv)
            ngp = gap_pen + (new_gap - old_gap)
            new_obj = calc_obj(nv, nl, nc5, nn5, ninv, ngp, n_nulls, new_kl)
            delta = new_obj - cur_obj
            if delta >= 0.0 or rng.random() < math.exp(delta / T):
                tot_vsc, tot_len, tot_c5, tot_n5, inv_sum, gap_pen, cur_kl, cur_obj = nv, nl, nc5, nn5, ninv, ngp, new_kl, new_obj
                for si, vsc, ln, c5, n5 in new_vals:
                    sp_vsc[si], sp_len[si], sp_c5[si], sp_n5[si] = vsc, ln, c5, n5
                if cur_obj > best_obj:
                    best_obj = cur_obj
                    best_assign = assign[:]
            else:
                assign[i], assign[j] = vi, vj
                update_cc(vi, vj, code_freqs[i], -1)
                update_cc(vj, vi, code_freqs[j], -1)
        else:
            i = rng.randrange(M)
            old_v = assign[i]
            if rng.random() < 0.025 and old_v >= 0 and n_nulls < max_nulls:
                new_v = -1
            else:
                for _ in range(12):
                    cand = rng.randrange(V_SIZE)
                    if not used[cand]:
                        new_v = cand
                        break
                else:
                    continue

            old_inv = inv_contrib(i, old_v)
            old_gap = gap_contrib(i, old_v)
            assign[i] = new_v
            update_cc(old_v, new_v, code_freqs[i], 1)
            new_kl = kl_div(cc, tot_c, es_uni)

            new_inv = inv_contrib(i, new_v)
            new_gap = gap_contrib(i, new_v)
            new_n_nulls = n_nulls + (1 if new_v < 0 else 0) - (1 if old_v < 0 else 0)

            affected = code_spans[i]
            dv = dc5 = 0.0
            dl = dn5 = 0
            new_vals = []
            for si in affected:
                vsc, ln, c5, n5 = eval_span(si)
                dv += vsc - sp_vsc[si]
                dl += ln - sp_len[si]
                dc5 += c5 - sp_c5[si]
                dn5 += n5 - sp_n5[si]
                new_vals.append((si, vsc, ln, c5, n5))

            nv = tot_vsc + dv; nl = tot_len + dl; nc5 = tot_c5 + dc5; nn5 = tot_n5 + dn5
            ninv = inv_sum + (new_inv - old_inv)
            ngp = gap_pen + (new_gap - old_gap)
            new_obj = calc_obj(nv, nl, nc5, nn5, ninv, ngp, new_n_nulls, new_kl)
            delta = new_obj - cur_obj
            if delta >= 0.0 or rng.random() < math.exp(delta / T):
                if old_v >= 0: used[old_v] = False
                if new_v >= 0: used[new_v] = True
                tot_vsc, tot_len, tot_c5, tot_n5, inv_sum, gap_pen, cur_kl, cur_obj, n_nulls = nv, nl, nc5, nn5, ninv, ngp, new_kl, new_obj, new_n_nulls
                for si, vsc, ln, c5, n5 in new_vals:
                    sp_vsc[si], sp_len[si], sp_c5[si], sp_n5[si] = vsc, ln, c5, n5
                if cur_obj > best_obj:
                    best_obj = cur_obj
                    best_assign = assign[:]
            else:
                assign[i] = old_v
                update_cc(old_v, new_v, code_freqs[i], -1)

    return best_obj, best_assign, chain_id

def eval_heldout(test_toks, kmap, lm4, lm5, wlogp):
    spans = []
    cur = []
    for t in test_toks:
        if t in kmap:
            cur.append(kmap[t])
        else:
            if cur:
                spans.append("".join(cur))
                cur = []
    if cur:
        spans.append("".join(cur))
    tot5 = 0.0; cnt5 = 0
    totv = 0.0; cntv = 0
    for sp in spans:
        if len(sp) >= 2:
            totv += viterbi_span(sp, wlogp)
            cntv += len(sp)
        chars = [ord(c) - 97 for c in sp if 'a' <= c <= 'z']
        c5, n5 = score_span_5g(chars, lm4, lm5)
        tot5 += c5; cnt5 += n5
    return (tot5 / cnt5 if cnt5 else -10.0), cnt5, (totv / cntv if cntv else -10.0), cntv

def run_fold(holdout_name, data, es_uni, wlogp, n_chains=12, steps=65000, lam_mono=4.0, lam_gap=1.0, lam_kl=1.2):
    t0 = time.time()
    pages = data["pages"]
    orig_key = {int(k): v for k, v in data["orig_key"].items()}

    train_pages = [p for p in ["P4", "f2r", "f2v"] if p != holdout_name]
    train_toks = [t for p in train_pages for t in pages[p]]
    test_toks = pages[holdout_name]

    cnt = Counter(train_toks)
    active_codes = sorted(c for c, n in cnt.items() if n >= 2)
    c2idx = {c: i for i, c in enumerate(active_codes)}
    code_freqs = [cnt[c] for c in active_codes]
    M = len(active_codes)

    train_spans = []
    for p in train_pages:
        cur = []
        for t in pages[p]:
            if t in c2idx:
                cur.append(c2idx[t])
            else:
                if len(cur) >= 2:
                    train_spans.append(cur)
                cur = []
        if len(cur) >= 2:
            train_spans.append(cur)

    print(f"\n=== FOLD holdout={holdout_name} (train={'+'.join(train_pages)}: {len(train_toks)} toks, M={M} active codes) ===", flush=True)
    jobs = [(cid, 12000 + cid * 149 + len(holdout_name) * 31, train_spans, active_codes, code_freqs, steps, lam_mono, lam_gap, lam_kl, 3) for cid in range(n_chains)]
    with ProcessPoolExecutor(max_workers=min(n_chains, os.cpu_count() or 4), initializer=_init_worker, initargs=(es_uni, wlogp)) as ex:
        results = list(ex.map(run_chain, jobs))

    results.sort(key=lambda x: x[0], reverse=True)
    best_obj, best_assign, best_cid = results[0]
    kmap = {active_codes[i]: (VOCAB[v] if v >= 0 else "") for i, v in enumerate(best_assign)}

    lm4 = np.load(os.path.join(SCRATCH, "es_lm4_interp.npy"), mmap_mode="r")
    lm5 = np.load(os.path.join(SCRATCH, "es_lm5_interp.npy"), mmap_mode="r")
    real_5, cnt5, real_v, cntv = eval_heldout(test_toks, kmap, lm4, lm5, wlogp)

    used_in_test = sorted(set(t for t in test_toks if t in kmap))
    vals_in_test = [kmap[c] for c in used_in_test]
    rng = random.Random(2026)
    null5, nullv = [], []
    beats5 = beatsv = 0
    for _ in range(5000):
        perm = vals_in_test[:]
        rng.shuffle(perm)
        pmap = dict(zip(used_in_test, perm))
        s5, _, sv, _ = eval_heldout(test_toks, pmap, lm4, lm5, wlogp)
        null5.append(s5); nullv.append(sv)
        if s5 >= real_5: beats5 += 1
        if sv >= real_v: beatsv += 1

    mu5, sd5 = float(np.mean(null5)), float(np.std(null5))
    z5 = (real_5 - mu5) / sd5 if sd5 > 0 else 0.0
    muv, sdv = float(np.mean(nullv)), float(np.std(nullv))
    zv = (real_v - muv) / sdv if sdv > 0 else 0.0

    exact = sum(1 for c, v in kmap.items() if c in orig_key and orig_key[c] == v)
    tok_exact = sum(1 for t in test_toks if t in kmap and t in orig_key and kmap[t] == orig_key[t])
    tok_cov = sum(1 for t in test_toks if t in kmap)

    print(f"Elapsed: {time.time()-t0:.1f}s | Best train obj: {best_obj:.4f} (top3: {[round(r[0],4) for r in results[:3]]})", flush=True)
    print(f"HELDOUT {holdout_name} (5-gram): real={real_5:.4f} (n5={cnt5}) vs null={mu5:.4f}+/-{sd5:.4f} -> z={z5:+.2f}, beats={beats5}/5000", flush=True)
    print(f"HELDOUT {holdout_name} (Viterbi): real={real_v:.4f} (ch={cntv}) vs null={muv:.4f}+/-{sdv:.4f} -> z={zv:+.2f}, beats={beatsv}/5000", flush=True)
    print(f"Post-hoc match vs orig_key: {exact}/{M} types exact, {tok_exact}/{tok_cov} held-out tokens exact ({tok_exact/max(1,tok_cov):.1%})", flush=True)
    dec = " ".join(kmap[t] if t in kmap else f"[{t}]" for t in test_toks[:60])
    print(f"Held-out preview: {dec}", flush=True)
    return {"holdout": holdout_name, "z5": z5, "beats5": beats5, "zv": zv, "beatsv": beatsv, "exact_types": exact, "M": M, "tok_exact": tok_exact, "tok_cov": tok_cov, "kmap": kmap}

if __name__ == "__main__":
    with open(os.path.join(SCRATCH, "data_bundle.json")) as f:
        data = json.load(f)
    es_uni, wlogp = build_quijote_models()
    out = []
    for h in ["f2v", "f2r", "P4"]:
        out.append(run_fold(h, data, es_uni, wlogp, n_chains=12, steps=65000, lam_mono=4.0, lam_gap=1.0, lam_kl=1.2))
    with open(os.path.join(SCRATCH, "zeroseed_v4_results.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
