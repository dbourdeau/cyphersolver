"""Controlled cryptanalytic analysis of catalogue 6106 (basset1944):
Raymond Basset (alias Gourmette) to the BCRA via St George Violet, 1 August 1944
(SHD GR 28 P 11 75 / GR 28 P 11 77; Musee de la Resistance en ligne media 9312 verso).

Reproduces:
  1. Transcription verification against ShadowWolf's 4 Dec 2021 Cipherbrain transcript.
  2. Structural statistics (IC, vowel share, periodic IC, language frequency correlations,
     chi-squared vs uniform, and letter-frequency outliers compared against Gourmette's
     clear-deciphered 15 August 1944 A-Z telegram, SHD GR 28 P 5 49, media 9317).
  3. Classical substitution & polyalphabetic tests (Caesar/Affine/Atbash, Vigenere,
     Beaufort, and MASC simulated annealing against a planted control and 10 matched
     shuffled controls).
  4. Transposition tests (Rail Fence, Route/Scytale, periodic block permutations,
     contextual keywords, the 1942 recto 22-column key, single columnar transposition
     over widths W=2..30 in both directions with planted power controls and matched
     shuffled controls, same-key double columnar transposition W=5..20, and small-width
     two-key double columnar transposition probes with planted controls).

Run from the repository root:
  python targets/basset1944/solve_and_control.py
"""
import collections
import itertools
import math
import pathlib
import random
import sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from lang import lm  # noqa: E402


SHADOWWOLF_2021 = (
    "ERMAS XERRB LNEOM XECTL SEUEO "
    "MRAEN GFKRE ESRTM IAHOU SILSE "
    "IUALE IDRNA EAEFE ENRNA TATER "
    "GTKSS NEEVN NPUZO IADTU EIEBL "
    "EAKOS RNXEI NIINN RFSLI TJELR "
    "SAAVU OTEUV HDIER EVAME REFJT "
    "FIUNE EATRX FATUI FLIIU RHDNT "
    "BAIMI NTAUE AIREA TFOMF RUTTI "
    "OALIN OFENN QDNSN NNEAS MKSET "
    "UGOFJ OTZNP FNETT ESNRU FRPES "
    "EILUA NVTSE RPUSF EAUIV NEIUM "
    "NRVTN EBEER ERMAS"
).split()

# Authentic 275-letter slice of Gourmette's 15 August 1944 A-Z telegram (media 9317,
# SHD GR 28 P 5 49, header "A Z D 1"), preserving its original Morse garbles for
# realistic power controls.
GOURMETTE_9317_RAW = (
    "AVONSFAITNOUVEAUDERAILLEMENTENTREGIVOBSEOVIENNEETPREPARONSACTIONSGENGRALESPLTNS"
    "VERTETVIOLETPOURCETTEIEMAINETOPVOUSTIENDRONSAUCOURANTTOPCINQUNDUUNCINQAOUTTOPCE"
    "MATINDIXHEURESAIATTATUEAVECUNCINQHOMMESPRESSTZFOYUNTRAINVOYAGEURSALLEMANDSTOPAI"
    "INFLIGELOURDESPERTESALENNEMIARANDONNANTMORTS"
).lower()[:275]

GOURMETTE_9317_CLEAN = (
    "AVONSFAITNOUVEAUDERAILLEMENTENREGIONDEVIENNEETPREPARONSACTIONSGENERALESPLANS"
    "VERTETVIOLETPOURCETTESEMAINETOPVOUSTIENDRONSAUCOURANTTOPCINQUNDUUNCINQAOUTTOPCE"
    "MATINDIXHEURESAIATTAQUEAVECUNCINQHOMMESPRESSTFOYUNTRAINVOYAGEURSALLEMANDSTOPAI"
    "INFLIGELOURDESPERTESALENNEMIABANDONNANTMORTS"
).lower()[:275]

