#!/usr/bin/env python3
"""Independent non-circular cryptanalytic key recovery for Matenadaran MS 9758 (f. 12b).

Starts ONLY from the 15 cipher letter values published in Mnatsakanyan 1974 (Figs. II & III)
plus plain 'և' and numeral 'Ա', leaving all 20 remaining cipher signs UNMAPPED.
Recovers the 20 remaining Armenian letter assignments automatically via simulated annealing
on an independent external Classical/Literary Armenian character 4-gram language model
(zero alchemical cribs, zero access to key.tsv values for the 20 unmapped signs).
"""
import collections
import math
import pathlib
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
from control import CharLM, load_cipher, load_key, decode_text, CORPUS_DEFAULT

# Strictly published in Mnatsakanyan 1974 Figs. II & III + plain և / Ա:
PUBLISHED_ANCHORS = {
    "s01": "ա",
    "s02": "բ",
    "s04a": "դ", "s04b": "դ", "s04c": "դ",
    "s05": "ե",
    "s10": "ի",
    "s14": "կ",
    "s21": "ն",
    "s23": "ո",
    "s25a": "պ", "s25b": "պ", "s25c": "պ",
    "s26": "ջ",
    "s28": "ս",
    "s30": "տ",
    "s31": "ր",
    "s32": "ց",
    "s33": "ւ",
    "s36": "և",
    "s37": "Ա",
}

# Remaining 22 Classical Armenian lowercase letters (excluding the 15 fixed letters + և)
REMAINING_ALPHABET = list("գզէըթժլխծհձղճմյշչռվփքօ")


def main():
    corpus_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else CORPUS_DEFAULT
    corpus_text = corpus_path.read_text(encoding="utf-8")
    lm = CharLM(corpus_text)
    lex = {w for w, c in collections.Counter(corpus_text.split()).items() if c >= 2 and len(w) >= 2}
    lines = load_cipher()
    gold_key = load_key()

    def obj(k):
        txt = decode_text(lines, k)
        hits = sum(len(w) for w in txt.split() if w in lex)
        return lm.score(txt) + 0.004 * hits

    # Collect all cipher signs occurring in cipher.txt that are NOT in PUBLISHED_ANCHORS
    counts = collections.Counter()
    for toks in lines:
        for t in toks:
            if t == "/" or (t.startswith("[") and t.endswith("]")):
                continue
            b = t.rstrip("^")
            if b != "?" and b not in PUBLISHED_ANCHORS:
                counts[b] += 1

    unknown_signs = sorted(counts.keys(), key=lambda s: -counts[s])
    print(f"Unknown cipher signs to recover automatically: {len(unknown_signs)} (total {sum(counts.values())} occurrences)")
    print("Top unknown signs by frequency:", [(s, counts[s]) for s in unknown_signs[:10]])

    # Simulated annealing with restarts over 1-to-1 assignments from unknown_signs -> REMAINING_ALPHABET
    rng = random.Random(2026)
    best_overall = (-1e9, None)

    for restart in range(12):
        pool = list(REMAINING_ALPHABET)
        rng.shuffle(pool)
        state = pool[:]
        k = dict(PUBLISHED_ANCHORS)
        for i, s in enumerate(unknown_signs):
            k[s] = state[i]
        cur_sc = obj(k)
        best_r = (cur_sc, state[:])

        steps = 2500
        for step in range(steps):
            T = 0.35 * ((0.002 / 0.35) ** (step / steps))
            i = rng.randrange(len(unknown_signs))
            j = rng.randrange(len(state))
            if i == j:
                continue
            state[i], state[j] = state[j], state[i]
            k[unknown_signs[i]] = state[i]
            if j < len(unknown_signs):
                k[unknown_signs[j]] = state[j]
            sc = obj(k)
            d = sc - cur_sc
            if d > 0 or rng.random() < math.exp(d / T):
                cur_sc = sc
                if sc > best_r[0]:
                    best_r = (sc, state[:])
            else:
                state[i], state[j] = state[j], state[i]
                k[unknown_signs[i]] = state[i]
                if j < len(unknown_signs):
                    k[unknown_signs[j]] = state[j]
        # Greedy hill-climb polish
        improved = True
        state = best_r[1][:]
        for i, s in enumerate(unknown_signs):
            k[s] = state[i]
        cur_sc = best_r[0]
        while improved:
            improved = False
            for i in range(len(unknown_signs)):
                for j in range(i + 1, len(state)):
                    state[i], state[j] = state[j], state[i]
                    k[unknown_signs[i]] = state[i]
                    if j < len(unknown_signs):
                        k[unknown_signs[j]] = state[j]
                    sc = obj(k)
                    if sc > cur_sc + 1e-9:
                        cur_sc = sc
                        improved = True
                    else:
                        state[i], state[j] = state[j], state[i]
                        k[unknown_signs[i]] = state[i]
                        if j < len(unknown_signs):
                            k[unknown_signs[j]] = state[j]
        if cur_sc > best_overall[0]:
            best_overall = (cur_sc, dict(zip(unknown_signs, state)))
        print(f"  restart {restart+1:2d}: obj = {cur_sc:.4f}")

    rec_score, rec_map = best_overall
    gold_score = obj(gold_key)
    print(f"\nBest blind SA objective (4-gram + external lexicon): {rec_score:.4f} (gold key.tsv: {gold_score:.4f})")

    exact_signs = 0
    exact_occ = 0
    tot_occ = sum(counts.values())
    print("\nSign  Freq  Auto-SA  Gold(key.tsv)  Match")
    for s in unknown_signs:
        ok = (rec_map[s] == gold_key[s])
        if ok:
            exact_signs += 1
            exact_occ += counts[s]
        print(f"{s:4s}  {counts[s]:4d}     {rec_map[s]}         {gold_key[s]}          {'YES' if ok else 'no'}")

    print(f"\nBlind ciphertext-only recovery of the 20 unmapped signs (zero cribs):")
    print(f"  Exact sign types: {exact_signs}/{len(unknown_signs)} ({100.0*exact_signs/len(unknown_signs):.1f}%)")
    print(f"  Exact token occurrences: {exact_occ}/{tot_occ} ({100.0*exact_occ/tot_occ:.1f}%)")


if __name__ == "__main__":
    main()
