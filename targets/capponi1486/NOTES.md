# capponi1486: Piero Capponi to Lorenzo de' Medici, League camp, 22 June 1486 (ASF MAP XLIII doc. 8; catalogue 2554)

Status: in progress (key from the glosses of the sister letters; 13 of the letter's about 110 cipher lines
transcribed and word-divided, 143 of 179 words counted as read (round 34); the rest of the letter not transcribed).
Filed 10 Dec 2026 by the maintainer review (round 33) from PR #1715 / issue #1716 by Viktor Kvant (@Precatio).

## Document

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza XLIII, doc. 8 (cc. 18r-19v; image positions 30-33 on
the ASF MAP viewer, id 56217): Piero Capponi, Florentine commissario with the League army in the Barons' War, to
Lorenzo de' Medici, dated 22 June 1486 (Lettere di Lorenzo IX, ed. Butters, cites "P. Capponi a Lorenzo, 22 giugno,
MAP, XLIII, 8"). About 110 lines of continuous sign cipher on 3.3 pages, a short clear salutation, no decipherment on
the leaves (catalogue entry 2554, vetted 13 Nov 2026). Images public on the ASF site (IIIF, 1272 px); none copied here.

Sisters in the same filza and the same sign set: doc. 6 (pos 24-26, 7 June 1486) and doc. 13 (pos 48-49), both glossed
between the lines at the time and printed from their glosses by Pontieri; doc. 3 also glossed.

## History of the work

