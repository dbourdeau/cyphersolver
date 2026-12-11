# Pre-registered control: word-level test (written and frozen BEFORE it is run)
Target: ZbPop 84, held-out pages s587L + s589L, decoded with the frozen Spa key v2 (md5 0447e2eb443540d0af384a95bd0d8dd7)
from the frozen transcriptions (tx/s587L.txt md5 38da00a9cfd49f05362722b57ccf4ab9, tx/s589L.txt md5 47463209b8e4c3f1f67fc8b2220993bc).
Context: three earlier scorers were run before this spec (v1 lexicon trigram, v2 Deboli whole-text trigram: both FAILED on key shuffles;
v3 Deboli junction trigram: passed, but chosen after seeing v1/v2). This spec is written to remove that forking-paths problem. It is run ONCE.

## Lexicon (fixed)
Source: ONLY the 12 Deboli 1789 Polish clear despatches, /home/claude/zablocki1780/cs/targets/deboli1789/clear/*.txt
(md5 of the md5 list = 736b7f098be6e44f701413345c86f0eb). Lines starting with '#' are dropped. Nothing from our decode or from the key is added.
Normalisation: lowercase; ł -> l; Unicode NFD, combining marks removed; keep a-z only; tokens = maximal runs of a-z.
Lexicon = set of distinct tokens of length >= 2.

## Decoded text (fixed)
Decoder logic of scripts/decode.py as frozen: value of each group from the key; subscript a-f cuts 1-6 letters from the end; a dash under the group
cuts 1 letter from the start; groups not in the key and numbers (#) are skipped. The decoded values are joined into ONE letter stream
per page side (no spaces), normalised as above. Both pages are scored together (stream = s587L stream + s589L stream, scored separately and summed).

## Metric (fixed)
Coverage = (number of letters covered by lexicon words) / (total letters), where the cover is the maximum-coverage segmentation of each stream
into lexicon words (length >= 2) and uncovered single letters (dynamic programming; ties irrelevant). Higher = more Polish.

## Nulls (fixed)
A. Key shuffles: the values of ALL key codes are permuted at random among the codes (the codes and the ciphertext stay); 5,000 shuffles.
B. Ciphertext shuffles: the real key, the order of the groups (with their subscripts and dashes) shuffled within the combined held-out text; 5,000 shuffles.
Seeds: 20261112 and 7 (Python random.Random(seed); A and B each start from a fresh generator with the seed).
Secondary (reported, not part of the pass rule): A2 = key shuffles restricted to the syllabary codes 6-388 (word codes keep their values).

## Pass rule (fixed)
PASS if the real key's coverage is strictly greater than every shuffle in A and in B at both seeds (rank 1 of 5,001 in all four runs).
Otherwise FAIL, reported with the rank. No re-run with a changed metric, lexicon or rule; any later variant is labelled post hoc.
