# cappelli1494: Francesco Cappelli to Piero de' Medici, near Celle, 1 August 1494 (catalogue 2563)

Status: read in part, open avenues (16 read of 20 total cipher words, 80.0%) with Cappelli's sign alphabet rebuilt from the contemporary interlinear decipherment of his letter of 5 May 1494 (MAP XLIX 228), by Andrew Beling with AI agents (PR #1580; filed under `research/cappelli_1494/` and moved here at integration, 9 Dec 2026).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 2563. One key, one target: Cappelli's own alphabet (not the Milan sheet LXXII 183 of `milan1494`).

## The document

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza XLIX, doc. 223 (cc. 360-362): Francesco Cappelli, *cancellarius*, to *Magnifico Piero* de' Medici at Florence, dated at Celle, *die prima Augusti* 1494 (c. 362r: *MCCCCLXXXXIIII*, read at review on image A0000693, SHA-256 1bc27b96..., the hash in `sources.tsv`). Morandini II p. 488 (page image seen at review) lists under *Franciscus Cappellus, cancellarius*: Prope Cellas, 1494 lug. 3, n. 219; ago. 1, n. 223; Neapoli, 1494 mag. 5, n. 228; mag. 7, n. 232; Ex Terracina, ott. 11, n. 233; ott. 15, n. 234; and, under Baccio Ugolini and Cappelli, 1494 ago. 6, n. 224. Catalogue 2563 has 1 August 1493 and a doubtful sender: both are wrong (correction proposed in `catalogue_corrections.json`).

The cipher is three lines on c. 362r, 78 signs in 20 cipher words, word-spaced, with the clear *che non bisogna* (or *ché mi bisogna*) inside.

## The key

A simple sign alphabet with a doubled-consonant sign (*ct*) and code numbers marked by a separate crossed sign. The values come from the period gloss over Cappelli's letter of 5 May 1494 (XLIX 228, c. 375r-v and 375 bis; also glossed: 232 c. 380v, an enclosed slip in 234), where an unidentified contemporary wrote the Italian above the signs; `key.tsv` gives each sign, its value and its May witness. The gloss *Dionigi et Maestrino* stands over 29 and 31. One of the contributor's readers built the table from the May glosses before seeing the August letter.

Method class: key recovered based on adjacent plaintext (the plaintext is a contemporary decipherment of a sibling letter of the same writer in the same filza). The first table, built from the August text alone by pattern words (*intendere*), was frozen locally and failed its planned test on no. 228 (0 adjacent read pairs; `prespecified-result.txt`, `verification/`): it is kept as a failed step, and the reading does not rest on it. The later letter comparison on no. 228 (35 of 39 sign instances against a best of 21 in 999 permutations) is retrospective and used the gloss to align, as the contributor says.

## Reading

`reading.md` (Italian and English); `replayed.tsv` is the key output of `replay.py` on `august.tsv` (re-run at review, same output). In English: "as of 29 (Dionigi), so of 31 (Maestrino), I hear strange things from day to day. Get the whole matter clear now from 30, for there is no need to have so many scruples." Dionisio Pucci is a plausible identification. Alfonso II wrote to his widow on 31 July from the same camp ([MAP XCVI 265](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=100965)). The condolence supplies the full name. The May gloss supplies only the given name. The widow letter of 31 July implies that Pucci had already died, so the identification leaves it open how a dead man is the subject of the reports; this is not resolved here.

Counts: 20 cipher words; holes 4 (the opening pair, *[l]a*, *c[h]iaritevi*, code 30); 16 read of 20 total cipher words (80.0%).

## Checks at review (9 Dec 2026)

- Image A0000693 (c. 362r) fetched: SHA-256 equals `sources.tsv`. The dateline reads *MCCCCLXXXXIIII* and the signature *Franciscus Cappell. cancell.* Cipher lines 1-3 looked at enlarged: the word divisions and sign counts of *intendere* (9 signs, n at 2 and 5, e at 4, 7, 9), *avere*, *tanti*, *rispecti*, *ora*, *da 30* agree with `august.tsv`; the pattern repeats are consistent with the key. Single sign shapes were not checked one by one; the May gloss pages were not opened.
- `replay.py`, `verification/check.py` and `verification/letter-control.py` run with `python3 -I`: outputs as filed (0 pairs, 999 of 999 controls zero; 35 of 39, null max 21). `verification/local-freezes.sha256` matches the five frozen files; the freeze has no outside timestamp, so its order rests on the contributor's record.
- Prior art: catalogue 2563 (13 Nov 2026) noted no gloss and no edition; Meli cites a projected edition of Pucci's correspondence by Bruno Figliuolo, not seen. No earlier reading of the August cipher was found by the contributor.

