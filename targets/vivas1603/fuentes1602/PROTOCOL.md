# Protocol, BNE Mss/8695 no. 12 (Philip III to Fuentes, Valladolid, 8 October 1602), one held-out measure

Written 2026-12-23 13:24 UTC, before the author of the key opened either page of no. 12.

- **State of knowledge.** Letter no. 18 (Ventosilla, 19 October 1602) and its clear leaf were read first; the cipher was then recognised as the one of `targets/vivas1603` (Cp.39). An inventory of the volume gives the subject of no. 12 in two words ("Archduke Albert"). Two blind copyists (separate AI agents) have already copied the cipher and the clear leaf of no. 12; the author has only their hashes, below.
- **Key tested.** `key_before.tsv` (the 388 values of pull request #3297, head 4b9ca0d6, unchanged) plus `new_values_n18.txt` (values drawn from no. 18). On a conflict `key_before.tsv` wins. Nothing is changed after no. 12 is opened.
- **Cipher.** The author copies the cipher of no. 12, then compares with the blind copy. Differences are settled on the image only, before the clear is opened. The result is hashed.
- **Clear.** The blind copy is the reference: abbreviations expanded, struck words left out, interlinear words kept, [...] left out. Words that are already in clear in the cipher letter are left out of the reference.
- **Measure**, once: `score.py`. A caron and two dots over a group count as the same mark. PASS if coverage >= 0.70, similarity >= 0.60 and similarity >= best of 200 shuffled keys + 0.20 (the bars of `targets/vivas1603/PROTOCOL.md`). Otherwise FAIL.
- **Also reported, no bar:** the same run with `key_before.tsv` alone; and, for each code of status `proposed` that occurs, whether all its letters fall in place. A proposed code counts as right only if every occurrence does.
