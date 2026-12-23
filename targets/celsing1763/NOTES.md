# Gustaf Celsing (Constantinople) to Stockholm, 1763: an unspaced four-digit code with one-digit nulls, glossed in Stockholm (Riksarkivet R0003897)

Status: read (every page worked carries the contemporary Stockholm interlinear decipherment; the 420/438-code key rebuilt from 22 glossed pages passed two frozen blind holdouts on N:o 3 and bare Duplicat 0041L)

Stockholm, Riksarkivet, *Diplomatica Turcica*, Kommissionssekreteraren (from 1747 resident, from 1750 envoy) Gustaf
Celsing, SE/RA/2119/2119.1/I/11/43 (1763), image series R0003897, 217 images (manifest
`https://lbiiif.riksarkivet.se/arkis!R0003897/manifest`). Celsing's despatches of 1763 from Constantinople to the
President of the Chancery and the Chancery College, in Swedish and French. No images are published here; link the
Riksarkivet viewer.

| page (image) | role in his split | digits | codes (his rule) | nulls |
|---|---|---|---|---|
| 00009 left | training | 1,023 | 247 | 35 |
| 00009 right | training | 1,027 | 249 | 31 |
| 00183 | training | 805 | 195 | 25 |
| 00186 | training | 715 | 171 | 31 |
| 00177 (dated 17 Dec 1763 in pencil) | held-out, Swedish | 708 | 170 | 28 |
| 00189 (Apostille, 17 Dec 1763) | held-out, Swedish | 620 | 139 | 64 |
| 00190 | held-out, French | 904 | 212 | 56 |
| total | | 5,802 | 1,383 (435 distinct) | 270 |

