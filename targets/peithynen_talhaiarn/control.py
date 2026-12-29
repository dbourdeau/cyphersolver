#!/usr/bin/env python3
"""Non-circular Welsh language-model control and blind monoalphabetic recovery test.

Scores the hybrid Coelbren y Beirdd decoding of peithynen_talhaiarn against 1,000
random permutations of the glyph-to-letter mapping using a disjoint 1840 Welsh prose model
(Taliesin Williams, Traethawd ar hynafiaeth ac awdurdodaeth Coelbren y Beirdd, 1840).
"""
from collections import defaultdict
import csv
import json
import math
from pathlib import Path
import random
import sys
import unicodedata

HERE = Path(__file__).resolve().parent


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def load_data(include_alphabet_face=False):
    model = json.loads((HERE / "welsh_model.json").read_text(encoding="utf-8"))
    key = {}
    with (HERE / "coelbren_hybrid.tsv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            key[r["glyph"]] = norm(r["value"])
    by_face = defaultdict(lambda: defaultdict(list))
    with (HERE / "transcription.tsv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            f = int(r["face_idx"])
            if not include_alphabet_face and f == 8:
                continue
            by_face[f][int(r["word_idx"])].append(r["glyph"])
    words = []
    for f in sorted(by_face):
        for wi in sorted(by_face[f]):
            words.append(by_face[f][wi])
    return model, key, words


def build_scorer(model):
    top_words = set(model["top_words"])
    tri = model["top_trigrams"]
    bi = model["top_bigrams"]
    total_tri = sum(tri.values()) + len(tri)
    total_bi = sum(bi.values()) + len(bi)
    tri_lp = {k: math.log((v + 0.5) / total_tri) for k, v in tri.items()}
    bi_lp = {k: math.log((v + 0.5) / total_bi) for k, v in bi.items()}
    tri_floor = math.log(0.2 / total_tri)
    bi_floor = math.log(0.2 / total_bi)

    def score(decoded_words):
        text = " ".join(decoded_words)
        s_tri = sum(tri_lp.get(text[i:i+3], tri_floor) for i in range(len(text) - 2)) / max(1, len(text) - 2)
        s_bi = sum(bi_lp.get(text[i:i+2], bi_floor) for i in range(len(text) - 1)) / max(1, len(text) - 1)
        w_hits = sum(1 for w in decoded_words if w in top_words)
        w_rate = w_hits / len(decoded_words)
        return s_tri + 0.5 * s_bi + 3.0 * w_rate, w_hits, s_tri

    return score


def run_eval(include_alphabet_face=False, do_derive=False):
    model, key, words = load_data(include_alphabet_face=include_alphabet_face)
    scorer = build_scorer(model)
    used_glyphs = sorted({g for w in words for g in w})
    true_vals = [key[g] for g in used_glyphs]

    def eval_map(mapping):
        dec = ["".join(mapping[g] for g in w) for w in words]
        return scorer(dec)

    true_score, true_whits, true_tri = eval_map(key)

    rng = random.Random(20261229)
    n_null = 1000
    null_scores = []
    null_whits = []
    for _ in range(n_null):
        perm = list(true_vals)
        rng.shuffle(perm)
        m = dict(zip(used_glyphs, perm))
        sc, wh, _ = eval_map(m)
        null_scores.append(sc)
        null_whits.append(wh)

    mean = sum(null_scores) / n_null
    std = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / n_null)
    z = (true_score - mean) / std if std > 0 else 0.0
    rank = 1 + sum(1 for x in null_scores if x >= true_score)
    scope = "all 8 faces (incl. S12 alphabet)" if include_alphabet_face else "7 Welsh text faces (S05-S11)"
    print(f"Target: peithynen_talhaiarn [{scope}] ({len(words)} words, {sum(len(w) for w in words)} glyphs, {len(used_glyphs)} distinct)")
    print(f"Disjoint Welsh model: {model['welsh_paragraphs']} paragraphs, {model['total_words']} words (1840 prose)")
    print(f"True Coelbren key:  score={true_score:.4f}  trigram={true_tri:.4f}  top250_word_hits={true_whits}/{len(words)} ({100*true_whits/len(words):.1f}%)")
    print(f"Shuffled null ({n_null}): mean={mean:.4f}  std={std:.4f}  max={max(null_scores):.4f}  max_word_hits={max(null_whits)}/{len(words)}")
    print(f"Rank: {rank}/{n_null + 1}  z={z:.2f}  p<{rank/(n_null+1):.4f}")

    if do_derive:
        best_sc = -1e9
        best_map = None
        for _ in range(25):
            perm = list(true_vals)
            rng.shuffle(perm)
            cur = dict(zip(used_glyphs, perm))
            cur_sc, _, _ = eval_map(cur)
            improved = True
            while improved:
                improved = False
                pairs = [(i, j) for i in range(len(used_glyphs)) for j in range(i + 1, len(used_glyphs))]
                rng.shuffle(pairs)
                for i, j in pairs:
                    gi, gj = used_glyphs[i], used_glyphs[j]
                    if cur[gi] == cur[gj]:
                        continue
                    cur[gi], cur[gj] = cur[gj], cur[gi]
                    sc, _, _ = eval_map(cur)
                    if sc > cur_sc + 1e-9:
                        cur_sc = sc
                        improved = True
                    else:
                        cur[gi], cur[gj] = cur[gj], cur[gi]
            if cur_sc > best_sc:
                best_sc = cur_sc
                best_map = dict(cur)
        exact_glyphs = sum(1 for g in used_glyphs if best_map[g] == key[g])
        exact_tokens = sum(1 for w in words for g in w if best_map[g] == key[g])
        tot_tokens = sum(len(w) for w in words)
        print(f"Blind ciphertext-only Welsh hill-climb (25 restarts, no key sheet): best_score={best_sc:.4f}")
        print(f"  Recovered {exact_glyphs}/{len(used_glyphs)} glyph types ({exact_tokens}/{tot_tokens} = {100*exact_tokens/tot_tokens:.1f}% of carved tokens) blind!")


def main():
    do_derive = "--derive" in sys.argv
    run_eval(include_alphabet_face=False, do_derive=do_derive)
    if "--all" in sys.argv:
        print()
        run_eval(include_alphabet_face=True, do_derive=do_derive)


if __name__ == "__main__":
    main()
