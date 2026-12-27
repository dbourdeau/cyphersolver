# The sign "1u" read as "10": a correction for R8712, R8714 and R8715 (25 Dec 2026)

Credit: DECODE, the database of historical ciphers of the DECRYPT project, records R8712, R8714 and R8715
(https://de-crypt.org/decrypt-web/RecordsView/8712, /8714, /8715). British Library, Add MS 20443 (papers of
Cardinal F. A. Gualterio). Héder, M. and Megyesi, B. (2022), "The DECODE Database of Historical Ciphers and Keys:
Version 2", HistoCrypt, https://doi.org/10.3384/ecp188397. No DECODE image is published or committed here.

The checks were done with AI tools (Claude). No person has checked each sign by hand.

## What we think is wrong

1. The writer has one sign for i, a small open two-bowl sign. The transcription labels it differently on different
   pages: `a`, `u`, `0`, `co` or `⟨cs⟩`.
2. The writer writes u/v as `1` followed by that same i-sign. The key has this composite twice: `1a` (u, from the
   ciphertext) and `1u` (u, from the clerk).
3. On pages where the i-sign is labelled `0`, "1 + i-sign" comes out as `10`, which is the code for a. On other
   pages the same thing happens wherever the open sign was taken for a round 0. On the images the two are easy to
   tell apart: the 0 of `10` is a closed round o, and the i-sign is open at the top with two bowls. Crops
   `R8714P4_z_C15b` and `R8712P4_z_C03` show both shapes in the same row.
