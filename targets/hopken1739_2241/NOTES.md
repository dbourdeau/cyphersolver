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

## Round 34 (10 Dec 2026): word count and key provenance (PR #1733)

- Viktor Kvant added `reading_img037_words.tsv`, one row per cipher word of image 37, and `verify_replay.py` now
  replays it (0 mismatches, every group used once). **Count by the read bar: 86 of 115 cipher words (74.8%)**: 86 decode
  as written, 6 are emended (W_typo) and 23 have an unattested group or are read by sense (HOLE). Groups: 282 of 308.
  The words build Swedish sentences with holes: the Grand Vizier's ultimatum to the Emperor (restitution of Belgrade,
  the Passarowitz and Carlowitz treaties as the basis), couriers from France and England, the Queen of England's
  death not yet confirmed, the Porte's enemies' eagerness for peace. No reading file or English translation was sent,
  so image 37 is not yet a text entry; it stays "not read" in `profile.json` until they exist.
- `key_sys1.tsv` now gives the source volume of each of its 248 codes (I/9/20 hopken1735, I/9/21 hopken1739, I/9/23
  glossed leaves).
- **The merge question.** The contributor answers that I/9/20, I/9/21 and I/9/23 share one bilingual first code of
  1735-1739, the apparent 1735/1739 differences being splices in the hopken1735 decode or Swedish/French glosses of one
  concept (1280 = Keijsaren / l'Empereur), and that image 37 (1738) belongs chronologically with hopken1739, or in one
  1735-39 folder. If it holds, hopken1735, hopken1739 and this passage are one key and belong in one folder (one key,
  one folder). Not checked in review: the pooled key was built from those same volumes, so its agreement with them is
  partly circular; a code-by-code comparison of the hopken1735 and hopken1739 keys as filed, each from its own glosses,
  is needed before folders are merged (owner's decision).

## Round 36 (11 Dec 2026): reading file and translation (PR #1841)

- Viktor Kvant added `reading_img037.txt` (the 115 cipher words with the clear Swedish between them in `⟨...⟩`; holes
  as `[?word]` and `[...]`) and `translation_img037_en.txt`, as asked in round 34, and linked them from `README.md` and
  `reading.md`.
- Checked in review of PR #1841: the 115 cipher words of the reading file match `reading_img037_words.tsv` word for word
  and class for class (86 W, 6 W_typo, 23 HOLE: 86 of 115 = 74.8%); `verify_replay.py` 0 mismatches; holdout check valid
  (3 results). The translation keeps every hole.
- As sentences: the Swedish is the passage summarised in round 34, and its sense is clear, but 8 of its 9 sentences carry
  one hole or more in ten words (only "hwad swar han fått" is clean). By the schema's rule a text with holes in most
  sentences is "decoded, not read", so image 37 is a text entry in that state, with no `reading_review`; the target
  stays "not read". Not checked: the transcription against the image (Riksarkivet R0003592_00037).
- The merge question (hopken1735 / hopken1739 / this passage) is unchanged: the code-by-code comparison of the two filed
  keys promised in round 34 is still owed by us.

## Round 37 (13 Dec 2026): addendum 0381R-0382 and the img_0037 twin (PR #2192)

Files: `addendum_0381/` (frozen protocols v1 and v2 with RFC 3161 stamps, the extended key, the transcription of the bare
passage 0381R-0382 of 12/23 May 1739, its decryption, reading and translation, `verify_replay_0381.py`). Viktor Kvant, with AI agents.

- **Replay.** `verify_replay_0381.py`: 120 active four-digit groups, 0 mismatches, 120 of 120 on glossed values under the
  extended key (7 codes added and 1346 corrected from ou to lig after the holdout was measured; the frozen key_sys1_v1 is
  main's key_sys1.tsv with v/w folding). 37 cipher words (48 counting compounds and enclitics).
- **Holdout: NOT VALIDATED.** v2 (frozen 16:02:18 UTC, measured 3 s later): lex 0.3791 (bar 0.35), best control 0.2153, z 6.87,
  0 of 200, but the margin bar (best control + 0.25 = 0.4653) was not reached. v1 was frozen 56 s earlier and replaced by v2
  before it was measured. The reading rests on the extended key with archival glosses, not on a passed blind test.
- **Readers.** The two blind transcription readers are AI sessions of one model family; their agreement on 120 groups does not
  show that a person read the image. The maintainers' check opened 0381R (clear Swedish opening, the first run of seven groups
  decodes to a sentence on the procedure of the King of Prussia); not all 120 groups were compared.
- **Twin.** `img_0037` (bare) and `img_0022` (glossed in the interlinear) carry the same code lines, line for line
  (checked on the images, 0037L L1 = 0022L L1, 0037R L1 = 0022R L1 and the following openings). Image 37 therefore has a
  contemporary decipherment in the same volume (escalation: siblings). The H3 test stays a test of the key.
- **Key.** 1346 is `ou` in `key_sys1.tsv` but `lig` (four glosses) in the addendum; no existing reading contains 1346. The
  file is hash-frozen (verification/MANIFEST_v1.sha256) and was not changed here.

## Remaining gaps

- Image 37 as sentences: the reading file and translation exist (PR #1841), but 8 of its 9 sentences have holes, so it is "decoded, not read" (86 of 115 words read, 74.8%) - blocker: workable; the 23 HOLE words (unattested groups) and 6 emended words, against the image and further glossed passages
- Values used on image 37 that are attested in only one volume or disagree between the hopken1735 and hopken1739 keys -
  blocker: workable; source volumes now recorded in `key_sys1.tsv` (round 34); the key state of 1738 is still to settle
- Transcription of image 37 against the image (contributor's two blind readers agree on 305 of 308) - blocker: workable
- The rest of the volume: other bare passages, and the glossed ones read from their gloss - blocker: not-attempted
- Merge: the contributor holds that hopken1735, hopken1739 and image 37 share one 1735-39 code, and puts image 37 with hopken1739 - blocker: workable; compare the two filed keys code by code, then owner's decision

## Escalation

- [x] siblings: image 37 = image 22 (glossed twin, same volume), found 13 Dec (PR #2192); the other 8 bare duplicates the contributor lists are not yet compared
- [ ] clear-pages: not checked whether a clear copy of the 1738 despatch exists
- [x] known-keys: hopken1735, hopken1739, hopken1740 keys compared (above)
- [ ] print: no edition of the 1738 despatches searched
- [ ] key-rebuild: as above
- [ ] retry: as above
