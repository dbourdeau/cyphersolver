# One code or two? The 1739 table tried on the letters of 1736 and 1738 (24 Dec 2026)

Brice Dudout, worked with Claude (Anthropic) agents. No image was opened; every input is a file of this repository or of PR #3553.

**Answer: one code.** A table built only from glosses of R0003582 (1739) reads 358 of 505 glossed words (70.9%) of the letters of
3 March 1736 and 12/23 February 1738 in R0003581 exactly. The key made from R0003581 itself (5 Dec) gives 317 (62.8%).

Viktor Kvant said on `hopken1739_2241` that the volumes share one first code and that the differences are splices and Swedish or French
glosses of one value. That was left open because his pooled key was partly circular. This is the comparison asked for there,
made with tables that do not share a source volume.

## Inputs and whose they are

- 1735-38: Viktor Kvant's key of 5 Dec (`contributor_kvant/nyckel_full.tsv`); KubaFracek's 101 values, blind transcription and reading of
  the chancery's gloss (PR #3553, `verification_kubafracek/`). **The scripts need the files of #3553 to run.**
- 1739: values shown by a gloss of R0003582 only, 277 codes: William L. L. Williams V (57), Prabal Gupta (140), WAINUT (80, as corrected
  on 2 Dec). Rows pooled from Kvant's key and values inferred from context were left out.

## Results (`compare_1739.py`, `compare_1739.out`)

`PROTOCOL.md` was written and hashed before the run (SHA-256 5840291ea05284f6f6bb1feaf3918e6f717d6c982e47b6ce9c1675fc60e15889, our own
record only). One run. Words and values are compared after folding accents, u/v/w, i/j/y, c/k/q, s/z and doubled letters.

| table on the 505 glossed words | groups valued | words exact |
|---|---|---|
| 1739 table alone | 1,108 of 1,192 (93.0%) | **358 (70.9%)** |
| its values permuted, 1,000 times | the same | mean 0.6, best 16 (3.2%) |
| key of 5 Dec | 1,074 (90.1%) | 317 (62.8%) |
| key of 5 Dec with the values of #3553 (made from these words, no test) | 1,191 (99.9%) | 437 (86.5%) |

| codes valued in both volumes | common | same | one inside the other | different |
|---|---|---|---|---|
| key of 5 Dec | 178 | 128 (71.9%) | 35 | 15 |
| with the values of #3553 | 218 | 178 (81.7%) | 27 | 13 |
| - the codes #3553 changed, before | 28 | 3 | 17 | 8 |
| - the same codes, after | 28 | 23 | 2 | 3 |
| - the codes #3553 added | 40 | 30 | 7 | 3 |

Both limits set in the protocol (50% of words and 30 points over the best permutation; 80% of common codes the same) are met. The second is met
narrowly, 81.7%.

- **The corrections of #3553 are supported from another volume**: of 28 changed codes that 1739 also has, 3 agreed before and 23 agree now.
  1684 *alliance*, 1615 *ss*, 1103 *tro* and 1545 *us* are among the values that agree. 1684 was already *alliance* in `hopken1739`.
- The earlier "58 of 122 the same" (round 13) compared the 1739 key of 3 Nov with the unsplit key of 5 Dec, by exact spelling.
- Some of the 13 "different" codes are not contradictions: 1532 *swerige / suede* and 1584 *tractat / traite* are one word in two languages.
- `codes.tsv` lists all 218 codes. Open, to be settled on images: 1057 *ppåderas / up*, 1069 *rapor / gni*, 1093 *nds / ns*, 1094 *va / e*,
  1096 *up / op*, 1229 *gon / gen*, 1388 *skapen / gy*, 1543 *f / i*, 1656 *fri / le*, 1662 *got / git*, 1695 *sy / fi*.
- Long values of the 5 Dec key that #3553 left alone and 1739 has shorter, among others: 1016 *d*, 1024 *ds*, 1057 *up*, 1360 *u*, 1388 *gy*, 1563 *gre*,
  1590 *a*, 1610 *stru*, 1618 *au*, 1670 *s*. These are proposals; no key file is changed.

Added after the result was seen (`after_the_fact.py`): without the Williams rows, that is with tables published before the key of 5 Dec, 304 of 505
words (60.2%) are exact.

## Limits

- The transcription and the gloss reading are one AI reader's (#3553); an error there counts against or for every table alike.
- 30 points and 80% are our own limits. Before writing them we knew the first lines of the tables and the value of 1684.
- Nothing here is a new reading: these pages were deciphered at the time.
- Whether `hopken1735`, `hopken1739` and image 37 of `hopken1739_2241` become one folder is the maintainer's decision. No outcome or
  `fraction_read` is changed.
