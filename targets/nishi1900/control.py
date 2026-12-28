"""Permutation control for targets/nishi1900 (Japanese Legation Code 1, Peking 1900).

IMPORTANT DISCLOSURE:
This is a fitted-key structural permutation control (NOT a blind test and NOT non-circular),
because the 423-entry codebook (Lasry & Dudout, The WWI Cipher Repository) was reconstructed
from 8 independent JACAR clear copies plus contextual readings of img 597 and img 604.
It tests the statistical strength of the one-part reverse-alphabetical codebook order
(codewords A->Z mapping to English meanings Z->A) on:
  (1) the distinct lexical codewords (>= 'calovist') occurring in img 597 and img 604, and
  (2) the full lexical section (>= 'calovist') of key.tsv.

Runs 5,000 fixed-seed random permutations of the English meanings and computes Kendall's tau
(negated so positive = reverse-alphabetical concordance), z-score, and empirical exceedances.
"""
import csv
import math
import pathlib
import random
import re

HERE = pathlib.Path(__file__).resolve().parent
N_PERM = 5000
SEED = 42


def norm_eng(s):
    s = re.sub(r'[^a-z ]', ' ', s.lower()).strip()
    return re.sub(r'\s+', ' ', s)


def kendall_reverse_score(vals):
    """Fraction of pairs (i < j) where vals[i] > vals[j], minus concordant pairs (tau_rev in [-1, 1])."""
    n = len(vals)
    rev = fwd = 0
    for i in range(n):
        vi = vals[i]
        for j in range(i + 1, n):
            vj = vals[j]
            if vi > vj:
                rev += 1
            elif vi < vj:
                fwd += 1
    tot = rev + fwd
    return (rev - fwd) / tot if tot else 0.0


def run_perm_test(label, pairs, n_perm=N_PERM, seed=SEED):
    # pairs sorted ascending by codeword
    pairs = sorted(pairs, key=lambda x: x[0])
    vals = [norm_eng(v) for _, v in pairs]
    obs = kendall_reverse_score(vals)
    rng = random.Random(seed)
    nulls = []
    beats = 0
    work = list(vals)
    for _ in range(n_perm):
        rng.shuffle(work)
        sc = kendall_reverse_score(work)
        nulls.append(sc)
        if sc >= obs:
            beats += 1
    mean = sum(nulls) / len(nulls)
    var = sum((x - mean) ** 2 for x in nulls) / len(nulls)
    sd = math.sqrt(var) if var > 0 else 1e-12
    z = (obs - mean) / sd
    print(f'[{label}] n={len(pairs)} lexical codewords')
    print(f'  observed reverse-alpha Kendall tau = {obs:.4f}')
    print(f'  null ({n_perm} permutations): mean={mean:.4f}, sd={sd:.4f}, max={max(nulls):.4f}')
    print(f'  z = {z:.2f}, beats = {beats}/{n_perm} (p < {1.0 / (n_perm + 1):.5f})')
    return obs, mean, sd, max(nulls), z, beats


def main():
    # Load canonical lexical entries (exclude the 2 documented transmission variants & a*-b* front section)
    lex = {}
    with open(HERE / 'key.tsv', encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            cw = row['codeword'].strip()
            val = row['value'].strip()
            note = row['note'].strip()
            if 'spelling variant' in note:
                continue
            if cw >= 'calovist':
                lex[cw] = val

    # Tokens appearing in img597 and img604 (mapping the 2 variants back to canonical for structural test)
    variants = {'exstrantem': 'exstantem', 'enstig': 'einstig'}
    target_cws = set()
    for doc_id in ('img597', 'img604'):
        for raw in (HERE / f'transcription_{doc_id}.txt').read_text(encoding='utf-8').splitlines():
            s = raw.strip()
            if not s or s.startswith('#'):
                continue
            for t in s.split():
                t = variants.get(t, t)
                if t in lex:
                    target_cws.add(t)

    print('=== nishi1900 Fitted-Key Reverse-Alphabetical Permutation Control (non-blind) ===')
    target_pairs = [(cw, lex[cw]) for cw in sorted(target_cws)]
    _, _, _, _, z_tgt, b_tgt = run_perm_test('Target telegrams (img597 + img604)', target_pairs)
    all_pairs = list(lex.items())
    _, _, _, _, z_all, b_all = run_perm_test('Full lexical codebook (key.tsv >= calovist)', all_pairs)

    assert z_tgt >= 4.0 and b_tgt == 0, f'Target control failed: z={z_tgt}, beats={b_tgt}'
    assert z_all >= 4.0 and b_all == 0, f'Full control failed: z={z_all}, beats={b_all}'
    print('PASS: both fitted-key permutation controls exceed z >= 4.0 with 0/5,000 beats.')


if __name__ == '__main__':
    main()
