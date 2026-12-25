# Lane penn3: OPenn, second pass over what lane penn2 left, 23 Dec 2026

## Summary
- ready.json: 1 record. **LJS 455 ff. 60v-61r**, a cipher passage of about 335 signs in an Arabic alchemical book of about 1400 (first copy: `ljs455_f60v_f61r.txt`).
- held.json, attach.json, messages.json: empty.
- Second reading of the penn2 record (Codex 545): rejected as unread, because the cipher was broken in this session. See `../penn2/codex545_reading.md` and `../penn2/verified.json`.

## Access, blocks, breaches
- Host openn.library.upenn.edu only, one downloading process, at least 3 s between requests, web JPEGs and TEI files only. No 403, 429, login or bot challenge.
- Time-outs (code 000), each fetched again with success: Codex 545 images 661 and 993, Codex 535 image 1405, Codex 538 image 529, the Codex 516 TEI, Codex 1636 image 148 (twice), LJS 458 image 157.
- Web searches were domain-limited. One was refused because it listed christies.com, which the search tool cannot reach; it was run again without it.
- Slip: LJS 441 and LJS 456 were queued before I saw that both are finished targets (`targets/ljs441`, `targets/ljs456`); 120 images of LJS 441 were viewed for nothing.

## Pages viewed (image numbers from 0; contact sheets, with closer crops of anything doubtful)
- Codex 545, versos of images 313-1687: no further cipher.
- Codex 535 vol. 1, images 690-1150: clear Italian. Vol. 2, images 1151-1902 (18th-century copy): cipher on ff. 11r, 29v, 33r, 38r-v, 40v, 49r, 50r-51v, 57r, 59r, 63r, 64r, 77r-v, 96r, 101v, 102r-v, 118v, all the montauti1692 System B; the held key reads the sample runs, so not finds. Short runs could have been missed.
- Codex 538, images 299-1044: no cipher.
- LJS 251, all 283: "Ars artium", a number oracle with worked examples and their answers in clear; not a cipher message. Codex 1636 is another copy: only its laid-in notes (images 148-153) viewed.
- LJS 479 (49), LJS 492 (17): all viewed, no cipher.
- LJS 449 (81): all viewed. F. 32r has a thief charm with about 20 loose letters: magic letters, not kept.
- LJS 455, all 477 images: the find on ff. 60v-61r (images 123-124). Also one word in digits on f. 58r, and one run of about 10 signs written twice, ff. 166v and 167r; both far under the minimum. The volume is dense Arabic script seen small, so a coded word in ordinary letters could have been missed.
- LJS 458: all 399 images viewed: Latin medical recipes of 1545, no cipher.
- Codex 1657, images 450-543 (ff. 85r-131v, opened from its description): clear Portuguese and French.
- LJS 441, images 0-119 only, and LJS 456, none: finished targets.

## Descriptions
- The 293 Penn Codex TEI records that penn2 did not fetch: all fetched and screened with the broad word list. About 80 had a hit; none describes a cipher except Codex 88's f. 80r cryptogram, already catalogue 897.

## What is left
- LJS 455: a second reading of the transcription by someone who reads Arabic hands; a search for other copies of the Fawāʾid al-ḥabīb.
- About 422 of the first 1,022 TEI records had only the strict screen (penn2's slip).
- Rainsford and other occult volumes seen only as descriptions (Codex 1662, 1663, 1674, 1677, 1678, 1684, 1685, 1687, 1694, 1706), and the body of Codex 1636.
- TEI lists teiA (725), teiB (512) and the 9,238 low-priority descriptions in teiC.

## Second reading of LJS 455, 23 Dec 2026
- Verdict: corrected, stays in ready.json. See `verified.json`; second copy, sign list and the remark on f. 61r in `ljs455_second_copy.txt`.
- All 477 images seen again on contact sheets: no key. Short coded words the first pass missed: f. 1r (upside down, trimmed), f. 54r line 17 (about 10 digits), f. 181r (three signs, small word above).
- Scripts: `ljs455_compare.py`, `ljs455_keytests.py`, `ljs455_solve.py`, `ljs455_mono.py`, with logs. `ljs455_clear_recipes.txt` is a quick reading of the clear recipes for solver use only, not an edition.