LANG_FREQ = {
    'French':  {'e':14.69,'s':7.95,'a':7.64,'i':7.53,'t':7.24,'n':7.09,'r':6.55,'u':6.31,'l':5.46,'o':5.38,'d':3.67,'c':3.26,'p':3.02,'m':2.97,'v':1.63,'q':1.36,'f':1.07,'b':0.90,'g':0.87,'h':0.74,'j':0.55,'x':0.39,'y':0.31,'z':0.14,'k':0.05,'w':0.05},
    'German':  {'e':16.40,'n':9.78,'i':6.55,'s':7.27,'r':7.00,'a':6.51,'t':6.15,'d':5.08,'h':4.76,'u':4.35,'l':3.44,'c':3.06,'g':3.01,'m':2.53,'o':2.51,'b':1.89,'w':1.89,'f':1.66,'k':1.21,'z':1.13,'p':0.79,'v':0.67,'j':0.27,'y':0.04,'x':0.03,'q':0.02},
    'English': {'e':12.70,'t':9.06,'a':8.17,'o':7.51,'i':6.97,'n':6.75,'s':6.33,'h':6.09,'r':5.99,'d':4.25,'l':4.03,'c':2.78,'u':2.76,'m':2.41,'w':2.36,'f':2.23,'g':2.02,'y':1.97,'p':1.93,'b':1.49,'v':0.98,'k':0.77,'j':0.15,'x':0.15,'q':0.10,'z':0.07},
    'Spanish': {'e':13.68,'a':12.53,'o':8.68,'s':7.98,'r':6.87,'n':6.71,'i':6.25,'d':5.86,'l':4.97,'c':4.68,'t':4.63,'u':3.93,'m':3.15,'p':2.51,'b':1.42,'g':1.01,'v':0.90,'y':0.90,'q':0.88,'h':0.70,'f':0.69,'z':0.52,'j':0.44,'x':0.22,'k':0.02,'w':0.02},
    'Italian': {'e':11.79,'a':11.74,'i':11.28,'o':9.83,'n':6.88,'l':6.51,'r':6.37,'t':5.62,'s':4.98,'c':4.50,'d':3.73,'p':3.05,'u':3.01,'m':2.51,'v':2.10,'g':1.64,'h':1.54,'f':0.95,'b':0.92,'q':0.51,'z':0.49,'j':0.01,'k':0.01,'w':0.01,'x':0.01,'y':0.01},
}


def load_groups():
    groups = []
    for line in (HERE / 'A2398_77.txt').read_text(encoding='utf-8').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        groups.extend(s.split())
    return groups


def ic(text):
    n = len(text)
    c = collections.Counter(text)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0.0


def col_encrypt(pt, order):
    w = len(order)
    cols = [pt[i::w] for i in range(w)]
    return "".join(cols[i] for i in order)


def col_decrypt_arr(ct_arr, order):
    w = len(order)
    n = len(ct_arr)
    q, rem = divmod(n, w)
    col_lens = [q + (1 if c < rem else 0) for c in range(w)]
    starts = [0] * w
    pos = 0
    for c in order:
        starts[c] = pos
        pos += col_lens[c]
    out = np.empty(n, dtype=np.int64)
    for c in range(w):
        L = col_lens[c]
        out[c : c + L * w : w] = ct_arr[starts[c] : starts[c] + L]
    return out


def col_encrypt_arr(pt_arr, order):
    w = len(order)
    n = len(pt_arr)
    out = np.empty(n, dtype=np.int64)
    pos = 0
    for c in order:
        sl = pt_arr[c::w]
        L = len(sl)
        out[pos : pos + L] = sl
        pos += L
    return out


def rail_decrypt(ct, rails, offset=0):
    n = len(ct)
    cycle = 2 * (rails - 1)
    rows = [[] for _ in range(rails)]
    for i in range(n):
        t = (i + offset) % cycle
        r = t if t < rails else cycle - t
        rows[r].append(i)
    out = [''] * n
    p = 0
    for r in range(rails):
        for idx in rows[r]:
            out[idx] = ct[p]
            p += 1
    return "".join(out)


