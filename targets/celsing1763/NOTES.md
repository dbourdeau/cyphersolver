# Gustaf Celsing (Constantinople) to Stockholm, 1763: an unspaced four-digit code with one-digit nulls, glossed in Stockholm (Riksarkivet R0003897)

Status: in progress (the text of the pages worked is the contemporary interlinear decipherment; the contributor's
key of 261 codes, recovered from those glosses, replayed here: his figures reproduce, the key is partial)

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
- DECODE: needs a login; not searched here (his check: no hit). Tomokiyo (cryptiana) and Lasry: not searched. No
  edition of Celsing's despatches searched.

## Remaining gaps

- the 1,383 codes of the seven pages have a contemporary decipherment (the glosses); the key built from it is partial:
  39 of 170 held-out codes on 00177 and 36 of 139 on 00189 have no value, and some values carry neighbouring letters -
  blocker: workable; rebuild the table on all glossed pages of R0003897 (217 images, most not transcribed), with the
  gloss rows aligned to the right digit rows, then test on a page frozen beforehand
- the unglossed Duplicats and any bare cipher in R0003897: his claim that all are copies of glossed originals is not
  checked - blocker: workable; page the volume
- the 1763 key "Med chiffernyckel" in Celsing's papers (SE/RA/721512/II/II) - blocker: needs physical access (not
  digitised per issue #208)
- prior art: DECODE (login), Tomokiyo, Lasry, editions - blocker: not-attempted (DECODE needs a login)

## Escalation

- [ ] siblings: Turcica I/11/44-45 (Celsing 1764-66, R0003898-R0003899) not opened; the rest of R0003897 not paged.
- [x] clear-pages: the interlinear glosses are the clear text of every page worked (his alignment; replayed here).
- [ ] known-keys: the Celsing keys in SE/RA/721512 not digitised; not compared.
- [ ] print: not searched.
- [ ] key-rebuild: not done; the replay shows which values are alignment artefacts.
- [ ] retry: after a rebuild on more glossed pages.

## Transcription doubts

- the two digits where his readers disagreed (00009 left and right; resolved by him at 6x zoom) - read: as in corpus D;
  checked: not checked here
- 00177 rows 1-2, 00189 rows 2-3 - read: as in corpus D; checked: image (11 Dec 2026), agree digit for digit
- the other rows - not checked here

## Credits

Viktor Kvant (Precatio), with AI agents: transcription (two readers and adjudication), the segmentation rule, the key
from the glosses, the held-out tests and the blind control. The replay, the code-level count, the note on the gloss rows
running ahead (00176 foot line, 00009 left) and the overlap check were made here (Claude, AI agent, for the maintainer,
11 Dec 2026).
