"""Reproducible held-out control test for HAB Cod. Guelf. 123 Blank. (#3807).

Checks:
1. LF SHA-256 integrity of the three pre-test frozen artifacts in verification/.
2. Blind held-out trigram log-probability score of verification/key_from_98_100.tsv
   applied to verification/transcription_59v_frozen.txt against 200 matched shuffled
   random keys (permuting the plaintext assignments over the exact same cipher glyphs).
3. Negative control: the reciprocal period table on scan 00096 (f. ~47v), confirming
   Brice Dudout's finding (PR #1027) that it does not read f. 59v.
4. Cross-folio checks on single short cipher headings/names in scans 00101, 00103,
   00104, and 00117.

Run from the repository root (or targets/hab123blank/):
    python targets/hab123blank/control_test.py
"""
import collections
import gzip
import hashlib
import json
import math
import pathlib
import random
import statistics

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

EXPECTED_SHA256 = {
    'transcription_98_100_frozen.txt': '265d2951e04254093634408bef37bba28e3141d7e33c0563fda09aa54ba6a0e2',
    'transcription_59v_frozen.txt': 'd2d7f18a29028658168a0291bd6daf773ac3362cbaa183c1c9bcc321a682a007',
    'key_from_98_100.tsv': 'b549ab9126d8f948938fc2dcbae0418aa21a624a8c49997a8928003213562cd4',
}

# Reciprocal table transcribed from HAB scan 00096 (f. ~47v, recipe 22), per Brice Dudout (PR #1027)
TABLE_00096 = {
    'a': 'h', 'h': 'a', 'b': 'p', 'p': 'b', 'c': 'q', 'q': 'c',
    'd': 't', 't': 'd', 'e': 'i', 'i': 'e', 'f': 's', 's': 'f',
    'g': 'y', 'y': 'g', 'l': 'r', 'r': 'l', 'm': 'n', 'n': 'm',
    'o': 'u', 'u': 'o',
}


def load_tsv_key(path: pathlib.Path) -> dict[str, str]:
    key = {}
    for row in path.read_text(encoding='utf-8').splitlines()[1:]:
        if not row.strip() or row.startswith('#'):
            continue
        parts = row.split('\t')
        key[parts[0]] = parts[1]
    return key


def load_lex(rel: str) -> dict[str, int]:
    data = json.load(gzip.open(ROOT / rel, 'rt', encoding='utf-8'))
    return {k.lower(): v for k, v in data.items() if k.isalpha() and k.isascii()}


def build_trigram_model():
    de = load_lex('lang/lexicons/de.json.gz')
    la = load_lex('lang/lexicons/la.json.gz')
    comb: dict[str, int] = {}
    for w, c in de.items():
        comb[w] = comb.get(w, 0) + c
    for w, c in la.items():
        comb[w] = comb.get(w, 0) + c * 3
    tri = collections.Counter()
    total = 0.0
    for w, c in comb.items():
        if c < 2:
            continue
        pw = '^' + w + '$'
        wt = math.log(c + 1)
        for i in range(len(pw) - 2):
            tri[pw[i:i + 3]] += wt
            total += wt
    floor = math.log(0.05 / total)
    logp = {k: math.log(v / total) for k, v in tri.items()}
    return logp, floor


def score_tokens(tokens: list[str], mapping: dict[str, str], logp: dict[str, float], floor: float) -> float:
    s = 0.0
    n = 0
    for w in tokens:
        pw = '^' + ''.join(mapping.get(ch, ch).lower() for ch in w) + '$'
        for i in range(len(pw) - 2):
            s += logp.get(pw[i:i + 3], floor)
            n += 1
    return s / n


def main() -> int:
    print('=== 1. Frozen Artifact SHA-256 Check ===')
    for fname, expected in EXPECTED_SHA256.items():
        raw = (HERE / 'verification' / fname).read_bytes()
        got = hashlib.sha256(raw).hexdigest()
        status = 'OK' if got == expected else 'MISMATCH'
        print(f'  {fname}: {got} [{status}]')
        if got != expected:
            return 1

    print('\n=== 2. Blind Held-Out Control Test on f. 59v (200 Random Keys) ===')
    logp, floor = build_trigram_model()
    kmap = load_tsv_key(HERE / 'verification' / 'key_from_98_100.tsv')
    t59 = (HERE / 'verification' / 'transcription_59v_frozen.txt').read_text(encoding='utf-8')
    tokens59 = [w for l in t59.splitlines() if l.strip() and not l.startswith('#') for w in l.split()]

    real_score = score_tokens(tokens59, kmap, logp, floor)
    keys_list = list(kmap.keys())
    vals_list = list(kmap.values())
    rng = random.Random(20261222)
    rand_scores = []
    for _ in range(200):
        sh = list(vals_list)
        rng.shuffle(sh)
        rand_scores.append(score_tokens(tokens59, dict(zip(keys_list, sh)), logp, floor))

    mu = statistics.mean(rand_scores)
    sd = statistics.stdev(rand_scores)
    mx = max(rand_scores)
    wins = sum(real_score > r for r in rand_scores)
    z = (real_score - mu) / sd
    print(f'  tokens: {len(tokens59)} ({sum(len(w) for w in tokens59)} chars), key entries: {len(kmap)}')
    print(f'  Frozen key score (from 00098-00100): {real_score:.4f} per trigram')
    print(f'  Shuffled random keys (n=200): mean {mu:.4f}, SD {sd:.4f}, max {mx:.4f}')
    print(f'  z-score: {z:.2f}, beats {wins}/200 random keys')

    print('\n=== 3. Negative Control: Reciprocal Table on Scan 00096 (f. ~47v) ===')
    s96 = score_tokens(tokens59, TABLE_00096, logp, floor)
    print(f'  00096 table score on f. 59v: {s96:.4f} per trigram (z vs random: {(s96 - mu) / sd:.2f})')

    print('\n=== 4. Cross-Folio Spot Checks with Full key_extended.tsv ===')
    full_key = load_tsv_key(HERE / 'key_extended.tsv')
    samples = [
        ('00101 r72', 'b 76tp8p', 'a khrolo (index: aquae Caroli)'),
        ('00103 r81', '6p49fofo rpdcbyd26frko', 'hofmenen rostayscherin'),
        ('00104 r88', 'b2tkcp44ftp', 'a critoffero (Cristoffero)'),
        ('00117 ex', '9btsbtfc', 'margaret (under f. 58r alphabet)'),
    ]
    for lbl, ct, note in samples:
        pt = ' '.join(''.join(full_key.get(ch, ch) for ch in w) for w in ct.split())
        print(f'  {lbl:10s} {ct:26s} -> {pt:26s} ({note})')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