## Additional sibling image check (12 Dec 2026)

A GPT-6 image screen, independently checked by GPT-6.2 Sol, compared the surviving numbers on August no. 223 c. 362r with the cipher-bearing scans of no. 232 c. 380v (A0000732) and the slip filed with no. 234 of 15 October, c. 391bis recto (A0000747). In no. 232 the gloss *del regalo di Dionigi* falls over a phrase ending in 29. No securely aligned 30 and plaintext were found on either image. The slip's verso shows mirrored bleed-through from its recto. This was a targeted screen for 30. Other same-key letters could still supply its value.

## Remaining gaps

- Code 30 (one cipher word) - blocker: workable; the screens of 228, 232 and the slip in 234 yielded no secure value. A further same-key letter or a fuller alignment of these glosses could settle it.
- The opening pair after the two cancellations - blocker: illegible; the second stroke is shorter than the cipher i, and the cancellations cover the context at 1272 px
- *[l]a* and *c[h]iaritevi* (the l indistinct, the h group retouched) - blocker: illegible; 1272 px is the archive's largest image
- *che non bisogna* against *ché mi bisogna* (clear words, outside the cipher-word count) - blocker: workable; three AI readers compared the original hand and preferred different readings. A palaeographic comparison with more examples from the same hand could settle it.
- No person has checked the signs; all readers are AI agents - blocker: workable; a person who reads Italian hands of the 1490s could check the sign readings against the image

## Escalation

- [x] siblings: the glossed May letter 228 supplied the key. The glossed leaf in 232 and October slip in 234 were screened for code 30. Nos. 219 (3 July) and 224 (6 August, joint) were examined for cipher. No. 224 is in clear.
- [x] clear-pages: the clear text of 223 read for the date, the signature and the context (Alfonso's camp near Celle)
- [x] known-keys: the Milan/Soderini sheet MAP LXXII 183 tried on these groups and gives no continuous reading
- [x] print: Morandini II, p. 488, supplies inventory entries for the August and companion letters. The Lettere di Lorenzo do not reach 1494. Meli, n. 89, points to Figliuolo's projected edition of Pucci's correspondence. Its coverage of this item is still open.
- [x] key-rebuild: the alphabet rebuilt from the May gloss after the August-only table failed its test on 228
- [ ] retry: targeted screens of the glossed siblings found no secure value for 30. Further same-key letters and a complete alignment of their glossed numbers remain avenues for retry.

## Transcription doubts

- OPEN (line 1, first unit) - read: di? or 41?; checked: image, decode, independent transcription; two cancellations precede it, and the second mark is shorter than the normal i. Open.
- L of *la* (line 1) - read: l; checked: image, decode, independent transcription; less distinct than the L of the May gloss. Hole.
- H? in *chiaritevi* (line 2) - read: h; checked: image, decode, independent transcription; broad retouched stroke and an oval differ from the tall h of the May gloss. Hole.
- G of *giornata* (line 1) - read: g by its longer bar against a; checked: image, decode, independent transcription; compare the May *Dionigi*. Counted read.

## Files

| File | Content |
|---|---|
| `README.md` | the contributor's account (PR #1580) |
| `august.tsv`, `key.tsv` | the sign transcription of the August cipher, the sign table with its May witnesses |
| `replay.py`, `replayed.tsv` | the decoder and its output |
| `reading.md` | Italian, English and the count |
| `sources.tsv` | the archive images used, with SHA-256 |
| `prespecified-result.txt`, `verification/` | the first (August-only) table, its frozen test plan and its failed result, the retrospective letter comparison |
| `catalogue_corrections.json` | date, sender and place of catalogue 2563 |
