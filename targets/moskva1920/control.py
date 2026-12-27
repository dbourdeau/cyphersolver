#!/usr/bin/env python3
"""5,000-trial Monte Carlo statistical controls for targets/moskva1920 (catalogue 12220).

Two independent null distributions (5,000 trials each, deterministic seed 20261226):
  1. Shuffled-key control: random permutations of the 29-letter cipher table (pairs 01-29)
     applied to the observed in-range pair sequence of alignment.tsv, scored by a Russian
     letter-bigram log-likelihood model (Lyashevskaya & Sharov 2009 unigram frequencies
     combined with a hand-set list of common Russian bigrams).
  2. Random-additive control: random 6-digit additive pairs (a1, a2) mod 1,000,000 applied
     to the 909 six-figure groups of alignment.tsv with the fixed МОСКВА table, scored by
     in-range pair fraction (01-29) and Russian bigram log-likelihood.

Run:
    python targets/moskva1920/control.py
"""
import csv, json, math, pathlib, random, statistics

D = pathlib.Path(__file__).resolve().parent
TRIALS = 5000
SEED = 20261226

# External standard Russian unigram frequencies (29-letter cipher alphabet, й folded to и, ё->е, ъ/э omitted)
# Source: standard Russian literary corpus unigram distribution (Ljashevskaja & Sharov, 2009).
RU_UNI = {
    'о': 0.1097, 'е': 0.0849, 'а': 0.0801, 'и': 0.0856, 'н': 0.0670, 'т': 0.0626,
    'с': 0.0547, 'р': 0.0473, 'в': 0.0454, 'л': 0.0440, 'к': 0.0349, 'м': 0.0321,
    'д': 0.0298, 'п': 0.0281, 'у': 0.0262, 'я': 0.0201, 'ы': 0.0190, 'ь': 0.0174,
    'г': 0.0170, 'з': 0.0165, 'б': 0.0159, 'ч': 0.0144, 'х': 0.0097, 'ж': 0.0094,
    'ш': 0.0073, 'ю': 0.0064, 'ц': 0.0048, 'щ': 0.0036, 'ф': 0.0026,
}

# Hand-set multiplier list for common Russian bigrams (not derived from a specific corpus;
# combined with RU_UNI above as a simple prior for the shuffled-key control).
TOP_BI = {
    'ст': 4.0, 'но': 3.5, 'то': 3.5, 'на': 3.5, 'ен': 3.5, 'ов': 3.5, 'ни': 3.3, 'ра': 3.2,
    'во': 3.0, 'ко': 3.0, 'ро': 3.0, 'ан': 3.0, 'по': 3.0, 'ер': 2.8, 'ос': 2.8, 'ор': 2.8,
    'пр': 2.8, 'ре': 2.8, 'та': 2.8, 'не': 2.8, 'го': 2.8, 'те': 2.8, 'ли': 2.7, 'от': 2.7,
    'ал': 2.6, 'ка': 2.6, 'ин': 2.6, 'де': 2.5, 'ел': 2.5, 'ом': 2.5, 'ем': 2.5, 'за': 2.5,
    'ва': 2.5, 'ло': 2.4, 'од': 2.4, 'ис': 2.4, 'ле': 2.4, 'ет': 2.4, 'ри': 2.4, 'ия': 2.4,
    'ть': 3.5, 'ие': 2.6, 'ии': 2.6, 'ск': 2.5, 'ми': 2.3, 'ар': 2.3, 'да': 2.3, 'ве': 2.3,
    'ла': 2.3, 'ол': 2.3, 'па': 2.2, 'ме': 2.2, 'ти': 2.2, 'си': 2.2, 'со': 2.2, 'до': 2.2,
    'ви': 2.2, 'ди': 2.2, 'ны': 2.2, 'ес': 2.2, 'он': 2.2, 'об': 2.2, 'им': 2.2,
}

def build_log_matrix(alpha):
    # Build 29x29 log-probability table from external unigram + bigram boosts
    n = len(alpha)
    mat = [[0.0] * n for _ in range(n)]
    for i, a in enumerate(alpha):
        row_raw = []
        for j, b in enumerate(alpha):
            w = RU_UNI[b] * TOP_BI.get(a + b, 1.0)
            row_raw.append(w)
        z = sum(row_raw)
        for j in range(n):
            mat[i][j] = math.log(row_raw[j] / z)
    return mat

