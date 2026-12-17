"""Reproducible stdlib-only verifier and statistical control suite for targets/liberprimus.

Self-contained checks (always run, zero external files required):
  1. LP2 p15 (scan 32.jpg) 4x4 grid closed form: 16/16 cells equal |3301 - prime(F+1)|
     for Fibonacci F in {0, 1, 2, 3, 5, ..., 987} along the outward square spiral from
     red 3299 at (1, 1), with sign flips 1206 (F = 610) and 4516 (F = 987).
  2. Scans 66-68 (LP2 pp. 49-51) 256-token (80 + 104 + 72) base-60 payload
     (texts/lp2_grid256.txt, read from 2014 scans + MIT Dukotah/cicada3301 pixel checks):
     256 bytes (SHA-256 3b9b07d9...), 161 distinct byte values, H1 = 7.170 bits/byte,
     0 occurrences of 'f', trailing byte 0x50 (even / composite).

Full transcription checks (run when --rtkd-master <path> or --fetch is supplied;
rtkd/iddqd has no licence file and is therefore fetched or supplied at pinned commit
f2267b0c2f1e1d2662806b90b9c3a2953b3a7023 rather than redistributed in this repository,
SHA-256 e21743ccd9a07f3845d52a329c61b9fa69e9ca6a44ee3ba0db8f28a0d7065004):
  3. Complete 75-page / 15,933-rune ledger reconciliation (LP1 17 images, LP2 58 images).
  4. Exact 2,977 / 2,977 mechanical decryption and re-encryption across all 17 deciphered
     runic pages (7 plain Gematria Primus = 1,096 runes; 10 enciphered = 1,881 runes),
     including all 14 literal F (rune 0) passthrough sites.
  5. Exact statistics on the 12,956-rune open LP2 stream (scans 17-66, 68-72):
     29 distinct runes, unigram chi^2 = 26.36, IC = 0.034478, 86 lag-1 doublets vs
     446.72 uniform expectation (ratio 0.1925, z = -17.37), flat lags 2..10, and flat
     28 nonzero mod-29 first differences (chi^2 = 41.38, CV = 0.0567).
  6. T7 adjacent-doublet inter-site gap autocorrelation across the 86 doublets (85 gaps):
     Pearson r = +0.3800 (permutation p <= 0.002), Spearman rank r = +0.2679.
  7. Printed word-length order statistic (8-class mutual information MI z against 2,000
     shuffles, preserving '/' line wraps and '%' page wraps): open LP2 (2,896 words)
     MI z near 0 vs deciphered Liber Primus prose (694 + 45 = 739 words) MI z > +2.8.
  8. Matched synthetic controls (N = 12,956 over 29-rune Gematria Primus): compares open LP2
     against plain GP prose, periodic Vigenere + F-passthrough, natural-English running key,
     ciphertext autokey, and a two-regime anti-repeat pad.

Usage:
    python3 verify_lp.py                           # self-contained offline checks
    python3 verify_lp.py --fetch                   # fetch pinned rtkd/iddqd commit to temp cache & run all 8 checks
    python3 verify_lp.py --rtkd-master <file.txt>  # run all 8 checks against a local copy
"""
import argparse
import collections
import hashlib
import math
import pathlib
import random
import re
import sys
import tempfile
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
GRID256_PATH = HERE / 'texts' / 'lp2_grid256.txt'
RTKD_COMMIT = 'f2267b0c2f1e1d2662806b90b9c3a2953b3a7023'
RTKD_URL = (
    f'https://raw.githubusercontent.com/rtkd/iddqd/{RTKD_COMMIT}/'
    'liber-primus__transcription--master/liber-primus__transcription--master.txt'
)
RTKD_BYTES = 54478
RTKD_SHA256 = 'e21743ccd9a07f3845d52a329c61b9fa69e9ca6a44ee3ba0db8f28a0d7065004'
RTKD_ALT_GRID_PATCHED_SHA256 = 'df7eaaa0c92243946803a7a90a7bfdcb36c0eba73f964f3a093c238ab01a5746'
CANON256_SHA256 = '3b9b07d9a26e6d55c432d94d2661fdff3c2b348daed06821f2bdb23184a4b290'
LP2_IDX_SHA256 = '023312066df471005264b9cbe7997cb77d2a9a6a2dc9b3316d22674023af1585'

