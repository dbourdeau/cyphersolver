# Protocol A (written before opening any key file)
Known beforehand (from PR titles and the discussion of PR #2774, not from a table): alphabetical code, words above 400, syllables 100-395, "qqs" a grammatical suffix.
1. Key: targets/reyes1885/key_1885.tsv. Then, as separate declared tries, reyes1886 (clave1_1885, siblings), diaz1886 KEY_FROZEN, and the two local branches dudout/reyes1886-groups-2712 and dudout/cehm-1890-ruiz-2712.
2. Only a value printed in a table for that exact group counts as "from the key". A value inferred by alphabetical position is listed apart as proposed.
3. Test: the seven-group run of 3.411.1 and the pair 145.243 in 3.410.1. Score = mean log bigram probability of the letters (Spanish model from other texts). Witnesses: 200 keys with the syllable values permuted among the syllable groups. Pass if at most 2 of 200 witnesses score as high, AND the run makes a Spanish word or a place name.
4. If fewer than 5 of the 7 groups have a value: no test, reported as such.