Digits and codes counted by `replay/replay_celsing.py`; codes measured with `docs/_check_profile.py --measure --digits`
on `transcription_segmented.txt` (1,383 tokens, 435 distinct).

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1314, 5 Dec 2026**, with the Zenodo deposit
10.5281/zenodo.24869538 (CC BY 4.0), "An Unsegmented Self-Synchronizing Four-Digit Nomenclator from Constantinople
(1763): Breaking Gustaf Celsing's Cipher". The data files are in `research/kvant_zenodo_2026-12-05/celsing1763/` (corpus
D of seven pages, `nyckel.tsv`, the locked plan, `resultat.json`; SHA-256 list there). His PDF report and his script
`celsing_1763.py` were downloaded from Zenodo on 11 Dec 2026 to read the segmentation rule and the scoring (both match
the SHA-256 list); the script was not run and neither file is kept here. The target folder was made on 11 Dec 2026
(maintainer replay of the issue #1314 deposits) from an own replay of his files.

## What the contributor reports (his figures)

- The cipher rows are unspaced digit strings (61-87 digits a row), each with an interlinear decipherment written in
  Stockholm above it; many despatches also exist as an unglossed *Duplicat*. He reports that every unglossed Duplicat in
  R0003897 is a copy of a glossed original in the same volume.
- From the digits alone (lag-4 and lag-8 autocorrelation, the digits that follow 0): a 1 or a 2 opens a four-digit code
  1000-2999; any other digit (0, 3-9) met at a code boundary is a one-digit null, including runs at the start and end of
  a letter (`495370450` at the head of 00189). A fixed two-digit code is ruled out.
- Key trained on 00009 left and right, 00183 and 00186 by alignment with the glosses ("Pin-and-Shrink" and a banded DP):
  261 codes kept, 78.3% of training codes fit. Held out: 00177 SM 0.7197 (20 shuffled keys: mean 0.185, max 0.298),
  00189 SM 0.6724, both together 0.6986 (just under his 0.70 bar); French 00190 SM 0.3151 at 44.3% coverage, which he
  takes as evidence that one table serves both languages. A blind one-letter homophonic solve (sv17, his `chiffer.domare`)
  fails (z = +0.77). Two readers agreed on 5,800 of 5,802 digits.
- Priority: no hit in DECODE or in this repository (his check of 5 Dec 2026). No key table in R0003897.

## Own replay (11 Dec 2026, `replay/replay_celsing.py`, output `replay/replay.out`)

- **His numbers reproduce.** His segmentation rule and key on his corpus give his held-out figures to four places:
  00177 SM 0.7197, 00189 0.6724, 00190 0.3151 (CT rows joined; the start offset 0-2 does not change 00177; segmenting
  row by row instead gives 0.703, since codes run across row ends).
- **The clear copy he used is the interlinear gloss on the same page**, the contemporary Stockholm decipherment; there is
  no separate clear copy. His facit for a page is the gloss rows of that page.
- **The gloss rows run ahead of the digit rows.** On 00176 the last gloss line, "af gifwit att berömligit proof, hwilket
  som han", stands over nothing but the catchword `6913011`, the first digits of 00177; on 00009 left the row typed as
  clear in his corpus ("Icke dess mindre gifwer den härwarande") is the gloss of the first codes of the next row (1265 =
  *icke* in his key). His 00177 facit starts at "och", so the first eight or so codes of 00177 (1301 1514 2841 2750 1400
  2266 2465 2163, decoded *f o h ä l st ? han*) have their gloss on 00176. Putting that line in front of the facit gives
  SM 0.6984: the key does not read those codes better, and the 0.7197 does not depend on the omission.
- **Code by code (00177, held out):** of 170 codes, 101 have a key value lying wholly inside a matching block of the
  alignment with the gloss, 15 partly, 15 outside, and 39 have no key value; 258 of the 403 gloss letters are matched.
  The 101 is an upper bound on codes decoded right (a short value can match by chance). On 00189: 82 / 11 / 10 / 36 of
  139. On the training pages 141-195 codes a page fall wholly inside matches (78-82%).
- **The key is a noisy alignment, not a code table.** Values that absorbed neighbours sit beside plausible ones:
  1029 *örnyadef*, 1107 *eenvoyen*, 1264 *efterhä*, 2134 *preussis*, 2843 *stnämde*; in 00177 row 8 the decode reads
  *preussisk eenvoyen envoye ns* for "Preussiske Envoyéns", one of 1107 and 2049 being wrong. The per-code values need a
  rebuild before any unglossed page could be read with them.
- **Transcription spot-check** (images at 1,400-1,600 px): 00177 rows 1 and 2 and 00189 rows 2 and 3 agree with corpus D
  digit for digit; 00176 viewed for the gloss carry-over.

## Key rebuild of 13 Dec 2026 (PR #2197, Viktor Kvant)

- **New key.** `key_celsing_1763.tsv`: 420 entries (404 value codes and 16 four-digit nulls, e.g. 1514, 1457), rebuilt by
  EM alignment over 22 glossed training pages (5,102 codes; the contributor states that images 0016-0018 were excluded).
  It replaces the 261-code key above (`research/kvant_zenodo_2026-12-05/.../nyckel.tsv`), whose noisy values (1029, 1107,
  1264, 2049, 2843) it corrects. The EM rebuild is not reproducible from the repository (the 22 training transcriptions
  are not shipped); the per-code witnesses column lets one spot-check codes. `verification/key_v1.tsv` is the frozen copy
  and has the same 420 codes.
- **Frozen holdout** (RFC 3161 stamp 17:55:56 GMT, measured 17:56:09): Dispatch N:o 3 (images 0016-0018, 566 codes, two
  AI readers agree on 2,317 of 2,318 digits), reference the Stockholm interlinear gloss of that page, metric char, bar
  0.80: score 0.8571, best of 200 shuffled controls 0.2708, z 17.42, coverage 0.9187 (520 of 566), 446 of 495 value codes
  wholly in matching blocks. `verify_replay_v2.py` reproduces these figures here.
- **What it shows and does not show.** The key table works on a page it was not trained on. N:o 3 carries a
  contemporary decipherment, so the test reads nothing new (class "not read" until 23 Dec 2026; since then "read from existing decipherment", on the period text). The exclusion of 0016-0018 from training and the isolation of the two readers rest on the contributor's
  account; the stamp fixes the key file only. No human compared the digits with the scan.
- **Duplicats.** The contributor audited all 217 images by 24-up contact sheets and reports 21 unglossed Duplicats, each
  a copy of a glossed original. Checked here for N:o 3 only: 0016 is the cover of "N:o 3" and 0019 is "Dupl. N:o 3" with the
  same address lines. A contact sheet confirms layout and heading, not code-for-code identity, so the gap stays listed.
- The earlier results (SM 0.7197 on 00177 with the 261-code key, the code-level count above) are kept as history.

## Second held-out page, a bare Duplicat (13 Dec 2026)

Contributed by William L. L. Williams V (GitHub willwilliams111), with Google Gemini; checked with Claude.

- **Page.** R0003897_00041 left (0041L): a bare page, no gloss, 13 rows, 232 four-digit codes and 28 one-digit nulls
  (`blind_bare_0041L.txt`, `verification/holdout_bare_0041L.txt`). Its original is 0038L, glossed in Stockholm; the gloss
  of the shared 210-code span is `verification/holdout_reference_0038L.txt`.
- **The frozen v1 key (Kvant's, RFC 3161 stamp of 13 Dec 2026, before this work) on this page:** coverage 0.862 of the
  210 codes, SequenceMatcher 0.870 against the 0038L gloss (Swedish letters 0.868), best of 200 shuffled controls
  0.288, z +16.7; bar 0.80 (the bar of PROTOCOL_v1). **This is a second held-out pass of the v1 key on a page it was not
  built from.** Like N:o 3, the page has a glossed twin, so it reads nothing new.
- **key v2** (`key_celsing_1763_v2.tsv` = `verification/key_v2.tsv`, 438 entries): v1 plus 18 codes seen at least twice
  on three further glossed pages (0005L, 0023L, 0117L; `training_new_pages_v2.txt`) and four boundary corrections (1036,
  1083, 1521, 2134). On 0041L: coverage 0.891, SM 0.879, controls best 0.277, z +18.0. Its freeze
  (`verification/MANIFEST_v2.sha256`, PROTOCOL_v2 "frozen 03:21:40Z") is the contributor's record only, with no
  timestamp token, so the v1 figure above is the one that rests on a stamp.
- **Reproduce:** `python3 targets/celsing1763/verify_replay_v3.py` (checks the v2 manifest, then prints both keys'
  figures; output reproduced here).
- **Checked on the images here** (IIIF at 3000 px): 0041L rows 1-3 and 9-12, digit for digit as transcribed; 0038L
  gloss lines 1-4 as in the reference file, and its first digit rows continue the same code stream as 0041L row 1
  (code for code over the part compared). The rest of 0041L and the other twin pairs were not checked here.
- **Twins.** The contributor sampled three Duplicat/original pairs at 2,800-3,200 px (0005L/0007L, 0023L/0025L,
  0038L/0041L): the same code stream, differing in line breaks, a few one-digit nulls, one copyist slip and three
  homophone swaps. Checked here for 0038L/0041L only.
- **Siblings.** Turcica I/11/44-45 (R0003898, R0003899): the manifests, info.json and images return HTTP 400 (contributor,
  13 Dec 2026); not digitised in open IIIF.

## Prose readings and English translations (22 Dec 2026)

Compiled clean prose readings and full English translations for all worked pages while keeping every frozen verification file under `verification/` untouched:

- `reading_seven_pages.md` & `translation_seven_pages_en.md`: all 7 pages of `despatches_1763_seven_pages` (`00009L`, `00009R`, `00177`, `00183`, `00186`, `00189`, and French `00190`; 613/613 words from the contemporary Stockholm interlinear glosses in `replay/decryption.txt`).
- `reading_0016_0017.md` & `translation_0016_0017_en.md`: Dispatch N:o 3 (`0016-0017R`; 260 words total: 252 words from the contemporary gloss `verification/holdout_reference_0016_0017.txt` plus 8 words that this file leaves out, *Wienska Hofwet framdeles kan åstundas och begäras, eller*. Corrected 23 Dec 2026: the clerk did not skip them. They stand at the top of `0017R` on the scan and in both blind readers' files, and belong to the last two digit rows of `0017L`; the frozen decode has them too), plus bare Duplicat `0041L` / glossed twin `0038L` (94 words). Total across all worked pages: 967 words (`613 + 260 + 94`; corrected at the write-up, 23 Dec 2026: the earlier 630 and 984 counted words cut at a line end twice).
- `first_break` stays `false` because contemporary Stockholm interlinear decipherments exist for every page worked; `reading_review` is omitted for maintainer review.

## Prior art and overlap

- This repository: no target, catalogue entry or lead for R0003897 or SE/RA/2119/2119.1/I/11/43. The `hopken1739`
  NOTES mention Celsing only to say that issue #208 concerns him and not R0003582. The catalogue entry naming Celsing is
  no. 2242 (Constantinople legation papers of chargé d'affaires Carlson, 1736-46, SE/RA/2119/2119.1/I/9/29, R0003653):
  Celsing appears there only in its literature note (his 1745 posting); a different volume and a different decade. No
  overlap.
- Issue #208 (Brice Dudout, 2 Nov 2026): Riksarkivet lists Celsing's own papers (Biby, SE/RA/721512/II/II) with drafts
  to G. W. af Sillén 1755-57 and 1760-64 and to Ekeblad, 3 May 1763, "Med chiffernyckel" (with cipher key), and keys of
  1773-76 and 1779-82 (d'Ohsson); not digitised. The receiving side, Turcica I/11/43-45, he could not open then (the IIIF
  manifests returned 400; R0003897 opens now). `research/riksarkivet/README.md` lists the 721512 keys as "Keys only".
  A key of 1763 may survive there; it is not seen.
- DECODE, Tomokiyo, Lasry, and printed editions (searched 23 Dec 2026): web and index searches across DECODE (`de-crypt.org`), Satoshi Tomokiyo (`cryptiana.web.fc2.com`), George Lasry's published historical-cipher studies, and Swedish printed editions/catalogues for Gustaf Celsing's 1763 Constantinople despatches (*Diplomatica Turcica* `SE/RA/2119/2119.1/I/11/43`, `R0003897`) found no prior decipherment, key study, or printed edition of these 1763 cipher despatches (only general archival/biographical notices and this contributor's own Cyphersolver/Zenodo work).

## Remaining gaps

- partial key - blocker: workable; the 420-code key (13 Dec 2026) covers 520 of 566 codes on N:o 3; the 46 rare and
  proper-name codes are open, and the rest of the glossed pages of R0003897 (217 images) are not used; extend the table,
  then test on a page frozen beforehand
- the unglossed Duplicats and any bare cipher in R0003897 - blocker: workable; all 21 reported as copies of glossed
  originals; three pairs sampled code for code by the contributor (13 Dec 2026), 0038L/0041L checked here in part; no
  bare-only dispatch is known in R0003897, so a reading of new text needs a sibling volume
- the 1763 key "Med chiffernyckel" in Celsing's papers (SE/RA/721512/II/II) - blocker: needs-physical-access; not
  digitised per issue #208

## Escalation

- [ ] siblings: Turcica I/11/44-45 (Celsing 1764-66, R0003898-R0003899) return HTTP 400 (13 Dec 2026); not digitised in open IIIF.
- [x] clear-pages: the interlinear glosses are the clear text of every page worked (his alignment; replayed here).
- [ ] known-keys: the Celsing keys in SE/RA/721512 not digitised; not compared.
- [x] print: searched DECODE, Tomokiyo (cryptiana), Lasry publications, and Swedish printed editions/catalogues (23 Dec 2026); no prior edition or key study of Celsing's 1763 Constantinople cipher despatches found.
- [x] key-rebuild: done 13 Dec 2026 (contributor, 420 codes, frozen holdout on glossed N:o 3 passed its bar); not reproducible from the repository.
- [x] retry: the v1 key on the bare Duplicat 0041L (13 Dec 2026): SM 0.870 against its original's gloss, bar 0.80.

## Transcription doubts

- the two digits where his readers disagreed (00009 left and right; resolved by him at 6x zoom) - read: as in corpus D; checked: image (contributor, 6x zoom), decode (both are training pages, aligned with their gloss); not looked at again here
- 00177 rows 1-2, 00189 rows 2-3 - read: as in corpus D; checked: image (11 Dec 2026, 00177 rows 1-3 again on 23 Dec 2026), decode (key v2 gives the words of the gloss), agree digit for digit
- 0041L rows 1-3 and 9-12 - read: as in blind_bare_0041L.txt; checked: image (13 Dec 2026), decode (`verify_replay_v3.py`), agree digit for digit

The other rows were not checked here.

## Credits

Viktor Kvant (Precatio), with AI agents: transcription (two readers and adjudication), the segmentation rule, the key
from the glosses, the held-out tests and the blind control. William L. L. Williams V (willwilliams111), with Google
Gemini and Claude: the bare 0041L transcription and second held-out test, key v2, the twin sampling (13 Dec 2026). The replay, the code-level count, the note on the gloss rows
running ahead (00176 foot line, 00009 left) and the overlap check were made here (Claude, AI agent, for the maintainer,
11 Dec 2026).