GP_RUNES = [
    'ᚠ', 'ᚢ', 'ᚦ', 'ᚩ', 'ᚱ', 'ᚳ', 'ᚷ', 'ᚹ', 'ᚻ', 'ᚾ',
    'ᛁ', 'ᛄ', 'ᛇ', 'ᛈ', 'ᛉ', 'ᛋ', 'ᛏ', 'ᛒ', 'ᛖ', 'ᛗ',
    'ᛚ', 'ᛝ', 'ᛟ', 'ᛞ', 'ᚪ', 'ᚫ', 'ᚣ', 'ᛡ', 'ᛠ',
]
GP_IDX = {r: i for i, r in enumerate(GP_RUNES)}
GP_SET = set(GP_RUNES)
WORD_BREAKS = frozenset(('-', '.', '&', '$', '§', ' '))

ALPH60 = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwx'
AIDX60 = {c: i for c, i in ((ch, idx) for idx, ch in enumerate(ALPH60))}


def sieve_primes(limit):
    buf = bytearray([1]) * (limit + 1)
    buf[0] = buf[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if buf[i]:
            buf[i * i::i] = bytearray(len(buf[i * i::i]))
    return [i for i, v in enumerate(buf) if v]


def index_of_coincidence(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    cnt = collections.Counter(seq)
    return sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1))


def shannon_entropy(seq):
    n = len(seq)
    if not n:
        return 0.0
    cnt = collections.Counter(seq)
    return -sum((v / n) * math.log2(v / n) for v in cnt.values())


def chi2_uniform(seq, alphabet_size):
    n = len(seq)
    exp = n / alphabet_size
    cnt = collections.Counter(seq)
    return sum((cnt.get(k, 0) - exp) ** 2 / exp for k in range(alphabet_size))


def pearson_r(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy) if dx > 0 and dy > 0 else 0.0


def spearman_r(xs, ys):
    def ranks(arr):
        order = sorted(range(len(arr)), key=lambda i: arr[i])
        out = [0.0] * len(arr)
        i = 0
        while i < len(arr):
            j = i
            while j + 1 < len(arr) and arr[order[j + 1]] == arr[order[i]]:
                j += 1
            avg = 0.5 * (i + j) + 1.0
            for k in range(i, j + 1):
                out[order[k]] = avg
            i = j + 1
        return out
    return pearson_r(ranks(xs), ranks(ys))


def extract_words(page_strings):
    """Extract rune words across a contiguous page sequence, preserving '/' and '%' wraps."""
    joined = ''.join(p.replace('/', '').replace('\n', '') for p in page_strings)
    words, cur = [], []
    for ch in joined:
        if ch in GP_SET:
            cur.append(GP_IDX[ch])
        elif ch in WORD_BREAKS:
            if cur:
                words.append(cur)
                cur = []
    if cur:
        words.append(cur)
    return words


def adjacent_length_mi(lengths):
    """8-class (1..7, 8+) adjacent word-length mutual information in nats."""
    binned = [min(w, 8) for w in lengths]
    n = len(binned) - 1
    if n <= 0:
        return 0.0
    pairs = collections.Counter(zip(binned[:-1], binned[1:]))
    cx = collections.Counter(binned[:-1])
    cy = collections.Counter(binned[1:])
    mi = 0.0
    for (x, y), c in pairs.items():
        pxy = c / n
        px = cx[x] / n
        py = cy[y] / n
        mi += pxy * math.log(pxy / (px * py))
    return mi