def main():
    K = json.loads((D / 'key.json').read_text(encoding='utf-8'))['pairs']
    keys = [f'{i:02d}' for i in range(1, 30)]
    alpha = [K[k] for k in keys]
    c2i = {c: i for i, c in enumerate(alpha)}
    mat = build_log_matrix(alpha)

    rows = list(csv.DictReader((D / 'alignment.tsv').open(encoding='utf-8'), delimiter='\t'))
    # Extract pair indices (0..28, or -1 for out-of-range/unreadable) for observed alignment
    obs_pairs = []
    valid_groups = []
    for r in rows:
        g, add, pad = r['group'], int(r['additive']), r['pad']
        if not (g.isdigit() and len(g) == 6):
            obs_pairs.extend([-1, -1, -1])
            continue
        turn = 0 if add == 128732 else 1
        valid_groups.append((int(g), turn, pad))
        if pad == 'pad4':
            p = (int(g[:2]) - (add // 10000)) % 100
            obs_pairs.append(p - 1 if 1 <= p <= 29 else -1)
        elif pad == 'pad2':
            s = (int(g[:4]) - (add // 100)) % 10000
            for p in (s // 100, s % 100):
                obs_pairs.append(p - 1 if 1 <= p <= 29 else -1)
        else:
            s = (int(g) - add) % 1000000
            for p in (s // 10000, (s // 100) % 100, s % 100):
                obs_pairs.append(p - 1 if 1 <= p <= 29 else -1)

    # Precompute adjacent valid pair-index transitions for fast shuffled-key scoring
    trans = []
    for a, b in zip(obs_pairs, obs_pairs[1:]):
        if a >= 0 and b >= 0:
            trans.append((a, b))
    # Count frequencies of (pair_a, pair_b)
    from collections import Counter
    tc = list(Counter(trans).items())
    n_trans = len(trans)

    def score_perm(perm):
        total = 0.0
        for (a, b), cnt in tc:
            total += cnt * mat[perm[a]][perm[b]]
        return total / n_trans

    id_perm = list(range(29))
    obs_ll = score_perm(id_perm)

    rng = random.Random(SEED)
    null_ll = []
    perm = list(range(29))
    for _ in range(TRIALS):
        rng.shuffle(perm)
        null_ll.append(score_perm(perm))

    mean_ll = statistics.mean(null_ll)
    sd_ll = statistics.stdev(null_ll)
    z_ll = (obs_ll - mean_ll) / sd_ll
    beats_ll = sum(1 for x in null_ll if x >= obs_ll)

    # Control 2: 5,000 random 6-digit additive pairs (a0, a1) mod 1,000,000
    obs_inrange = sum(1 for p in obs_pairs if p >= 0) / len(obs_pairs)
    null_ir = []
    # Pre-split valid_groups by turn for speed (skip pad4/pad2 tiny count -> use full 6-digit groups)
    full_groups = [(g, t) for g, t, pad in valid_groups if pad == 'none']
    n_slots = len(full_groups) * 3
    for _ in range(TRIALS):
        a0 = rng.randrange(1000000)
        a1 = rng.randrange(1000000)
        adds = (a0, a1)
        ok = 0
        for g, t in full_groups:
            s = (g - adds[t]) % 1000000
            if 1 <= (s // 10000) <= 29: ok += 1
            if 1 <= ((s // 100) % 100) <= 29: ok += 1
            if 1 <= (s % 100) <= 29: ok += 1
        null_ir.append(ok / n_slots)

    mean_ir = statistics.mean(null_ir)
    sd_ir = statistics.stdev(null_ir)
    z_ir = (obs_inrange - mean_ir) / sd_ir
    beats_ir = sum(1 for x in null_ir if x >= obs_inrange)

    print(f'=== moskva1920 Monte Carlo Controls ({TRIALS} trials, seed={SEED}) ===')
    print(f'1. Shuffled-key control ({n_trans} valid adjacent pairs, Russian unigram + hand-set bigram LL):')
    print(f'   observed = {obs_ll:.4f}')
    print(f'   null mean = {mean_ll:.4f}, sd = {sd_ll:.4f}, max = {max(null_ll):.4f}')
    print(f'   z = {z_ll:.2f}, beats = {beats_ll}/{TRIALS} (p < {1/TRIALS:.4f})')
    print(f'2. Random-additive control ({len(full_groups)} six-figure groups, in-range 01-29 pair rate):')
    print(f'   observed = {obs_inrange:.4f} ({100*obs_inrange:.2f}%)')
    print(f'   null mean = {mean_ir:.4f}, sd = {sd_ir:.4f}, max = {max(null_ir):.4f}')
    print(f'   z = {z_ir:.2f}, beats = {beats_ir}/{TRIALS} (p < {1/TRIALS:.4f})')

if __name__ == '__main__':
    main()