4. This explains most of the 208 places where `key.tsv` notes that the clerk writes u or v over code 10 ("perhaps
   1a read as 10; not checked").
5. **17.10.** At every qu-place we looked at, the image has `17` + `1`(i-sign), not `17.10`. That is 13 places:
   R8714 T001 C02/C03 (across the line), C05, C08; R8714 T002 C02; R8712 T002 C01; R8712 T003 C04, C13, C14;
   R8715 T001 C04; R8715 T002 C01, C15; R8715 T003 C07. So "17.10 = qu" is really 17 = q followed by the u sign. That fits Brice
   Dudout's proposal of 24 Nov 2026 (`dudout/`). The key file still gives 17 = r and we did not change it; every figure below uses
   17 = r. Whether 17 is q at these places is a key question for the maintainers (see the NOTES addendum).

## What we changed

1. `emendations.tsv` lists 65 changes on 10 pages, 68 tokens in all. For each one it gives the page, the row, the
   group before and after, the word, the DECODE image and what the crop shows. Most are under a clerk's word that
   needs a u or v (venisse, supplico, procurare, successore, Fantuzzi, novità, aumentassero, questa ...).
   1. E1, 64 changes (67 tokens): "1 + i-sign" was read as `10`, `[10|…?]`, `19` or a bare i-sign. It is now
      written `1a`.
   2. Q: 9 of the E1 changes (6, 9, 12, 30, 44, 46, 47, 49, 62) are the 17 + u groups. The 17.1 at the end of
      R8714 T001 C02 runs on into C03, so change 4 is the u of a tenth qu-place.
   3. I, 1 change: R8714 T001 C09 `2.[10|co|0?]` is `2.co` (mi). It is the bare i-sign, with no 1 stroke.
2. A further 11 changes only make the labels match (class L, R8715 T002 and T003). The transcriber's own
   composite `1⟨cs⟩` is written `1a`. The sign is the same and the image was not re-read for these. Drop them if
   you prefer to keep the page labels.
3. We wrote the composite as `1a`, not `1u`, so that the unchanged ciphertext-only key decodes it to u. In `key.tsv`,
   `1u` is a clerk-derived value and shows as `·` on the dotted pages.
4. We changed no key value, and nothing outside the 1-plus-i-sign question. Other faults we saw are listed below,
   not applied.

## Figures (one decode of the frozen corrected rows, key unchanged, 17 = r)

Reference: one intended letter per code token, from the images and the clerk's interlinear words
(`reference.tsv`). We mark `#` and leave unscored: word codes, open codes, groups where the transcription and the
image do not line up, and duplicate rows. Units are code tokens. S = right letter, E = wrong letter, N = no
value. All shown tokens in the scored set have a value, so N = 0.

| Letter | Before S / E (S %) | After S / E (S %) |
|---|---|---|
| R8712 (Oct 1712) | 591 / 26 (95.8%) | 611 / 6 (99.0%) |
| R8714 (30 Oct 1712) | 596 / 39 (93.9%) | 624 / 11 (98.3%) |
| R8715 (Dec 1712) | 533 / 39 (93.2%) | 561 / 10 (98.2%) |
| All three | 1720 / 104 (94.3%) | 1796 / 27 (98.5%) |

1. Arithmetic: 1720 / 1824 = 94.30%; 1796 / 1823 = 98.52%. R8715 has one token fewer after the change: `1[.?]a`
   was two tokens and is now one.
2. For information only, not a figure of record: with 17 = q, the result after the change is 1805 / 1823 (99.0%).
3. Controls on the corrected rows: 5,000 key shuffles (the 21 ciphertext-only values permuted).
   1. Seed 20261112: maximum 36.4%, mean 5.5%; 0 of 5,000 reach 98.5%.
   2. Seed 7: maximum 41.9%, mean 5.6%; 0 of 5,000 reach 98.5%.
4. Shuffled ciphertext (code tokens permuted across the three letters, real key): maximum 9.5% at both seeds, and
   the real order ranks 1st of 5,001 at each.
5. A caveat that matters: we wrote the reference after looking at the corrected decode. So the absolute
   percentages lean towards the key. The before-and-after difference comes only from the changed tokens.
6. Our decoder (`gdecode.py`) is a re-implementation of the convention in `scripts/decode_four_pages.py`.
   1. It gives the same letters as `r8715.md` (613 tokens, 606 shown), and the same letters as `r8712.md` and
      `r8714.md` except in 4 rows.
   2. Its token counts for R8712 (643) and R8714 (734) differ slightly from the README (645, 731), because the
      original decode script is not in the folder.
   3. The record pages `r8712.md`, `r8714.md` and `r8715.md` would need the maintainers' decode re-run. We have not
      edited them.

## Other things seen on the images (not changed)

1. R8714 T001 C09-C10 and R8714 T003 C12-C13 are the same folded slip as R8715 T001 C05-C06 ("e però mi tengo
   pronto per fare un passo alla patria"). The slip lies over the foot of R8714's pages on the DECODE photographs.
   These rows are counted three times.
2. R8712 T002 C17-C29 are the starts of R8712 T003's rows, seen at the edge of the facing page.
3. R8715 T003: two cipher rows on the image are not in the transcription, one before C08 ("21.19.14.10.
   2.10.21.19.14.10. … 6.10. 11.10.14.14.1.") and one before C09 (after "fedele").
4. Single digits seen: R8714 T002 C04 `19.19.9…` is `19.1.9.9.21.14.14.1` (soggetto). C17 `[22|2.2?].10` is `7.7.10`
   (debba). C15 `[40|4.0?]` is `4` + i-sign (di). R8714 T003 C01 `14.7.19.14.1` is `14.1.19.14.1` (tosto).
   R8712 T003 C07 `23.` is `13.` (l'arrivo). R8715 T002 C15 `1 [2|7?]` is `17` (questa).

## Files

| File | What it holds |
|---|---|
| `../transcription/` (10 files) | the corrected rows of R8712 T001-T004, R8714 T001-T003 and R8715 T001-T003 (E1, Q, I and L) |
| `emendations.tsv` | the 65 image-based changes, with the image evidence |
| `changed_rows.tsv` | each changed row's code tokens before and after |
| `reference.tsv` | the scoring reference |
| `scores.json` | the figures and controls |
| `gdecode.py`, `score.py`, `apply_emendations.py` | the scripts |

The crops were made from the DECODE images and are kept privately. They are not committed: DECODE's images are for
research use only.

`score.py` was run on a private frozen copy and expects its file names (`key_unchanged.tsv`, `reference_v1.tsv`,
`transcription_corrected/`), so it does not run from this folder as it stands.

## Licence

Text and data notes CC BY 4.0; code MIT.
