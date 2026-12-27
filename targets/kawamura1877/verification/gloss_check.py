#!/usr/bin/env python3
"""AFTER THE FACT (written once the registered score had missed its bar and the clear copy had been seen).
Held-out telegram C09081891200: does each grid group give the syllable of the period clear copy (訳文, frame 0525)?
Usage: python3 -I -B gloss_check.py HELDOUT_TRANSCRIPTION"""
import importlib.util, pathlib, random, sys

sp = importlib.util.spec_from_file_location("grid", pathlib.Path(__file__).with_name("grid.py"))
G = importlib.util.module_from_spec(sp); sp.loader.exec_module(G)
# 肥後海ヨリ兵ヲ揚ケ背部ヲ撞ク事ハ ... 兵数 : the syllables standing where the sheet has groups
CLEAR = list("ヒゴカイヘイハイブツクヘイ")
# small kana beside the groups on the coded sheet, from the blind copy (made without the rule)
SMALL = list("ヒゴカイヘイハイブツハヘイ")
g = [v for k, v in G.tokens("".join(G.sections(sys.argv[1]).values())) if k == "g"]
assert len(g) == len(CLEAR) == len(SMALL)
hit = lambda seq, ref: sum(seq[v] == r for v, r in zip(g, ref))
rng = random.Random(1877)
for name, ref in (("clear copy", CLEAR), ("small kana, blind copy", SMALL)):
    rot = max(hit(G.SEQ[r:] + G.SEQ[:r], ref) for r in range(1, 90))
    null = []
    for _ in range(5000):
        p = G.SEQ[:]; rng.shuffle(p); null.append(hit(p, ref))
    h = hit(G.SEQ, ref)
    print(f"{name}: {h}/{len(g)} groups; best other rotation {rot}; best of 5,000 permutations {max(null)}; p = {(sum(x >= h for x in null) + 1) / 5001:.4f}")
print("different cells tested:", len(set(g)))