- 11 Nov 2026, the project (trackB wave37): 22 signs rebuilt from doc. 13; control on doc. 6 matched its gloss on 511 of 561 letters.
- 14-25 Nov 2026, Malcolm McBratney (Code Breaking project; PR #1178 and `research/vetting_2026-12-02_mcbratney_loose_ends/`):
  key rebuilt from the glosses of docs 3 and 6; decode of doc. 8 scored 54.3% strict (591 of 1,088) with a separate
  judge, under his 65% line, never filed; the key matches Gabbrielli key 21 (ASF, Gabbrielli key volume of the Dieci di
  Balia vol. 1, Ilardi reel 58 frame 58-25, 1486), recorded in the catalogue entry's `key_held`.
- 10 Dec 2026, Viktor Kvant (PR #1715, issue #1716): 32-entry key from the glosses of docs 6 and 13 (`key.tsv`,
  `gloss_evidence.tsv`), held-out H1 on pos 31 lines 1-6 validated, pos 31 lines 1-8 and pos 30 lines 4-8 transcribed,
  decoded, word-divided and translated.

## System and key (`key.tsv`)

A sign substitution with homophones for the vowels and some consonants (a, e, i, o, u, s, g each with two signs), a
twin-stroke sign for ll, and a few nomenclator signs (pace, papa, Virginio [Orsini]). Every entry of `key.tsv` cites
the gloss occurrences in docs 6 and 13 that give it (`gloss_evidence.tsv`, 31 aligned segments). One sign, `q`, is r in
the glosses but stands where n is expected in "non" and "ognuno" (12 times in the glosses, per the contributor); the
reading marks those words W_typo rather than giving q a second value. Three unglossed signs of doc. 8 (a small triangle,
a division-like sign, a k-like sign) are left unvalued.

## Review (maintainer round 33, 10 Dec 2026)

- `verify_replay.py`: MISMATCHES 0 (the key applied to `transcription.txt` gives the `literal_decode` column).
  `tools/holdout/check.py capponi1486`: result valid (order shown by the RFC 3161 token stamped 2026-12-10T13:05:34Z;
  certificate chain not verified; cherry-picked with `-x`, so git ancestry is not a second proof).
- **Held-out H1** (pos 31 lines 1-6, 411 signs, frozen before decoding): 0.6505 vs best control 0.2720, margin 0.3785,
  0/200 controls, validated. The key was taken from the sister glosses, not fitted to doc. 8, so this is a test of the
  key and of the transcription; the frozen `key_v1.tsv` has 30 entries, `key.tsv` adds two glossed ones (`S_ZZ` = z,
  `u` = ll) after the test.
- **Recount.** `reading_words.tsv`: 179 words over 13 lines (892 signs): 141 decode as written, 13 read after emendation
  (W_typo: mostly the `non` words with q, also forms such as "cinquesento prouigeonati", "margio", "lacesi", "sareate"),
  25 unread. Strict count **141 of 179 (78.8%)**: pos 31 95/119 (79.8%), pos 30 46/60 (76.7%); the PR's 154/179
  counts the emended words as read. Several of the words counted W are doubtful Italian ("facamo", "entendete",
  "fata"): plausible 15th-century forms, not checked against the image.
- **Extent.** The 13 lines are about an eighth of the letter's 110 lines; pos 30 lines 1-3 (bleed-through), the rest
  of pos 30 and 31, and pos 32-33 are not transcribed. The blind cross-reading agreed 87.9% by sign on pos 31 lines 1-6
  (92.9% after merging the open/closed e-crescent) and 85.8% on pos 30.
- Reading files generated in review: `decryption_<pos>.txt`, `reading_<pos>.txt` (W_typo in [ ], HOLE as [...]);
  `translation_<pos>_en.txt` are the contributor's translations from README.md.
- Contamination: no edition prints doc. 8 (catalogue vetting; Lettere di Lorenzo IX cites its dateline only; its notes
  not read on paper). McBratney's unfiled decode of 14 Nov and Gabbrielli key 21 exist; the contributor does not cite
  either. The contributor names no AI model.

## Round 34 (10 Dec 2026): Gabbrielli key 21 (PR #1733)

- Viktor Kvant compared the 32 gloss-extracted signs with Gabbrielli key 21 (ASF, Dieci di Balìa key volume 1, Ilardi
  reel 58 frame 58-25, Yale Dataverse doi:10.60600/YU/XKVOWE, CC0; the identification is Malcolm McBratney's): no
  contradiction. Two signs added to `key.tsv` from key 21: the downward triangle `S_TRI` = e (column E, row 2; the two
  UNK of pos 31 line 5, now "et" twice), and a straight-stemmed q, `q_n` = n (column N, row 2, against the curled q = r
  of column R). Five q of "non" were relabelled `q_n` in `transcription.txt` (pos 31 lines 1, 3, 7; pos 30 line 4
  twice). The division-like and k-like signs of pos 30 lines 5-6 are not on the key's alphabet and stay unvalued.
  Their count: 148 of 179 (82.7%). `verify_replay.py`: 0 mismatches; holdout check valid.
- Frame 58-25 was not opened in review (the Dataverse host was refused by this session's network proxy).
- **Count: 143 of 179 (79.9%).** The two "et" are read from an external key value and count. The five "non" were
  emended in round 33 and are now decoded by relabelling a sign already transcribed, a change made by the first
  transcriber after decryption; they stay holes until a second reader sees the two q shapes at the image (the same
  standard as alcudia1837 and villafranca1837). pos 30 46/60, pos 31 97/119.

## Outcome so far

Method: key recovered based on adjacent plaintext (the contemporary glosses of the sister letters in the same filza;
the same key as Gabbrielli key 21 per McBratney). Class: read in part over 13 lines (143 of 179 words strictly, 79.9%, round 34);
most of the letter untranscribed. Key: recovered (32 signs; 3 signs of doc. 8 unvalued). No write-up until the letter
is transcribed.

## Remaining gaps

- pos 30 lines 1-3 and 9 onward, pos 31 lines 9 onward, pos 32-33 (about 97 of 110 lines) - blocker: workable; not transcribed; the key is in hand.
- 25 unread and 13 emended words of the 13 lines - blocker: workable; recheck at the 1272-px IIIF images; compare with Gabbrielli key 21.
- The division-like and k-like signs (pos 30 lines 5, 6) - blocker: workable; not on key 21's alphabet per the contributor; nomenclator columns of key 21 to check.
- The five q relabelled q_n in "non" (round 34) - blocker: workable; a second reader at the IIIF images for the straight against curled q.

## Escalation

- [x] siblings: docs 6 and 13 (glossed) give the key; doc. 3 used by McBratney; docs 10, 12, 14 are other keys (entries 2555-2557).
- [n/a] clear-pages: only a short clear salutation on doc. 8; no decipherment on the leaves.
- [x] known-keys: Gabbrielli key 21 (Ilardi reel 58 frame 58-25) compared sign by sign by the contributor (round 34): no contradiction, two values added; not opened in review.
- [ ] print: Lettere di Lorenzo IX notes not read on paper; Pontieri prints only the glossed letters.
- [ ] key-rebuild: the three unvalued signs.
- [ ] retry: emended and unread words at the images.

## Transcription doubts

- e / c crescents (throughout) - read: as `transcription.txt`; checked: decode, independent transcription (21 of the 51 disagreements between the blind readers on pos 31 lines 1-6 are this pair).
- the three unglossed signs (pos 31 line 5 twice, pos 30 lines 5 and 6) - read: UNK; checked: image (contributor); no value.
- q in "non" (pos 31 lines 1, 3, 7; pos 30 line 4 twice) - read: q_n = n (round 34, straight stem, key 21 column N); checked: image (contributor, decode in view), decode, external key; not by a second reader
- triangle (pos 31 line 5 twice) - read: S_TRI = e (key 21 column E); checked: image (contributor), external key (contributor), decode

## Credits

Viktor Kvant (key from the docs 6 and 13 glosses, held-out H1, transcription and reading of 13 lines, PR #1715);
Malcolm McBratney (earlier gloss key, doc. 8 decode at 54.3%, identification of Gabbrielli key 21); the contemporary
glosses of docs 6 and 13.

## Files

`transcription.txt`, `key.tsv`, `gloss_evidence.tsv`, `reading_words.tsv`, `relabel_checks.md`, `verify_replay.py`,
`README.md` (contributor's), `verification/` (H1 frozen manifest, RFC 3161 token, protocol, result, lexicon);
`decryption_*`, `reading_*`, `translation_*_en.txt` (per passage, review).
