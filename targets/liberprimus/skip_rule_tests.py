#!/usr/bin/env python3
"""targets/liberprimus/skip_rule_tests.py - key tests under the skip-on-double rule.

Context: issue #3028. The open block (LP2 pp. 0-55, scans 17-72, 12,956 runes) has
86 doublets where a flat cipher gives ~447. The one simulated procedure that matches
every first-difference statistic is "if the output rune would equal the previous
ciphertext rune, take the NEXT key value" (applied ~84 % of the time). That rule
desynchronises a key, so key families have to be retested WITH it.

Checks (each subcommand prints its own table):
  doublets  doublet rate inside / across words / across sentence ends, +1 / -1, d=2
  simulate  doublet fingerprint of concrete procedures applied to held-out English
  t7        inter-doublet gap autocorrelation (NOTES T7), with the corrected
            largest-gaps vs consecutive-run breakdown
  primes    key p, p-1, p+1 (mod 29)                       } skip-aware beam decryption,
  totient   key phi(n), phi(n) from n=2, phi(phi(n)), Phi(n) } sign +/-, atbash, literal-F
  grid      256-token base-60 grid (texts/lp2_grid256.txt)  } yes/no, key restarted per
            and the three magic squares, cyclic, all starts } page and continuous over the
  hash      the 512-bit digest on 73.jpg, 111 conversions   } block. Each: positive control
  layers    "4 layers": direction x atbash x word x stream  } + real + random controls.
  crib      running key from English text, local crib-drag, with skips
  all       everything above

Decryption under the rule: at position i a skip is possible only if
  c[i] - s*k[j+1] == c[i-1] - s*k[j]      (mod 29)
(the encryptor would have produced c[i-1] again with k[j]). With literal-F, c[i] = F
may be an unencrypted F that does not advance the key. Ambiguities are resolved by a
beam search (width 8) scored with an English rune-trigram model. Score = mean
log-probability per rune: English ~ -7.8, random text ~ -11 (short segments with many
variants reach ~ -10.4, which is why every family is compared with random controls
processed identically).

Positive controls: held-out English encrypted with a member of the family, skips at
84 %, literal-F; the decryptor must read it back. Negative controls: random plaintext
encrypted with a random key and the same skip rule (same doublet deficit), searched
with the same family.

English model: Emerson, Essays First Series (Gutenberg #2944) runes [0:250000] and
Blake, The Marriage of Heaven and Hell (Gutenberg #45315); held-out text for controls:
Emerson runes [260000:]. Both public domain, fetched from gutenberg.org into the temp
dir (or give local copies with --corpus EMERSON BLAKE).

Usage:
  python3 skip_rule_tests.py --fetch doublets t7 simulate
  python3 skip_rule_tests.py --fetch primes totient --randoms 5 --jobs 4
  python3 skip_rule_tests.py --rtkd-master <file.txt> --corpus em.txt bl.txt all
Stdlib only. The rune transcription is not redistributed: --fetch downloads the rtkd
master pinned in verify_lp.py (same commit and SHA-256).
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
import time
import urllib.request
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
RTKD_COMMIT = 'f2267b0c2f1e1d2662806b90b9c3a2953b3a7023'
RTKD_URL = ('https://raw.githubusercontent.com/rtkd/iddqd/' + RTKD_COMMIT +
            '/liber-primus__transcription--master/liber-primus__transcription--master.txt')
RTKD_BYTES = 54478
RTKD_SHA256 = 'e21743ccd9a07f3845d52a329c61b9fa69e9ca6a44ee3ba0db8f28a0d7065004'
LP2_IDX_SHA256 = '023312066df471005264b9cbe7997cb77d2a9a6a2dc9b3316d22674023af1585'
GUTENBERG = {'emerson': 'https://www.gutenberg.org/cache/epub/2944/pg2944.txt',
             'blake': 'https://www.gutenberg.org/cache/epub/45315/pg45315.txt'}

RUNES = 'ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ'
LATIN = 'F U TH O R C G W H N I J EO P X S T B E M L NG OE D A AE Y IA EA'.split()
GP_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67,
             71, 73, 79, 83, 89, 97, 101, 103, 107, 109)
IDX = {r: i for i, r in enumerate(RUNES)}
TO_RUNE = dict(zip(LATIN, range(29)))
TO_RUNE.update({'V': 1, 'K': 5, 'Z': 15, 'ING': 21, 'IO': 27, 'Q': None})
LAT_RE = re.compile('|'.join(sorted((k for k in TO_RUNE if k != 'Q'), key=len, reverse=True)))

BEAM = 8
SKIP_Q = 0.84
DIGEST_73 = ('36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a84'
             '25893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4')
SQUARES = {
    'square3301-5x5': [[434, 1311, 312, 278, 966], [204, 812, 934, 280, 1071], [626, 620, 809, 620, 626],
                       [1071, 280, 934, 812, 204], [966, 278, 312, 1311, 434]],
    'square1033-7x7': [[7, 375, 236, 190, 27, 17, 181], [351, 223, 14, 47, 293, 98, 7],
                       [456, 232, 121, 114, 72, 23, 15], [16, 65, 270, 331, 270, 65, 16],
                       [15, 23, 72, 114, 121, 232, 456], [7, 98, 293, 47, 14, 223, 351],
                       [181, 17, 27, 190, 236, 375, 7]],
    'square1033-5x5': [[272, 138, 341, 131, 151], [366, 199, 130, 320, 18], [226, 245, 91, 245, 226],
                       [18, 320, 130, 199, 366], [151, 131, 341, 138, 272]],
}
LAYER_WORDS = ['DIUINITY', 'FIRFUMFERENFE', 'CIRCUMFERENCE', 'CICADA', 'PRIMES', 'TOTIENT', 'SACRED',
               'INSTAR', 'KOAN', 'WISDOM', 'TRUTH', 'SHADOW', 'PARABLE', 'LIBERPRIMUS', 'PILGRIM',
               'MOBIUS', 'EMERGENCE', 'ENLIGHTENMENT', 'CONSUMPTION', 'PRESERUATION', 'ADHERENCE',
               'INSTRUCTION', 'WELCOME', 'VOID', 'SELF', 'LAW', 'VOICE', 'PATH', 'DEEPWEB', 'AN', 'END',
               'UNREASONABLE', 'FOUR', 'THREETHREEZEROONE']
KEY_LEN = 20000


# ---------------------------------------------------------------- data
def fetch_cached(url, name, size=None, sha=None):
    """Download url into the temp dir once; check size / SHA-256 when given."""
    path = pathlib.Path(tempfile.gettempdir()) / name
    if path.exists():
        data = path.read_bytes()
        if (size is None or len(data) == size) and (sha is None or hashlib.sha256(data).hexdigest() == sha):
            return data
    with urllib.request.urlopen(url, timeout=60) as r:
        data = r.read()
    if size is not None:
        assert len(data) == size, f'{name}: size {len(data)} != {size}'
    if sha is not None:
        assert hashlib.sha256(data).hexdigest() == sha, f'{name}: SHA-256 mismatch'
    path.write_bytes(data)
    return data


def load_rtkd(args):
    if args.rtkd_master:
        data = pathlib.Path(args.rtkd_master).read_bytes()
        assert hashlib.sha256(data).hexdigest() == RTKD_SHA256, 'local rtkd master: SHA-256 mismatch'
        return data
    if args.fetch:
        return fetch_cached(RTKD_URL, 'rtkd_master_' + RTKD_COMMIT[:12] + '.txt', RTKD_BYTES, RTKD_SHA256)
    raise SystemExit('Need --fetch or --rtkd-master <file> (the transcription is not redistributed).')


def open_block(data):
    """Pages of the open block as rune-index lists (+ word / sentence boundary flags)."""
    text = data.decode('utf-8-sig')
    body = text.split('\n\n', 1)[1]
    pages = body.split('%')
    pages = pages[15:71]                      # scans 17-72 (verify_lp.py page map)
    runes, word_start, sent_start, per_page = [], [], [], []
    for pg in pages:
        joined = re.sub(r'([^\-./\s])/\s*(?=[^\-./&$§\s])', r'\1', pg)   # words split over a line end
        new_word = new_sent = True
        cur = []
        for ch in joined:
            if ch in IDX:
                runes.append(IDX[ch]); word_start.append(new_word); sent_start.append(new_sent)
                cur.append(IDX[ch]); new_word = new_sent = False
            elif ch in '-&$§':
                new_word = True
            elif ch in '.&$§':
                new_word = new_sent = True
            if ch in '.&$§':
                new_sent = True
        per_page.append(cur)
    h = hashlib.sha256(','.join(map(str, runes)).encode()).hexdigest()
    assert len(runes) == 12956 and h == LP2_IDX_SHA256, 'open block does not match verify_lp.py'
    return runes, word_start, sent_start, per_page


def latin_to_runes(t):
    t = re.sub(r'[^A-Z]', '', t.upper()).replace('Q', 'CW')
    return [TO_RUNE[m] for m in LAT_RE.findall(t)]


def latin_words(t):
    out, starts = [], []
    for w in re.findall(r'[A-Z]+', t.upper().replace('Q', 'CW')):
        r = latin_to_runes(w)
        out += r; starts += [True] + [False] * (len(r) - 1)
    return out, starts


def gutenberg_body(raw):
    t = raw.decode('utf-8', errors='ignore')
    a = t.find('*** START OF'); b = t.find('*** END OF')
    if a >= 0:
        t = t[t.find('\n', a) + 1: b if b > a else None]
    return t


def load_corpus(args):
    if args.corpus:
        em, bl = (pathlib.Path(p).read_bytes() for p in args.corpus)
    else:
        em = fetch_cached(GUTENBERG['emerson'], 'pg2944_emerson.txt')
        bl = fetch_cached(GUTENBERG['blake'], 'pg45315_blake.txt')
    return gutenberg_body(em), gutenberg_body(bl)


def trigram_model(train):
    cnt = [0] * 29 ** 3
    for a, b, c in zip(train, train[1:], train[2:]):
        cnt[(a * 29 + b) * 29 + c] += 1
    tot = sum(cnt)
    return [math.log((v + 0.5) / (tot + 0.5 * 29 ** 3)) for v in cnt]


# ---------------------------------------------------------------- skip rule
def encrypt(P, K, s=1, frule=False, q=SKIP_Q, rng=None, j=0):
    """c = p + s*k (mod 29); literal-F passes F unencrypted; a would-be doublet takes the next key value with prob q."""
    rng = rng or random.Random(0)
    out = []
    for p in P:
        if frule and p == 0:
            out.append(0); continue
        y = (p + s * K[j]) % 29; j += 1
        if out and y == out[-1] and rng.random() < q:
            y = (p + s * K[j]) % 29; j += 1
        out.append(y)
    return out


def decrypt(C, K, s, atb, frule, j0, LPM):
    """Skip-aware beam decryption. Returns (mean score per rune, plaintext, final key index)."""
    uni = -3.37
    beam = [(0.0, j0, -1, -1, None)]            # score, key index, prev2, prev1, path node
    for i, ci in enumerate(C):
        new = []
        cprev = C[i - 1] if i else None
        for sc, j, a, b, node in beam:
            cands = [((ci - s * K[j]) % 29, j + 1)]
            if i and (ci - s * K[j + 1]) % 29 == (cprev - s * K[j]) % 29:
                cands.append(((ci - s * K[j + 1]) % 29, j + 2))
            if frule and ci == 0:
                cands.append((None, j))
            for q, nj in cands:
                pt = 0 if q is None else ((28 - q) if atb else q)
                d = uni if a < 0 else LPM[(a * 29 + b) * 29 + pt]
                new.append((sc + d, nj, b, pt, (pt, node)))
        new.sort(key=lambda x: -x[0])
        beam = new[:BEAM]
    sc, j, _, _, node = beam[0]
    txt = []
    while node:
        txt.append(node[0]); node = node[1]
    return sc / len(C), txt[::-1], j


def search(task):
    """Best decryption of one key variant over all pages: per-page restart (first 120 runes),
    continuous over the block, and optionally every start offset on the first page (80 runes)."""
    name, K, pages, starts, directions, LPM = task
    best = (-99.0, '', None)
    for s in (1, -1):
        for atb in (False, True):
            for frule in (False, True):
                v = f"{name} {'+' if s > 0 else '-'}{' atb' if atb else ''}{' F' if frule else ''}"
                for dname, pp in directions(pages):
                    for pi, C in enumerate(pp):
                        sc, txt, _ = decrypt(C[:120], K, s, atb, frule, 0, LPM)
                        if sc > best[0]:
                            best = (sc, f'{v} {dname} restart page#{pi}', txt)
                j = 0
                for pi, C in enumerate(pages):
                    sc, txt, j = decrypt(C, K, s, atb, frule, j, LPM)
                    if sc > best[0]:
                        best = (sc, f'{v} continuous page#{pi}', txt)
                for st in range(1, starts):
                    sc, txt, _ = decrypt(pages[0][:80], K, s, atb, frule, st, LPM)
                    if sc > best[0]:
                        best = (sc, f'{v} start {st}', txt)
    return best


def forward(pages):
    yield '->', pages


def both_ways(pages):
    yield '->', pages
    yield '<-', [p[::-1] for p in pages]


def cyc(k, n=KEY_LEN):
    return [k[i % len(k)] for i in range(n)]


# ---------------------------------------------------------------- key families
def sieve_phi(M):
    phi = list(range(M + 1))
    for i in range(2, M + 1):
        if phi[i] == i:
            for k in range(i, M + 1, i):
                phi[k] -= phi[k] // i
    return phi


def fam_primes():
    phi = sieve_phi(250000)
    pr = [n for n in range(2, 250000) if phi[n] == n - 1]
    return [(f, [(p + o) % 29 for p in pr], 0, forward) for f, o in (('p', 0), ('p-1', -1), ('p+1', 1))]


def fam_totient():
    M = 60000
    phi = sieve_phi(M)
    PHI = [phi[n] % 29 for n in range(1, M)]
    cum, s = [], 0
    for n in range(1, M):
        s += phi[n]; cum.append(s % 29)
    return [('phi(n)', PHI, 0, forward), ('phi(n) from 2', PHI[1:], 0, forward),
            ('phi(phi(n))', [phi[phi[n]] % 29 for n in range(1, M)], 0, forward), ('Phi(n)', cum, 0, forward)]


def fam_grid():
    rows = []
    for line in (HERE / 'texts' / 'lp2_grid256.txt').read_text(encoding='utf-8').splitlines():
        if re.fullmatch(r'(\S\S )+\S\S\s*', line) and not line.startswith('#'):
            rows.append(line.split())
    assert len(rows) == 32 and all(len(r) == 8 for r in rows)
    a60 = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwx'
    M = [[a60.index(d[0]) * 60 + a60.index(d[1]) for d in r] for r in rows]
    D2 = [[a60.index(d[1]) for d in r] for r in rows]

    def orders(X):
        flat = [v for r in X for v in r]
        cols = [X[i][j] for j in range(8) for i in range(32)]
        per_page = [X[i][j] for a, b in ((0, 10), (10, 23), (23, 32)) for j in range(8) for i in range(a, b)]
        return {'rows': flat, 'reversed': flat[::-1], 'columns': cols, 'columns/page': per_page}
    keys = {}
    for o, k in orders(M).items():
        keys[f'byte%29 {o}'] = [v % 29 for v in k]
        keys[f'byte%29->GPprime-1 {o}'] = [(GP_PRIMES[v % 29] - 1) % 29 for v in k]
    for o, k in orders(D2).items():
        keys[f'2nd digit {o}'] = [v % 29 for v in k]
    flat = [v for r in M for v in r]
    keys['byte differences'] = [(flat[(i + 1) % 256] - flat[i]) % 29 for i in range(256)]
    for n, S in SQUARES.items():
        keys[n + ' rows'] = [v % 29 for r in S for v in r]
        keys[n + ' columns'] = [S[i][j] % 29 for j in range(len(S)) for i in range(len(S))]
    return [(n, cyc(k), len(k), forward) for n, k in keys.items()]


def digest_keys(h):
    letters = {ch: latin_to_runes(ch)[0] for ch in 'abcdef'}
    b = bytes.fromhex(h); n = int(h, 16); b29 = []
    while n:
        b29.append(n % 29); n //= 29
    direct = {'hex': [int(ch, 16) for ch in h],
              'hexGP': [int(ch) if ch.isdigit() else letters[ch] for ch in h],
              'hexGPprime': [int(ch) if ch.isdigit() else GP_PRIMES[letters[ch]] % 29 for ch in h],
              'byte%29': [v % 29 for v in b], 'base29': b29[::-1]}
    for k in list(direct):
        direct[k + '~'] = direct[k][::-1]
    chain, x = [], b
    for _ in range(300):
        x = hashlib.sha512(x).digest(); chain += [v % 29 for v in x]
    nums = {'int': int(h, 16),
            'dec10': int(''.join(str(int(ch, 16)) for ch in h)),
            'dec1': int(''.join(ch if ch.isdigit() else str('abcdef'.index(ch) + 1) for ch in h)),
            'decRune': int(''.join(ch if ch.isdigit() else str(letters[ch]) for ch in h)),
            'decGP': int(''.join(ch if ch.isdigit() else str(GP_PRIMES[letters[ch]]) for ch in h))}
    divs = {'1033': 1033, '3301': 3301, '29': 29, '1033x3301': 1033 * 3301, '3299': 3299}
    out = [(k + ' cyclic', cyc(v), len(v), forward) for k, v in direct.items()]
    out.append(('SHA-512 chain', chain[:KEY_LEN], 0, forward))
    for jn, n in nums.items():
        for jd, d in divs.items():
            q = n // d
            dig = [int(x) for x in str(q)]
            bb, m = [], q
            while m:
                bb.append(m % 29); m //= 29
            for jk, k in (('dec', dig), ('b29', bb[::-1])):
                out.append((f'{jn}/{jd} {jk} cyclic', cyc(k), 0, forward))
                out.append((f'{jn}/{jd} {jk}~ cyclic', cyc(k[::-1]), 0, forward))
    return out


def fam_layers():
    phi = sieve_phi(250000)
    pr = [n for n in range(2, 250000) if phi[n] == n - 1]
    streams = {'p': [p % 29 for p in pr], 'p-1': [(p - 1) % 29 for p in pr], 'p+1': [(p + 1) % 29 for p in pr],
               'phi(n)': [phi[n] % 29 for n in range(1, 250000)]}
    out = []
    for w in LAYER_WORDS:
        wr = latin_to_runes(w)
        for sn, S in streams.items():
            for sw in (1, -1):
                for sp in (1, -1):
                    K = [(sw * wr[j % len(wr)] + sp * S[j]) % 29 for j in range(KEY_LEN)]
                    out.append((f"{w} {'+' if sw > 0 else '-'}W {sn} {'+' if sp > 0 else '-'}P", K, 0, both_ways))
    return out


# ---------------------------------------------------------------- runners
def random_block(pages, rng):
    """Random plaintext + random key + skip rule: same lengths and the same doublet deficit."""
    return [encrypt([rng.randrange(29) for _ in p], [rng.randrange(29) for _ in range(3 * len(p) + 5)],
                    1, False, SKIP_Q, rng) for p in pages]


def best_over(family, pages, LPM, pool):
    tasks = [(n, K, pages, st, dr, LPM) for n, K, st, dr in family]
    res = pool.map(search, tasks, chunksize=1) if pool else map(search, tasks)
    return max(res, key=lambda r: r[0])


def run_family(label, family, control, ctx, args, pool):
    pages, held, LPM = ctx['pages'], ctx['held'], ctx['LPM']
    print(f'\n== {label}: {len(family)} keys x sign x atbash x literal-F', flush=True)
    t0 = time.time()
    name, K, j0, rev, sign = control
    pt = held[:120]
    ct = encrypt(pt, K[j0:], sign, True, SKIP_Q, random.Random(7))
    if rev:
        ct = ct[::-1]
    b = best_over(family, [ct], LPM, pool)
    hit = sum(x == y for x, y in zip(b[2], pt))
    print(f'positive control ({name}): score {b[0]:.3f}, read back {hit}/{min(len(b[2]), len(pt))} | best: {b[1]}', flush=True)
    real = best_over(family, pages, LPM, pool)
    print(f'REAL open block:            score {real[0]:.3f} | best: {real[1]}', flush=True)
    print('   text:', ''.join(LATIN[x] for x in real[2][:40]), flush=True)
    rng = random.Random(100)
    rnd = []
    for _ in range(args.randoms):
        if label.startswith('hash'):
            fam = digest_keys('%0128x' % rng.getrandbits(512))
            rnd.append(best_over(fam, pages, LPM, pool)[0])
        else:
            rnd.append(best_over(family, random_block(pages, rng), LPM, pool)[0])
    rnd.sort()
    what = 'random digests on the real block' if label.startswith('hash') else 'random texts, same doublet deficit'
    print(f'{what} ({args.randoms}): ' + ', '.join(f'{x:.3f}' for x in rnd), flush=True)
    if rnd:
        print(f'real is above {sum(x < real[0] for x in rnd)}/{len(rnd)} controls  [{time.time() - t0:.0f} s]', flush=True)
    return real[0], rnd


def check_doublets(ctx):
    R, ws, ss = ctx['runes'], ctx['word_start'], ctx['sent_start']
    n = len(R) - 1
    d = [(b - a) % 29 for a, b in zip(R, R[1:])]
    cd = collections.Counter(d)
    mean_other = sum(cd[k] for k in range(2, 28)) / 26
    print('\n== doublets (open block, 12,956 runes, line-split words joined)')
    print(f'doublets {cd[0]} ({100 * cd[0] / n:.2f} %), flat expectation {n / 29:.1f}')
    print(f'+1: {cd[1]}, -1: {cd[28]}, mean of differences 2..27: {mean_other:.1f}')
    groups = {'inside words': [], 'across word boundary': [], 'across sentence/paragraph end': []}
    for i in range(n):
        g = 'across sentence/paragraph end' if ss[i + 1] else ('across word boundary' if ws[i + 1] else 'inside words')
        groups[g].append(R[i] == R[i + 1])
    for g, v in groups.items():
        print(f'  {g:32s} {100 * sum(v) / len(v):.2f} %  ({sum(v)}/{len(v)})')
    d2 = sum(R[i] == R[i + 2] for i in range(len(R) - 2))
    print(f'distance 2: {100 * d2 / (len(R) - 2):.2f} % (flat 3.45 %)')


def check_t7(ctx):
    R = ctx['runes']
    pos = [i for i in range(len(R) - 1) if R[i] == R[i + 1]]
    g = [b - a for a, b in zip(pos, pos[1:])]

    def r1(x):
        a, b = x[:-1], x[1:]
        ma, mb = sum(a) / len(a), sum(b) / len(b)
        sab = sum((u - ma) * (v - mb) for u, v in zip(a, b))
        return sab / math.sqrt(sum((u - ma) ** 2 for u in a) * sum((v - mb) ** 2 for v in b))
    med = sorted(g)[len(g) // 2]
    r = r1(g)
    rng = random.Random(1)
    perm = sum(r1(rng.sample(g, len(g))) >= r for _ in range(5000)) / 5000
    top3 = sorted(range(len(g)), key=lambda i: g[i])[-3:]
    gt = [med if i in top3 else v for i, v in enumerate(g)]
    k = max(range(len(g) - 2), key=lambda i: g[i] + g[i + 1] + g[i + 2])
    gc = [med if k <= i < k + 3 else v for i, v in enumerate(g)]
    print('\n== T7 inter-doublet gap autocorrelation')
    print(f'{len(pos)} doublets, {len(g)} gaps; Pearson r(g_k, g_k+1) = {r:+.3f}, permutation p = {perm:.4f}')
    print(f'three largest gaps {sorted(g)[-3:]} (positions {sorted(top3)}): replaced by median -> r = {r1(gt):+.3f}')
    print(f'largest consecutive run {g[k:k + 3]} (gaps {k}-{k + 2}, runes {pos[k]}-{pos[k + 3]}, '
          f'{pos[k + 3] - pos[k]} runes with 2 doublets inside): replaced -> r = {r1(gc):+.3f}')


def check_simulate(ctx):
    P, HR = ctx['sim_pt'], ctx['sim_ws']
    rng = random.Random(1)
    phi = sieve_phi(600000)
    pr = [n for n in range(2, 600000) if phi[n] == n - 1]

    def fp(R):
        d = [(b - a) % 29 for a, b in zip(R, R[1:])]
        cd = collections.Counter(d); mean = sum(cd[k] for k in range(3, 27)) / 24
        d2 = sum(R[i] == R[i + 2] for i in range(len(R) - 2)) / (len(R) - 2)
        return 100 * cd[0] / len(d), cd[1] / mean, cd[28] / mean, 100 * d2

    def otp(q=None, plus1=False):
        out = []
        for x in P:
            y = (x + rng.randrange(29)) % 29
            if q is not None and out and y == out[-1] and rng.random() < q:
                y = (y + 1) % 29 if plus1 else (x + rng.randrange(29)) % 29
            out.append(y)
        return out

    def prime_f(frule):
        out, i = [], 0
        for x in P:
            if frule and x == 0:
                out.append(0); continue
            out.append((x - (pr[i] - 1)) % 29); i += 1
        return out
    run_key = P[5000:] + P[:5000]
    ct_auto = [0]
    for i, x in enumerate(P):
        ct_auto.append((x + ct_auto[-1] + pr[i]) % 29)
    procs = [('open block (real)', ctx['runes']),
             ('OTP random key', otp()),
             ('running key (English)', [(x + y) % 29 for x, y in zip(P, run_key)]),
             ('prime-1 key, literal-F (LP2 56)', prime_f(True)),
             ('prime-1 key, no F-rule', prime_f(False)),
             ('totient phi(n), n = 1, 2, ...', [(x - phi[i + 1]) % 29 for i, x in enumerate(P)]),
             ('ciphertext autokey + prime', ct_auto[1:]),
             ('plaintext autokey + random', [(x + (P[i - 1] if i else 0) + rng.randrange(29)) % 29 for i, x in enumerate(P)]),
             ('doublet -> +1 (84 %)', otp(SKIP_Q, True)),
             ('doublet -> next key value (84 %)', otp(SKIP_Q)),
             ('doublet -> next key value (100 %)', otp(1.0))]
    print(f'\n== simulated procedures on held-out English ({len(P)} runes)')
    print(f"{'procedure':36s}{'doublets %':>11s}{'+1/mean':>9s}{'-1/mean':>9s}{'d=2 %':>8s}")
    for n, R in procs:
        a, b, c, d = fp(R)
        print(f'{n:36s}{a:11.2f}{b:9.2f}{c:9.2f}{d:8.2f}')


def check_crib(ctx, pool):
    LPM, held, runes = ctx['LPM'], ctx['held'], ctx['runes']
    N = len(runes)
    rng = random.Random(0)
    thr = {}
    for L in range(4, 9):
        sc = sorted(sum(LPM[(a * 29 + b) * 29 + c] for a, b, c in zip(k, k[1:], k[2:])) / (L - 2)
                    for k in ([rng.randrange(29) for _ in range(L)] for _ in range(100000)))
        thr[L] = sc[int(0.999 * len(sc))]
    pt = held[:N]; kl = held[N:2 * N + 2000]
    texts = {'OPEN BLOCK (real)': runes,
             'random #1 (same doublet deficit)': encrypt([rng.randrange(29) for _ in range(N)], [rng.randrange(29) for _ in range(3 * N)], 1, False, SKIP_Q, rng),
             'random #2 (same doublet deficit)': encrypt([rng.randrange(29) for _ in range(N)], [rng.randrange(29) for _ in range(3 * N)], 1, False, SKIP_Q, rng),
             'POS. running key, no skip': [(p + k) % 29 for p, k in zip(pt, kl)],
             'POS. running key, skip 84 %': encrypt(pt, kl, 1, False, SKIP_Q, random.Random(1)),
             'POS. running key, skip 100 %': encrypt(pt, kl, 1, False, 1.0, random.Random(2))}
    tasks = [(n, t, ctx['cribs'], thr, LPM) for n, t in texts.items()]
    print(f"\n== crib-drag running key: {len(ctx['cribs'])} cribs (4-8 runes) x every position; hits over the "
          f'99.9th-percentile threshold of random key fragments')
    print(f"{'':34s}" + ''.join(f'{s:>10s}' for s in CRIB_DIRS))
    for n, hits in (pool.map(crib_scan, tasks) if pool else map(crib_scan, tasks)):
        print(f'{n:34s}' + ''.join(f'{h:>10d}' for h in hits), flush=True)


CRIB_DIRS = ('C-P', 'P-C', 'C+P', 'atb(C-P)', 'atb(P-C)', 'atb(C+P)')


def crib_scan(task):
    name, T, cribs, thr, LPM = task
    fs = (lambda c, p: (c - p) % 29, lambda c, p: (p - c) % 29, lambda c, p: (c + p) % 29,
          lambda c, p: (28 - (c - p) % 29), lambda c, p: (28 - (p - c) % 29), lambda c, p: (28 - (c + p) % 29))
    hits = []
    for f in fs:
        h = 0
        for P in cribs:
            L = len(P); lim = thr[L] * (L - 2)
            for i in range(len(T) - L + 1):
                k = [f(T[i + j], P[j]) for j in range(L)]
                if sum(LPM[(k[j] * 29 + k[j + 1]) * 29 + k[j + 2]] for j in range(L - 2)) >= lim:
                    h += 1
        hits.append(h)
    return name, hits


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('tests', nargs='+', choices=['doublets', 'simulate', 't7', 'primes', 'totient', 'grid',
                                                  'hash', 'layers', 'crib', 'all'])
    ap.add_argument('--fetch', action='store_true', help='download the pinned rtkd master (and the corpus)')
    ap.add_argument('--rtkd-master', help='local copy of the pinned rtkd master')
    ap.add_argument('--corpus', nargs=2, metavar=('EMERSON', 'BLAKE'), help='local Gutenberg #2944 and #45315 files')
    ap.add_argument('--randoms', type=int, default=3, help='negative controls per key family (default 3)')
    ap.add_argument('--jobs', type=int, default=4, help='worker processes (default 4; 0 = none)')
    args = ap.parse_args()
    tests = ['doublets', 't7', 'simulate', 'primes', 'totient', 'grid', 'hash', 'layers', 'crib'] \
        if 'all' in args.tests else args.tests

    runes, ws, ss, pages = open_block(load_rtkd(args))
    ctx = {'runes': runes, 'word_start': ws, 'sent_start': ss, 'pages': [p for p in pages if len(p) >= 10]}
    if set(tests) - {'doublets', 't7'}:
        em, bl = load_corpus(args)
        emr = latin_to_runes(em)
        assert len(emr) > 300000, 'Emerson text too short - wrong file?'
        ctx['LPM'] = trigram_model(emr[:250000] + latin_to_runes(bl))
        ctx['held'] = emr[260000:]
        sim, sim_ws = latin_words(em[len(em) * 3 // 5:])
        ctx['sim_pt'], ctx['sim_ws'] = sim[:40000], sim_ws[:40000]
        words = collections.Counter(re.findall(r'[A-Z]+', (em + bl).upper()))
        cribs = []
        for w, _ in words.most_common():
            r = latin_to_runes(w)
            if 4 <= len(r) <= 8 and r not in cribs:
                cribs.append(r)
            if len(cribs) == 150:
                break
        ctx['cribs'] = cribs
        print(f'English model: {len(emr[:250000]) + len(latin_to_runes(bl))} runes; held-out {len(ctx["held"])} runes')
    pool = Pool(args.jobs) if args.jobs > 0 else None
    try:
        for t in tests:
            if t == 'doublets':
                check_doublets(ctx)
            elif t == 't7':
                check_t7(ctx)
            elif t == 'simulate':
                check_simulate(ctx)
            elif t == 'crib':
                check_crib(ctx, pool)
            elif t == 'primes':
                fam = fam_primes()
                run_family('primes', fam, ('p-1, sign +', fam[1][1], 0, False, 1), ctx, args, pool)
            elif t == 'totient':
                fam = fam_totient()
                run_family('totient', fam, ('phi(n), sign -', fam[0][1], 0, False, -1), ctx, args, pool)
            elif t == 'grid':
                fam = fam_grid()
                k = dict((n, K) for n, K, _, _ in fam)['byte%29 columns']
                run_family('grid + magic squares', fam, ('byte%29 columns, start 100', k, 100, False, 1), ctx, args, pool)
            elif t == 'hash':
                fam = digest_keys(DIGEST_73)
                k = dict((n, K) for n, K, _, _ in fam)['hexGP cyclic']
                run_family('hash (73.jpg digest)', fam, ('hexGP, start 40, sign -', k, 40, False, -1), ctx, args, pool)
            elif t == 'layers':
                fam = fam_layers()
                k = dict((n, K) for n, K, _, _ in fam)['PILGRIM -W phi(n) +P']
                run_family('4 layers', fam, ('PILGRIM -W, phi(n) +P, reversed', k, 0, True, 1), ctx, args, pool)
    finally:
        if pool:
            pool.close()
    return 0


if __name__ == '__main__':
    sys.exit(main() or 0)