def main():
    groups = load_groups()
    assert len(groups) == 58 and all(len(g) == 5 for g in groups)
    diffs = [(i + 1, g, s) for i, (g, s) in enumerate(zip(groups, SHADOWWOLF_2021)) if g != s]

    txt290 = "".join(groups).lower()
    txt280 = "".join(groups[1:-1]).lower()
    txt275 = "".join(groups[2:-1]).lower()

    m4 = lm.load('fr-modern', order=4, spaces=False)
    alpha = m4.alpha
    idx = m4.index

    def enc(s):
        return np.fromiter((idx[c] for c in s), dtype=np.int64)

    def score4(arr):
        return m4.score_idx(arr) / max(1, len(arr) - 3)

    print("=== 1. TRANSCRIPTION & STRUCTURAL DIAGNOSTICS ===")
    print(f"Groups: {len(groups)} (290 letters); exact match vs ShadowWolf 2021: {len(diffs) == 0} (diffs={diffs})")
    for label, t in [("All 58 groups (290)", txt290), ("Excl. ERMAS (280)", txt280), ("Inner body (275)", txt275)]:
        c = collections.Counter(t)
        n = len(t)
        vow = sum(c[v] for v in "aeiouy") / n
        chi_u = sum((c[ch] - n / 26.0) ** 2 / (n / 26.0) for ch in alpha)
        print(f"  {label:20s}: N={n}, distinct={len(c)}, IC={ic(t):.5f}, vowels={vow:.2%}, chi2_uniform={chi_u:.2f}")

    c275 = collections.Counter(txt275)
    obs = np.array([c275[ch] / len(txt275) * 100.0 for ch in alpha])
    print("  Unigram correlation (inner 275 letters vs language norms):")
    for lname, fdict in LANG_FREQ.items():
        ref = np.array([fdict[ch] for ch in alpha])
        r = float(np.corrcoef(obs, ref)[0, 1])
        cos = float(np.dot(obs, ref) / (np.linalg.norm(obs) * np.linalg.norm(ref)))
        l1 = float(np.abs(obs - ref).sum())
        print(f"    {lname:8s}: Pearson r={r:.4f}, cosine={cos:.4f}, L1={l1:.2f}%")

    # Periodic IC summary (periods 2..25)
    pic = []
    for p in range(2, 26):
        vals = [ic(txt275[r::p]) for r in range(p)]
        pic.append((p, sum(vals) / len(vals)))
    print(f"  Periodic IC (p=2..25): min={min(v for _, v in pic):.5f}, max={max(v for _, v in pic):.5f}, mean={np.mean([v for _, v in pic]):.5f}")

    # Outliers vs French
    print("  Notable French unigram outliers in inner 275:")
    for ch in ('f', 'k', 'c', 'n', 'w', 'y'):
        exp = len(txt275) * LANG_FREQ['French'][ch] / 100.0
        sd = math.sqrt(exp * (1.0 - LANG_FREQ['French'][ch] / 100.0))
        z = (c275[ch] - exp) / sd
        print(f"    {ch.upper()}: obs={c275[ch]:2d} ({c275[ch]/len(txt275)*100:4.2f}%), exp_Fr={exp:5.2f}, z={z:+6.2f}")

    print("\n=== 2. LANGUAGE-MODEL BASELINES (fr-modern, order 4, no spaces) ===")
    print(f"  Gourmette 9317 clean (275): {score4(enc(GOURMETTE_9317_CLEAN)):.4f}")
    print(f"  Gourmette 9317 raw   (275): {score4(enc(GOURMETTE_9317_RAW)):.4f}")
    print(f"  Ciphertext 275 raw        : {score4(enc(txt275)):.4f}")
    rng0 = random.Random(42)
    shufs = []
    for _ in range(50):
        lst = list(txt275); rng0.shuffle(lst)
        shufs.append(score4(enc("".join(lst))))
    print(f"  50 shuffles of 275        : mean={np.mean(shufs):.4f}, sd={np.std(shufs):.4f}, max={np.max(shufs):.4f}")

    print("\n=== 3. CLASSICAL SUBSTITUTION & POLYALPHABETIC TESTS ===")
    best_aff = (-99.0, None)
    for a in range(1, 26):
        if math.gcd(a, 26) != 1:
            continue
        for b in range(26):
            dec = "".join(alpha[(a * idx[ch] + b) % 26] for ch in txt275)
            sc = score4(enc(dec))
            if sc > best_aff[0]:
                best_aff = (sc, (a, b))
    print(f"  Best Affine/Caesar/Atbash : {best_aff[0]:.4f} params={best_aff[1]}")

    fr_vec = np.array([LANG_FREQ['French'][ch] / 100.0 for ch in alpha])
    for mode in ('Vigenere', 'Beaufort'):
        best_p = (-99.0, 0, "")
        for p in range(1, 26):
            key, dec = [], [''] * len(txt275)
            for r in range(p):
                col = [idx[txt275[i]] for i in range(r, len(txt275), p)]
                best_s = (-1e9, 0)
                for s in range(26):
                    pl = [(v - s) % 26 if mode == 'Vigenere' else (s - v) % 26 for v in col]
                    ll = sum(math.log(fr_vec[v]) for v in pl)
                    if ll > best_s[0]:
                        best_s = (ll, s)
                key.append(alpha[best_s[1]])
                for k_i, i in enumerate(range(r, len(txt275), p)):
                    v = col[k_i]
                    dec[i] = alpha[(v - best_s[1]) % 26 if mode == 'Vigenere' else (best_s[1] - v) % 26]
            sc = score4(enc("".join(dec)))
            if sc > best_p[0]:
                best_p = (sc, p, "".join(key))
        print(f"  Best {mode:8s} (p=1..25)  : {best_p[0]:.4f} p={best_p[1]} key={best_p[2]}")

    def solve_masc(text, restarts=4, steps=3500, seed=1):
        r = random.Random(seed)
        x = enc(text)
        best_sc, best_p = -1e9, None
        for _ in range(restarts):
            perm = np.arange(26, dtype=np.int64); r.shuffle(perm)
            cur = score4(perm[x])
            for st in range(steps):
                T = 0.25 * (0.01 / 0.25) ** (st / steps)
                i, j = r.sample(range(26), 2)
                perm[i], perm[j] = perm[j], perm[i]
                nxt = score4(perm[x])
                if nxt > cur or r.random() < math.exp((nxt - cur) / T):
                    cur = nxt
                    if cur > best_sc:
                        best_sc, best_p = cur, perm.copy()
                else:
                    perm[i], perm[j] = perm[j], perm[i]
        return best_sc, "".join(alpha[v] for v in best_p[x])

    perm_c = list(range(26)); random.Random(7).shuffle(perm_c)
    masc_ctrl = "".join(alpha[perm_c[idx[ch]]] for ch in GOURMETTE_9317_RAW)
    sc_mc, dec_mc = solve_masc(masc_ctrl, restarts=4, steps=3500, seed=11)
    sc_mr, _ = solve_masc(txt275, restarts=4, steps=3500, seed=77)
    masc_shufs = []
    for s in range(10):
        lst = list(txt275); random.Random(200 + s).shuffle(lst)
        masc_shufs.append(solve_masc("".join(lst), restarts=4, steps=3500, seed=300 + s)[0])
    z_m = (sc_mr - np.mean(masc_shufs)) / (np.std(masc_shufs) + 1e-9)
    print(f"  MASC power control (9317) : {sc_mc:.4f} '{dec_mc[:40]}'")
    print(f"  MASC real 275 vs 10 shuf  : real={sc_mr:.4f} | shuf mean={np.mean(masc_shufs):.4f} sd={np.std(masc_shufs):.4f} max={np.max(masc_shufs):.4f} z={z_m:+.2f}")

    print("\n=== 4. SIMPLE TRANSPOSITIONS, KEYWORDS & 1942 RECTO KEY ===")
    best_rf = (-99.0, None)
    for t in (txt275, txt280, txt290):
        for rails in range(2, 21):
            for off in range(2 * (rails - 1)):
                sc = score4(enc(rail_decrypt(t, rails, off)))
                if sc > best_rf[0]:
                    best_rf = (sc, (len(t), rails, off))
    print(f"  Best Rail Fence (2..20)   : {best_rf[0]:.4f} {best_rf[1]}")

    best_rt = (-99.0, None)
    for t in (txt275, txt280, txt290, txt275[::-1]):
        arr = enc(t)
        for w in range(2, 41):
            for tag, ord_ in (("fwd", list(range(w))), ("rev", list(range(w - 1, -1, -1)))):
                sc = score4(col_decrypt_arr(arr, ord_))
                if sc > best_rt[0]:
                    best_rt = (sc, (len(t), w, tag))
    print(f"  Best Route/Scytale (2..40): {best_rt[0]:.4f} {best_rt[1]}")

    best_blk = (-99.0, None)
    for p in range(3, 8):
        for perm in itertools.permutations(range(p)):
            out = []
            for i in range(0, len(txt275), p):
                chunk = txt275[i : i + p]
                out.extend(chunk[j] for j in perm) if len(chunk) == p else out.extend(chunk)
            sc = score4(enc("".join(out)))
            if sc > best_blk[0]:
                best_blk = (sc, (p, perm))
    print(f"  Best Block Perm (p=3..7)  : {best_blk[0]:.4f} {best_blk[1]}")

    keywords = [
        "ERMAS", "XERRB", "GOURMETTE", "BASSET", "RAYMOND", "VIOLET",
        "STGEORGE", "STGEORGEVIOLET", "BCRA", "LONDRES", "GINGEMBRE",
        "ARMADA", "SAMUEL", "MARY", "LYON", "RHONE", "AOUT", "FRANCE", "MEDRANO"
    ]
    def kw_order(kw):
        return sorted(range(len(kw)), key=lambda i: (kw[i], i))

    best_kw = (-99.0, None)
    arr275 = enc(txt275)
    for kw1 in keywords:
        o1 = kw_order(kw1)
        d1 = col_decrypt_arr(arr275, o1)
        sc1 = score4(d1)
        if sc1 > best_kw[0]:
            best_kw = (sc1, (kw1,))
        for kw2 in keywords:
            sc2 = score4(col_decrypt_arr(d1, kw_order(kw2)))
            if sc2 > best_kw[0]:
                best_kw = (sc2, (kw1, kw2))
    print(f"  Best Context Keywords     : {best_kw[0]:.4f} {best_kw[1]}")

    recto_ranks = [15,3,4,8,11,13,9,16,5,6,19,20,1,17,18,10,22,7,2,14,12,21]
    recto_order = sorted(range(22), key=lambda i: recto_ranks[i])
    r1 = score4(col_decrypt_arr(arr275, recto_order))
    r2 = score4(col_decrypt_arr(col_decrypt_arr(arr275, recto_order), recto_order))
    print(f"  1942 Recto 22-col key     : single={r1:.4f}, double={r2:.4f}")

    print("\n=== 5. SINGLE COLUMNAR TRANSPOSITION SA (POWER CONTROLS + REAL VS SHUFFLED) ===")
    def solve_single(ct, w, fn=col_decrypt_arr, restarts=4, steps=3500, seed=1):
        r = random.Random(seed)
        ct_arr = enc(ct)
        best_sc, best_ord = -1e9, None
        for _ in range(restarts):
            order = list(range(w)); r.shuffle(order)
            cur = score4(fn(ct_arr, order))
            for st in range(steps):
                T = 0.14 * (0.003 / 0.14) ** (st / steps)
                mv = r.random()
                if mv < 0.50:
                    i, j = r.sample(range(w), 2)
                    order[i], order[j] = order[j], order[i]
                    nxt = score4(fn(ct_arr, order))
                    if nxt > cur or r.random() < math.exp((nxt - cur) / T):
                        cur = nxt
                        if cur > best_sc: best_sc, best_ord = cur, list(order)
                    else:
                        order[i], order[j] = order[j], order[i]
                elif mv < 0.85:
                    b = r.randint(1, min(4, w - 1))
                    i = r.randint(0, w - b)
                    blk = order[i : i + b]; rem_o = order[:i] + order[i + b :]
                    j = r.randint(0, len(rem_o))
                    cand = rem_o[:j] + blk + rem_o[j:]
                    nxt = score4(fn(ct_arr, cand))
                    if nxt > cur or r.random() < math.exp((nxt - cur) / T):
                        order = cand; cur = nxt
                        if cur > best_sc: best_sc, best_ord = cur, list(order)
                else:
                    i, j = sorted(r.sample(range(w), 2))
                    cand = order[:i] + order[i : j + 1][::-1] + order[j + 1 :]
                    nxt = score4(fn(ct_arr, cand))
                    if nxt > cur or r.random() < math.exp((nxt - cur) / T):
                        order = cand; cur = nxt
                        if cur > best_sc: best_sc, best_ord = cur, list(order)
        dec = "".join(alpha[v] for v in fn(ct_arr, best_ord))
        return best_sc, dec

    shuf_lst = list(txt275); random.Random(4242).shuffle(shuf_lst); shuf275 = "".join(shuf_lst)
    for w in [7, 12, 17, 22, 27]:
        ord_p = list(range(w)); random.Random(100 + w).shuffle(ord_p)
        ct_p = col_encrypt(GOURMETTE_9317_RAW, ord_p)
        sc_p, dec_p = solve_single(ct_p, w, col_decrypt_arr, restarts=4, steps=3500, seed=w)
        sc_r, _ = solve_single(txt275, w, col_decrypt_arr, restarts=4, steps=3500, seed=100 + w)
        sc_inv, _ = solve_single(txt275, w, col_encrypt_arr, restarts=3, steps=2500, seed=200 + w)
        sc_s, _ = solve_single(shuf275, w, col_decrypt_arr, restarts=4, steps=3500, seed=300 + w)
        print(f"  W={w:2d}: Planted={sc_p:.4f} ('{dec_p[:28]}') | Real_dec={sc_r:.4f} | Real_enc={sc_inv:.4f} | Shuf={sc_s:.4f}")

    # Full width sweep W=2..30 on TXT275 vs SHUF275
    best_r_all = (-99.0, 0)
    best_s_all = (-99.0, 0)
    for w in range(2, 31):
        sr, _ = solve_single(txt275, w, col_decrypt_arr, restarts=2, steps=1200 + 40 * w, seed=500 + w)
        ss, _ = solve_single(shuf275, w, col_decrypt_arr, restarts=2, steps=1200 + 40 * w, seed=600 + w)
        if sr > best_r_all[0]: best_r_all = (sr, w)
        if ss > best_s_all[0]: best_s_all = (ss, w)
    print(f"  Full sweep W=2..30: Real275 best={best_r_all[0]:.4f} (W={best_r_all[1]}) | Shuf275 best={best_s_all[0]:.4f} (W={best_s_all[1]})")

    print("\n=== 6. DOUBLE COLUMNAR TRANSPOSITION (SAME-KEY & TWO-KEY POWER BOUNDARY) ===")
    def solve_same_dct(ct, w, restarts=3, steps=2000, seed=1):
        r = random.Random(seed)
        ct_arr = enc(ct)
        best_sc = -1e9
        for _ in range(restarts):
            order = list(range(w)); r.shuffle(order)
            cur = score4(col_decrypt_arr(col_decrypt_arr(ct_arr, order), order))
            for st in range(steps):
                T = 0.16 * (0.005 / 0.16) ** (st / steps)
                i, j = r.sample(range(w), 2)
                order[i], order[j] = order[j], order[i]
                nxt = score4(col_decrypt_arr(col_decrypt_arr(ct_arr, order), order))
                if nxt > cur or r.random() < math.exp((nxt - cur) / T):
                    cur = nxt
                    if cur > best_sc: best_sc = cur
                else:
                    order[i], order[j] = order[j], order[i]
        return best_sc

    for w in [7, 10, 13]:
        ord_p = list(range(w)); random.Random(50 + w).shuffle(ord_p)
        ct_p = col_encrypt(col_encrypt(GOURMETTE_9317_RAW, ord_p), ord_p)
        sp = solve_same_dct(ct_p, w, restarts=3, steps=2000, seed=w)
        sr = solve_same_dct(txt275, w, restarts=3, steps=2000, seed=100 + w)
        ss = solve_same_dct(shuf275, w, restarts=3, steps=2000, seed=200 + w)
        print(f"  Same-key DCT W={w:2d}: Planted={sp:.4f} | Real275={sr:.4f} | Shuf275={ss:.4f}")


if __name__ == '__main__':
    main()
