# Höpken and Carlson (Constantinople) to the Chancery College, 1738-41: four-digit code passages (Riksarkivet, Diplomatica Turcica I/9/23, R0003592; catalogue 2241)

Status: in progress (round-33 review, 10 Dec 2026). A bare four-digit passage of 1738 (image 37) is decoded in groups
with a key pooled from the glosses of three volumes; it is not yet counted in words, its reading is a running summary
with gaps, and the relation of its key to the two existing first-code targets (`hopken1735`, `hopken1739`) is open.
The three-digit postscript of 17/28 Feb 1739 (image 265), filed here by the contributor, is a different cipher and was
moved to `targets/hopken1739_3digit` (read, written up separately).

Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/23 (Brev till Kanslikollegium 1738-1741; R0003592, 522 images;
manifest `https://lbiiif.riksarkivet.se/arkis!R0003592/manifest`). Carl Fredrik von Höpken and Edvard Carlson, Swedish
envoys at the Porte. Catalogue 2241 (vetted 6 Nov 2026) covers the cipher of the whole volume: boxed rows of numbers
near image 183 and glossed passages near 235, 340, 366.

**Contributed by Viktor Kvant (GitHub Precatio, ORCID 0009-0005-3886-6007, Tydverk), PR #1706 and issue #1707,
10 Dec 2026**, with AI agents. Files kept as sent: `README.md`, `KEY.md`, `SOURCES.md`, `relabel_checks.md`,
`key_sys1.tsv` (248 values), `transcription_img037.txt`, `blind_pass1_img037_reader_a.txt` and `_b.txt`,
`decryption_img037.txt`, `reading_img037.tsv`, `reading.md` (section 2, image 37), `verify_replay.py` (now reads the
image-265 files from `targets/hopken1739_3digit`), and `verification/` (three pre-registered `tools/holdout` tests,
each with an RFC 3161 token).

## Corrections to the PR and issue

- "Both systems read", "Proposed state: read": the two systems are two keys, so two targets (one key, one folder). The
  three-digit postscript is read (in `hopken1739_3digit`). The four-digit passage is decoded at 282 of 308 groups
  (91.6%), not counted in words; groups are not words, and the reading in `reading.md` is a summary of the passage with
  `...` gaps and bracketed words, not a full text. It is not read by the read bar.
- Catalogue 2241 is the volume's cipher, of which image 37 is one passage. The glossed passages (183, 235, 340, 366 and
  others) are read by their contemporary gloss, which nobody has transcribed in full here.
- The key `key_sys1.tsv` is pooled from glosses in R0003581 (volume I/9/20, the contributor's own `hopken1735` key),
  R0003582 (I/9/21, `hopken1739`) and glossed leaves of this volume (97, 145, 157, 183, 235, 366). Against
  `hopken1735/contributor_kvant/nyckel_full.tsv` it shares 185 groups and agrees on 130; against `hopken1739/key.tsv`
  140 shared, 107 agree; against `hopken1740/key.tsv` 98 shared, 0 agree (computed at the review). So it is the first
  code family of `hopken1735` and `hopken1739`, whose relation is itself open (`hopken1735` NOTES: 58 of 122). Pooling
  values from volumes that may be different key states is not shown to be safe; which values come from which volume is
  not recorded per value.

## Held-out tests (contributor's, checked by `tools/holdout/check.py`: 3 results valid)

- H1 (`lex` on bare image 37, 308 groups, the 1735-37 key): 0.318, best control 0.100, under the bar 0.50: not validated.
- H2 (`char` on glossed images 97, 145, 157, 346 groups, 185-value key): 0.710, best control 0.240, under the bar 0.75:
  not validated. Those glosses were then added to the key (passage burnt).
- H3 (`char` on glossed images 366 and 235, 256 groups, 234-value key): 0.760, best control 0.261, bar 0.70:
  validated. Manifest stamped 2026-12-10T11:06:05Z (RFC 3161), measured 11:06:08Z. The key was extended to 248 values
  after H3 (including those passages); the extension is not covered by the test.

So the third key version reads glossed passages of this volume far above chance; that supports the code family, not the
reading of every value on image 37.

## Checked at the review

- `python tools/holdout/check.py hopken1739_2241`: 3 results valid (order shown by the RFC 3161 tokens; the TSA chain
  was not verified here). `verify_replay.py`: 0 mismatches.
- Image 37 opened (Riksarkivet IIIF, 2400 px): a bare spread of four-digit groups with clear Swedish words between the
  runs, no gloss. The transcription was not compared group by group with the image.

## Remaining gaps

- Word-level count of image 37 - blocker: workable; a reading file with one row per cipher word, holes marked, is needed
- Values used on image 37 that are attested in only one volume or disagree between the hopken1735 and hopken1739 keys -
  blocker: workable; record the source volume of each value and settle the key state of 1738
- Transcription of image 37 against the image (contributor's two blind readers agree on 305 of 308) - blocker: workable
- The rest of the volume: other bare passages, and the glossed ones read from their gloss - blocker: not-attempted
- Merge: whether image 37 belongs in `hopken1735` or `hopken1739` (same code family) - blocker: workable; owner's decision

## Escalation

- [ ] siblings: glossed duplicates of the image-37 despatch elsewhere in I/9/23 or I/9/21 not searched
- [ ] clear-pages: not checked whether a clear copy of the 1738 despatch exists
- [x] known-keys: hopken1735, hopken1739, hopken1740 keys compared (above)
- [ ] print: no edition of the 1738 despatches searched
- [ ] key-rebuild: as above
- [ ] retry: as above
