#!/usr/bin/env python3
"""Blind ciphertext-only recovery of the 10-pair consonant involution from the Kokiznik alone.

Ignores Methodius's f. 762r key table and colophons completely: starts from random 10-pair
involutions over the 20 Cyrillic consonants and optimizes the Russian / Church Slavonic
character 3-gram score on K01-K80 + M01 (ff. 766r-771v) via simulated annealing + steepest-ascent
pair-swap refinement. Runs standalone using control.py's embedded counts, or accepts an optional
external UTF-8 corpus file path as argv[1].
"""
import math
import pathlib
import random
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import control as C  # noqa: E402


def true_pairs(key):
    return {tuple(sorted((c, key[c]))) for c in C.CONSONANTS}


def inv_to_key(base_key, pairs):
    k = dict(base_key)
    for a, b in pairs:
        k[a] = b
        k[b] = a
    return k


def solve(lm, lines, base_key, restarts=15, steps=3000, seed=1647):
    rng = random.Random(seed)
    # Pre-normalize lines once (vowels/jers and fita allograph ѳ -> ф folded; consonants untouched)
    norm_lines = [re.sub(r"[^а-я]+", "", C.norm_text(l)) for l in lines]
    norm_lines = [s for s in norm_lines if len(s) >= 3]
    cache = {}
    orig_logp = lm.logp

    def cached_logp(g):
        v = cache.get(g)
        if v is None:
            v = orig_logp(g)
            cache[g] = v
        return v

    def score_pairs(pairs):
        k = dict(base_key)
        for a, b in pairs:
            k[a] = b
            k[b] = a
        tot = 0.0
        cnt = 0
        for s in norm_lines:
            dec = "".join(k.get(c, c) for c in s)
            for i in range(len(dec) - 2):
                tot += cached_logp(dec[i:i+3])
                cnt += 1
        return tot / cnt

    best_global_sc = -1e9
    best_global_pairs = None

    for _r in range(restarts):
        arr = list(C.CONSONANTS)
        rng.shuffle(arr)
        pairs = [[arr[i], arr[i + 1]] for i in range(0, len(arr), 2)]
        cur_sc = score_pairs(pairs)

        for step in range(steps):
            t = 0.08 * ((0.001 / 0.08) ** (step / steps))
            i, j = rng.sample(range(10), 2)
            si = rng.randrange(2)
            sj = rng.randrange(2)
            pairs[i][si], pairs[j][sj] = pairs[j][sj], pairs[i][si]
            new_sc = score_pairs(pairs)
            diff = new_sc - cur_sc
            if diff >= 0 or rng.random() < math.exp(diff / t):
                cur_sc = new_sc
            else:
                pairs[i][si], pairs[j][sj] = pairs[j][sj], pairs[i][si]

        # Deterministic 2-opt steepest ascent polish
        improved = True
        while improved:
            improved = False
            best_move = None
            best_sc = cur_sc
            for i in range(10):
                for j in range(i + 1, 10):
                    for si in (0, 1):
                        for sj in (0, 1):
                            pairs[i][si], pairs[j][sj] = pairs[j][sj], pairs[i][si]
                            sc = score_pairs(pairs)
                            if sc > best_sc + 1e-9:
                                best_sc = sc
                                best_move = (i, j, si, sj)
                            pairs[i][si], pairs[j][sj] = pairs[j][sj], pairs[i][si]
            if best_move:
                i, j, si, sj = best_move
                pairs[i][si], pairs[j][sj] = pairs[j][sj], pairs[i][si]
                cur_sc = best_sc
                improved = True

        if cur_sc > best_global_sc:
            best_global_sc = cur_sc
            best_global_pairs = [tuple(sorted(p)) for p in pairs]

    return best_global_sc, set(best_global_pairs)


def main():
    check_mode = "--check" in sys.argv[1:]
    pos_args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if pos_args:
        corpus_path = pathlib.Path(pos_args[0])
        lm = C.CharLM(corpus_path.read_text(encoding="utf-8"))
    else:
        lm = C.CharLM(None)
    key = C.load_key()
    kok_lines = C.load_doc_cipher("kokiznik_f766r_771v")
    gt = true_pairs(key)
    gt_sc = lm.score_lines(kok_lines, key)

    best_sc, rec = solve(lm, kok_lines, key)
    matched = sorted(gt & rec)
    missed = sorted(gt - rec)
    extra = sorted(rec - gt)

    rec_key = inv_to_key(key, rec)
    tot_c = ok_c = 0
    for line in kok_lines:
        for ch in line:
            ch_n = C.NORM.get(ch, ch)
            if ch_n in C.CONSONANTS:
                tot_c += 1
                if rec_key[ch_n] == key[ch_n]:
                    ok_c += 1

    print("Blind ciphertext-only involution recovery on Kokiznik K01-K80 + M01 (no f. 762r key table):")
    print(f"  Ground-truth key score: {gt_sc:.4f} nats/char")
    print(f"  Recovered key score:    {best_sc:.4f} nats/char")
    print(f"  Exact pairs recovered:  {len(matched)}/10 -> {', '.join(a+'<->'+b for a,b in matched)}")
    if missed:
        print(f"  Missed pairs:           {', '.join(a+'<->'+b for a,b in missed)}")
        print(f"  Substituted pairs:      {', '.join(a+'<->'+b for a,b in extra)}")
    print(f"  Consonant occurrences exact: {ok_c}/{tot_c} ({100.0*ok_c/tot_c:.1f}%)")
    if check_mode and (len(matched) != 10 or ok_c != tot_c):
        sys.exit(1)


if __name__ == "__main__":
    main()