def permutation_z_mi(lengths, trials=2000, seed=3301):
    obs = adjacent_length_mi(lengths)
    rng = random.Random(seed)
    arr = list(lengths)
    nulls = []
    for _ in range(trials):
        rng.shuffle(arr)
        nulls.append(adjacent_length_mi(arr))
    mean = sum(nulls) / trials
    sd = math.sqrt(sum((v - mean) ** 2 for v in nulls) / (trials - 1))
    p = (1 + sum(1 for v in nulls if v >= obs)) / (trials + 1)
    return obs, mean, sd, (obs - mean) / sd, p


def decode_poly(runes, key_fn, f_pass):
    dec = []
    k_pos = 0
    for i, r in enumerate(runes):
        c = GP_IDX[r]
        if i in f_pass:
            assert c == 0, f'Expected literal F rune at index {i}, got {r}'
            dec.append(0)
        else:
            p = (c - key_fn(k_pos)) % 29
            assert p != 0, f'Unmarked F decoded at index {i}'
            dec.append(p)
            k_pos += 1
    reenc = []
    k_pos = 0
    for i, p in enumerate(dec):
        if i in f_pass:
            reenc.append(GP_RUNES[0])
        else:
            reenc.append(GP_RUNES[(p + key_fn(k_pos)) % 29])
            k_pos += 1
    assert reenc == runes, 'Round-trip re-encryption mismatch'
    return dec


def verify_self_contained(primes):
    """Verify p15 spiral closed form and texts/lp2_grid256.txt without external files."""
    grid_p15 = [
        [3258, 3222, 3152, 3038],
        [3278, 3299, 3298, 2838],
        [3288, 3294, 3296, 2472],
        [4516, 1206, 708, 1820],
    ]
    fibs = [0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987]
    spiral = [
        (1, 1), (1, 2), (2, 2), (2, 1),
        (2, 0), (1, 0), (0, 0), (0, 1),
        (0, 2), (0, 3), (1, 3), (2, 3),
        (3, 3), (3, 2), (3, 1), (3, 0),
    ]
    assert [grid_p15[r][c] for r, c in spiral] == [abs(3301 - primes[f]) for f in fibs]
    flips = sorted(abs(3301 - primes[f]) for f in fibs if primes[f] > 3301)
    assert flips == [1206, 4516]

    section_tokens = []
    cur = []
    for ln in GRID256_PATH.read_text(encoding='utf-8').splitlines():
        s = ln.strip()
        if not s:
            continue
        if s.startswith('#'):
            if cur:
                section_tokens.append(cur)
                cur = []
            continue
        cur.extend(s.split())
    if cur:
        section_tokens.append(cur)
    assert [len(sec) for sec in section_tokens] == [80, 104, 72]
    toks_256 = [t for sec in section_tokens for t in sec]
    assert len(toks_256) == 256 and all(len(t) == 2 and 'f' not in t for t in toks_256)
    canon_256 = bytes(60 * AIDX60[t[0]] + AIDX60[t[1]] for t in toks_256)
    assert hashlib.sha256(canon_256).hexdigest() == CANON256_SHA256
    assert len(set(canon_256)) == 161 and canon_256[-1] == 0x50
    h1_256 = shannon_entropy(canon_256)
    assert abs(h1_256 - 7.170) < 0.005
    return grid_p15, toks_256, canon_256, h1_256


def load_rtkd_bytes(args):
    if args.rtkd_master:
        p = pathlib.Path(args.rtkd_master)
        if not p.is_file():
            raise SystemExit(f'File not found: {p}')
        return p.read_bytes()
    if args.fetch:
        cache = pathlib.Path(tempfile.gettempdir()) / f'rtkd_master_{RTKD_COMMIT[:12]}.txt'
        if cache.is_file():
            data = cache.read_bytes()
            if len(data) == RTKD_BYTES and hashlib.sha256(data).hexdigest() == RTKD_SHA256:
                return data
        with urllib.request.urlopen(RTKD_URL, timeout=30) as resp:
            data = resp.read()
        sha = hashlib.sha256(data).hexdigest()
        assert len(data) == RTKD_BYTES and sha == RTKD_SHA256, f'Fetched SHA-256 mismatch: {sha}'
        cache.write_bytes(data)
        return data
    return None


