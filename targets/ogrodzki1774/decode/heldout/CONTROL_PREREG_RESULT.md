# Result of the pre-registered word-level control (run once, 2026-12-03 14:44-14:45 UTC, after the spec was frozen 14:44:25Z)
Spec: prereg/CONTROL_PREREG.md (md5 ad593cddde407e3e6cd9af6902aceeb7). Output: decode/controls_prereg.json.
Real key coverage: 0.7447 (letters 317 + 960 = 1,277; lexicon 4,285 Deboli word forms).
A key shuffles (all codes): seed 20261112 mean 0.7044, max 0.7921, 414 >= real -> rank 415 of 5,001; seed 7 mean 0.7030, max 0.8087, 388 >= real -> rank 389.
B ciphertext shuffles: seed 20261112 max 0.6735, 0 >= real -> rank 1; seed 7 max 0.6735, 0 -> rank 1.
A2 (secondary, syllabary codes 6-388 only): seed 20261112 max 0.6507, rank 1; seed 7 max 0.6552, rank 1.
VERDICT under the pre-registered rule: FAIL (A is not rank 1 at either seed).
Why, as far as can be seen (post hoc, not a rescue): a full key shuffle puts whole nomenclator words (e.g. "Konfederacya", "Petersburg")
on the frequent syllable codes; those words are in the Deboli lexicon and lengthen the stream with fully covered letters. Coverage rewards
that, the same failure as scorers v1 and v2. The order-sensitive tests (B, A2, v3 junction scorer) all give rank 1. No re-run was made.