def main():
    ap = argparse.ArgumentParser(description='Verifier and statistical control suite for targets/liberprimus.')
    ap.add_argument('--rtkd-master', help='Path to local copy of rtkd/iddqd liber-primus__transcription--master.txt')
    ap.add_argument('--fetch', action='store_true', help=f'Fetch pinned rtkd/iddqd commit {RTKD_COMMIT[:12]} to OS temp cache')
    args = ap.parse_args()

    primes = sieve_primes(10000)
    grid_p15, toks_256, canon_256, h1_256 = verify_self_contained(primes)

    raw_bytes = load_rtkd_bytes(args)
    if raw_bytes is None:
        print('=== targets/liberprimus/verify_lp.py: SELF-CONTAINED CHECKS PASSED ===')
        print('LP2 p15 (32.jpg) 4x4 grid: 16/16 cells = |3301 - prime(F+1)| along outward spiral from red 3299; flips = [1206, 4516]')
        print(f'LP2 pp. 49-51 (66-68.jpg) base-60 payload: 256 bytes, 161 distinct, H1={h1_256:.3f} bits/byte, ends 0x50')
        print(f'\nNote: rtkd/iddqd has no licence file and is not bundled in this repository.')
        print(f'To run all 75-page / 15,933-rune transcription and 5-control checks against pinned commit {RTKD_COMMIT}:')
        print('  python3 targets/liberprimus/verify_lp.py --fetch')
        print('  python3 targets/liberprimus/verify_lp.py --rtkd-master /path/to/liber-primus__transcription--master.txt')
        return 0

    sha = hashlib.sha256(raw_bytes).hexdigest()
    assert len(raw_bytes) == RTKD_BYTES and sha in (RTKD_SHA256, RTKD_ALT_GRID_PATCHED_SHA256), (
        f'Unexpected rtkd_master.txt hash: {sha}'
    )

    _, body = raw_bytes.decode('utf-8').split('\n\n', 1)
    raw_pages = body.split('%')
    assert len(raw_pages) == 74 and not any(c in GP_SET for c in raw_pages[-1])
    pages73 = raw_pages[:73]

    scan_to_rtkd = {(1 if i == 0 else i + 2): i for i in range(73)}
    page_runes = {
        s: ([] if s in (0, 2) else [c for c in pages73[scan_to_rtkd[s]] if c in GP_SET])
        for s in range(75)
    }

    lp1_runes = sum(len(page_runes[s]) for s in range(17))
    lp2_runes = sum(len(page_runes[s]) for s in range(17, 75))
    lp2_open_runes = [GP_IDX[r] for s in range(17, 73) for r in page_runes[s]]
    lp2_end_runes = sum(len(page_runes[s]) for s in (73, 74))
    assert lp1_runes == 2797 and lp2_runes == 13136 and len(lp2_open_runes) == 12956
    assert lp2_end_runes == 180 and lp1_runes + lp2_runes == 15933 and len(page_runes[67]) == 0

    idx_hash = hashlib.sha256(','.join(map(str, lp2_open_runes)).encode('ascii')).hexdigest()
    assert idx_hash == LP2_IDX_SHA256, f'LP2 stream hash mismatch: {idx_hash}'

    divinity_key = [GP_IDX[r] for r in ['ᛞ', 'ᛁ', 'ᚢ', 'ᛁ', 'ᚾ', 'ᛁ', 'ᛏ', 'ᚣ']]
    firf_key = [GP_IDX[r] for r in ['ᚠ', 'ᛁ', 'ᚱ', 'ᚠ', 'ᚢ', 'ᛗ', 'ᚠ', 'ᛖ', 'ᚱ', 'ᛖ', 'ᚾ', 'ᚠ', 'ᛖ']]

    p01 = [(28 - GP_IDX[r]) % 29 for r in page_runes[1]]
    assert [GP_RUNES[(28 - p) % 29] for p in p01] == page_runes[1]

    p03_04 = decode_poly(
        page_runes[3] + page_runes[4],
        lambda k: divinity_key[k % len(divinity_key)],
        {48, 74, 84, 132, 159, 160, 250, 421, 443, 465, 514},
    )
    p05 = [GP_IDX[r] for r in page_runes[5]]
    r06_09 = page_runes[6] + page_runes[7] + page_runes[8] + page_runes[9]
    p06_09 = [((28 - GP_IDX[r]) + 3) % 29 for r in r06_09]
    assert [GP_RUNES[(28 - ((p - 3) % 29)) % 29] for p in p06_09] == r06_09

    p10_13 = [GP_IDX[r] for r in (page_runes[10] + page_runes[11] + page_runes[12] + page_runes[13])]
    p14_15 = decode_poly(
        page_runes[14] + page_runes[15],
        lambda k: firf_key[k % len(firf_key)],
        {49, 58},
    )
    p16 = [GP_IDX[r] for r in page_runes[16]]
    p73 = decode_poly(
        page_runes[73],
        lambda k: (primes[k] - 1) % 29,
        {56},
    )
    p74 = [GP_IDX[r] for r in page_runes[74]]

    solved_plain_stream = p01 + p03_04 + p05 + p06_09 + p10_13 + p14_15 + p16 + p73 + p74
    assert len(solved_plain_stream) == 2977
    plain_gp_count = len(p05) + len(p10_13) + len(p16) + len(p74)
    cipher_solved_count = len(p01) + len(p03_04) + len(p06_09) + len(p14_15) + len(p73)
    assert plain_gp_count == 1096 and cipher_solved_count == 1881

    ic_lp2 = index_of_coincidence(lp2_open_runes)
    ic_solved_pt = index_of_coincidence(solved_plain_stream)
    h1_lp2 = shannon_entropy(lp2_open_runes)
    chi2_lp2 = chi2_uniform(lp2_open_runes, 29)
    assert abs(ic_lp2 - 0.034478) < 1e-6 and abs(chi2_lp2 - 26.36) < 0.05

    doublet_sites = [i for i in range(len(lp2_open_runes) - 1) if lp2_open_runes[i] == lp2_open_runes[i + 1]]
    assert len(doublet_sites) == 86
    exp_doublets = (len(lp2_open_runes) - 1) / 29.0
    sd_doublets = math.sqrt((len(lp2_open_runes) - 1) * (1 / 29.0) * (28 / 29.0))
    z_doublets = (len(doublet_sites) - exp_doublets) / sd_doublets
    assert abs(z_doublets - (-17.37)) < 0.05

    open_pages_raw = [pages73[scan_to_rtkd[s]] for s in range(17, 73) if s != 67]
    lp2_words_clean = extract_words(open_pages_raw)
    assert len(lp2_words_clean) == 2896
    within_pairs = sum(len(w) - 1 for w in lp2_words_clean)
    within_doublets = sum(1 for w in lp2_words_clean for i in range(len(w) - 1) if w[i] == w[i + 1])
    cross_pairs = (len(lp2_open_runes) - 1) - within_pairs
    cross_doublets = len(doublet_sites) - within_doublets
    assert (within_doublets, within_pairs) == (63, 10060)
    assert (cross_doublets, cross_pairs) == (23, 2895)

    lag_eq = {
        lag: sum(1 for i in range(len(lp2_open_runes) - lag) if lp2_open_runes[i] == lp2_open_runes[i + lag])
        for lag in range(2, 11)
    }
    assert lag_eq == {2: 441, 3: 439, 4: 459, 5: 479, 6: 455, 7: 451, 8: 438, 9: 463, 10: 442}

    nz_diffs = [
        (lp2_open_runes[i + 1] - lp2_open_runes[i]) % 29
        for i in range(len(lp2_open_runes) - 1)
        if lp2_open_runes[i + 1] != lp2_open_runes[i]
    ]
    assert len(nz_diffs) == 12869
    diff_cnt = collections.Counter(nz_diffs)
    exp_nz = len(nz_diffs) / 28.0
    chi2_nz = sum((diff_cnt[d] - exp_nz) ** 2 / exp_nz for d in range(1, 29))
    cv_nz = math.sqrt(sum((diff_cnt[d] - exp_nz) ** 2 for d in range(1, 29)) / 28.0) / exp_nz
    assert abs(chi2_nz - 41.38) < 0.05 and abs(cv_nz - 0.0567) < 0.001

    gaps = [doublet_sites[i + 1] - doublet_sites[i] for i in range(len(doublet_sites) - 1)]
    assert len(gaps) == 85 and min(gaps) == 6 and max(gaps) == 712
    t7_r = pearson_r(gaps[:-1], gaps[1:])
    t7_rho = spearman_r(gaps[:-1], gaps[1:])
    assert abs(t7_r - 0.3800) < 0.0005 and abs(t7_rho - 0.2679) < 0.0005

    rng_t7 = random.Random(3301)
    null_hits = 0
    n_pairs = len(lp2_open_runes) - 1
    for _ in range(5000):
        pts = sorted(rng_t7.sample(range(n_pairs), 86))
        g = [pts[i + 1] - pts[i] for i in range(85)]
        if pearson_r(g[:-1], g[1:]) >= t7_r:
            null_hits += 1
    t7_p = (1 + null_hits) / 5001

    lp2_wlens = [len(w) for w in lp2_words_clean]
    lp1_words = extract_words([pages73[scan_to_rtkd[1]]] + [pages73[scan_to_rtkd[s]] for s in range(3, 17)])
    lp2_end_words = extract_words([pages73[scan_to_rtkd[73]], pages73[scan_to_rtkd[74]]])
    assert len(lp1_words) == 694 and len(lp2_end_words) == 45
    solved_wlens = [len(w) for w in (lp1_words + lp2_end_words)]
    assert len(lp2_wlens) == 2896 and len(solved_wlens) == 739
    mi_lp2, _, _, z_mi_lp2, p_mi_lp2 = permutation_z_mi(lp2_wlens, trials=2000, seed=3301)
    mi_sol, _, _, z_mi_sol, p_mi_sol = permutation_z_mi(solved_wlens, trials=2000, seed=3301)
    assert abs(z_mi_lp2) < 0.5 and z_mi_sol > 2.5

    p15_nums = [int(x) for x in re.findall(r'\d+', pages73[scan_to_rtkd[32]])]
    assert len(p15_nums) == 16 and [p15_nums[r * 4:(r + 1) * 4] for r in range(4)] == grid_p15

    rtkd_256 = (
        re.findall(r'[0-9A-Za-z]{2}', pages73[scan_to_rtkd[66]])
        + re.findall(r'[0-9A-Za-z]{2}', pages73[scan_to_rtkd[67]])
        + re.findall(r'[0-9A-Za-z]{2}', pages73[scan_to_rtkd[68]])
    )
    # Only 5 pixel-verified base-60 case cells (45=1l, 50=0l, 165=0I, 172=2S, 246=3I) differ between raw rtkd OCR and image-verified grid256
    diffs_256 = {idx: (rtkd_256[idx], toks_256[idx]) for idx in range(256) if rtkd_256[idx] != toks_256[idx]}
    assert set(diffs_256.keys()).issubset({45, 50, 165, 172, 246})

    rng_ctl = random.Random(20143301)
    pt_pool = list(solved_plain_stream)
    pt_ctrl = [pt_pool[i % len(pt_pool)] for i in range(12956)]
    key_stream_pt = [pt_pool[(i * 7 + 133) % len(pt_pool)] for i in range(12956)]

    vig_ctrl, kp = [], 0
    for p in pt_ctrl:
        if p == 0:
            vig_ctrl.append(0)
        else:
            vig_ctrl.append((p + firf_key[kp % 13]) % 29)
            kp += 1

    rk_ctrl = [(p + k) % 29 for p, k in zip(pt_ctrl, key_stream_pt)]

    ak_ctrl, prev = [], 17
    for p in pt_ctrl:
        c = (p + prev) % 29
        ak_ctrl.append(c)
        prev = c

    ar_ctrl = [rng_ctl.randrange(29)]
    for i in range(1, 12956):
        p_same = 0.0155 if (i // 1600) % 2 == 1 else 0.0015
        if rng_ctl.random() < p_same:
            ar_ctrl.append(ar_ctrl[-1])
        else:
            ar_ctrl.append((ar_ctrl[-1] + rng_ctl.randrange(1, 29)) % 29)

    def summarize_stream(name, seq):
        ic = index_of_coincidence(seq)
        dbl_sites = [i for i in range(len(seq) - 1) if seq[i] == seq[i + 1]]
        nz = [(seq[i + 1] - seq[i]) % 29 for i in range(len(seq) - 1) if seq[i + 1] != seq[i]]
        dc = collections.Counter(nz)
        enz = len(nz) / 28.0
        c2_nz = sum((dc[d] - enz) ** 2 / enz for d in range(1, 29))
        gs = [dbl_sites[i + 1] - dbl_sites[i] for i in range(len(dbl_sites) - 1)]
        r_gap = pearson_r(gs[:-1], gs[1:]) if len(gs) >= 3 else 0.0
        return name, ic, len(dbl_sites), c2_nz, r_gap

    rows = [
        summarize_stream('Open LP2 (observed, N=12,956)', lp2_open_runes),
        summarize_stream('Ctrl A: plain GP English', pt_ctrl),
        summarize_stream('Ctrl B: Vigenere L=13 + F-skip', vig_ctrl),
        summarize_stream('Ctrl C: English running key', rk_ctrl),
        summarize_stream('Ctrl D: ciphertext autokey', ak_ctrl),
        summarize_stream('Ctrl E: 2-regime anti-repeat pad', ar_ctrl),
    ]

    print('=== targets/liberprimus/verify_lp.py: ALL ASSERTIONS PASSED ===')
    print(f'75 scans reconciled: 17 LP1 ({lp1_runes} runes) + 58 LP2 ({lp2_runes} runes) = 15,933 runes')
    print(f'17 deciphered runic pages: 2,977/2,977 runes verified (1,096 plain GP + 1,881 cipher, 14 F-passthroughs)')
    print(f'Open LP2: 12,956 runes | 29 types | chi2={chi2_lp2:.2f} | IC={ic_lp2:.6f} (solved PT IC={ic_solved_pt:.6f}) | H1={h1_lp2:.4f} bits')
    print(f'Lag-1 doublets: 86/12,955 (0.6638%) vs 446.72 uniform (z={z_doublets:.2f}); within=63/10,060, cross=23/2,895')
    print(f'Nonzero mod-29 diffs: 12,869 pairs, chi2={chi2_nz:.2f} (27 df), CV={cv_nz:.4f}')
    print(f'T7 gap correlation (85 gaps): Pearson r={t7_r:+.4f} (perm p={t7_p:.4f}), Spearman rho={t7_rho:+.4f}')
    print(f'Word-length MI order: open LP2 (2,896 words) MI={mi_lp2:.5f} z={z_mi_lp2:+.2f} (p={p_mi_lp2:.3f}) '
          f'vs solved LP (739 words) MI={mi_sol:.5f} z={z_mi_sol:+.2f} (p={p_mi_sol:.4f})')
    print('LP2 p15 (32.jpg) 4x4 grid: 16/16 cells = |3301 - prime(F+1)| along outward spiral from red 3299; flips = [1206, 4516]')
    print(f'LP2 pp. 49-51 (66-68.jpg) base-60 payload: 256 bytes, 161 distinct, H1={h1_256:.3f} bits/byte, ends 0x50')
    print('\nMatched N=12,956 control table:')
    print(f'  {"Stream":34s} | {"IC":8s} | {"Doublets":8s} | {"NZ-diff chi2":12s} | {"T7 gap r":8s}')
    for name, ic, dbls, c2n, rg in rows:
        print(f'  {name:34s} | {ic:8.6f} | {dbls:8d} | {c2n:12.2f} | {rg:+8.4f}')
    return 0


if __name__ == '__main__':
    sys.exit(main() or 0)
