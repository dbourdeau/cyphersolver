# medici1460_2353: a letter in sign cipher to a son of Cosimo de' Medici (ASF MAP CXIX 126; catalogue 2353)

Status: in progress (round-34 review, 10 Dec 2026). Key recovered from the ciphertext alone by the contributor; 140 of
161 cipher words decode as written (87.0%). The key was fitted on the whole leaf, so it has no evidence yet from outside
the text it reads, and the seven emended words and the transcription doubts below have not been checked at the image
by a second reader. Not written up.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza CXIX, doc. 126 (old c. 127), recto; 19 lines of
sign cipher, bare (no gloss, address or date; verso blank). IIIF image `A0000296.ptif`, 1120 x 827 px (link in
`SOURCES.md`). No archival image is committed. Filed among the twelve key sheets of Lorenzo de' Medici's chancery
(CXIX 115-125, 127), which is why the catalogue dated it c. 1478-1492.

**Contributed by Viktor Kvant (GitHub Precatio, ORCID 0009-0005-3886-6007, Tydverk), PR #1746, 10 Dec 2026**, with AI
agents. Files kept as sent: `README.md`, `SOURCES.md`, `key.tsv` (47 entries), `transcription.txt` (695 signs),
`decryption.txt`, `reading_words.tsv` (161 words), `reading.md`, `translation_en.txt`, `relabel_checks.md`, the two
blind transcriptions of lines 12-19, `validation.tsv`, `verify_replay.py`, and `verification/` (one `tools/holdout`
test with an RFC 3161 token).

## What the contributor did

- Checked the twelve key sheets of CXIX, LXXII 178-188 and Gabbrielli vol. 1 by eye: none fits (as Brice Dudout found
  on 6 Nov 2026 for the CXIX sheets).
- Transcribed the leaf from enlarged strips (57 sign labels, 695 signs) and recovered a homophonic key of 47 entries
  (1-3 signs per letter, digraph signs for et, qu, ss, tt, three nulls) by simulated annealing with an Italian 4-gram
  model. Ten signs (12 signs in all) are left unvalued: eight occur once, and two (`Eu`, `E`) twice each.
- Reading (`reading.md`): a writer asks the recipient to get "Cosmo vostro patre" to negotiate for him: he wishes to have
  [Eu] "per patre et signore", and [Eu] to have him "per bono figliolo et seruidore"; he leaves the matter "in le mane
  vostre, che la tagliate et spezate a vostro modo".
- Two AI readers transcribed lines 12-19 blind from shape labels (238 of 260 signs agree), and the key, frozen with
  `tools/holdout` (manifest stamped by RFC 3161 at 2026-12-10T18:33:29Z), scored 0.7529 on reader A's transcription
  against a best of 0.3440 for 200 shuffled keys (bar 0.594): VALIDATED. `tools/holdout/check.py`: valid.
- Re-dated the leaf to before August 1464, because the text names Cosimo as living and as the recipient's father.

## Review (round 34, 10 Dec 2026)

- `verify_replay.py`: 0 mismatches (695 signs, 683 valued; 161 words: 140 W, 7 W_typo, 14 HOLE).
  `tools/holdout/check.py medici1460_2353`: valid (order shown by the RFC 3161 token). `_check_profile.py`: valid.
  `docs/_validate.py` (contributor's run, it-cinquecento): pass, z 9.1 against random keys.
- **Count by the read bar: 140 of 161 cipher words (87.0%).** The seven words the contributor marks as the writer's slips
  (eosa, conoseco, faeesse, colo, quusta, noo, i) are holes until a second reader sees them at the image, and so are the
  14 words with an unvalued sign or a doubtful value. The contributor's 147 of 161 counts the slips as read.
- **The held-out test does not test the key on unseen text.** The contributor says so: the key was recovered on all 19
  lines, lines 12-19 included, before the blind transcription was made. H1 shows that an independent transcription of
  lines 12-19 decodes with the key, so the reading does not rest on the contributor's own transcription there; it does
  not show that the key holds beyond the text it was fitted to. The 1,000-shuffle test and `_validate.py` measure the
  same leaf. The key therefore has no evidence from outside the text it reads, and the "read in part, open avenues"
  tier (README Conventions, condition 3) does not apply yet.
- That said, the decode builds continuous, idiomatic Italian prose over the whole leaf with one 47-entry key and no
  context-inferred value, which a key fitted to noise does not do on 695 signs. The reading is credible; what is missing
  is the outside check and the image check.
- **Correction: `Eu` is not Cosimo.** README and `profile.json` (`system.summary`) say the sign is "contextually Cosimo
  de' Medici". In the reading, [Eu] is the man the writer wants as "patre et signore", and Cosimo is the one asked to
  bring this about ("non conosco homo lo possa meglio fare che Cosmo vostro patre"); [Eu] is someone else, unidentified.
  `system.summary` corrected; the contributor's files are unchanged.
- **Two consensus readings overrule both blind readers** in the direction of the reading: L16 sign 23 (`rt`, a, in
  hauere; both read `+`/`pl`) and L17 sign 22 (`phi`, u, in seruidore; both read `q3`). They are listed below.
- **Date.** "Cosmo vostro patre", read as Cosimo il Vecchio alive and the recipient's father, puts the letter before
  1 August 1464, to Piero or Giovanni di Cosimo (Giovanni died in November 1463). The inference holds if the reading
  holds; `documents[0].year` 1460 is a placeholder inside that range, not a measured date. (Death dates are not from
  the sources and were not checked here.)
- Images: the ASF IIIF host was refused by this session's network proxy, so no sign was checked at the image in
  review. That is not an outside blocker.
- Prior art: Brice Dudout's ciphertext-only attempt of 6 Nov 2026 (catalogue status) did not validate (0.685 against
  0.655). The catalogue notes a possible overlap with Marco Vito, HistoCrypt 2025 (NEALT Proceedings 58), not opened
  by the contributor or in review. No earlier reading is known: contamination is unlikely.
- Catalogue 2353 stays in the catalogue (target in progress).

## Remaining gaps

- the seven emended words (eosa L03, conoseco L04, faeesse L06, colo L12, quusta L15, noo L17, i L18) - blocker: workable; a second reader at the ASF image (refused by this session's proxy, not an outside block)
- outside evidence for the key: partly met by H2 (lines 1-11 refit, VALIDATED; section "H2" below); a sibling letter in the same cipher is still the stronger test - blocker: workable; Medici correspondence before 1464, MAP filze of letters to Piero and Giovanni di Cosimo
- the connector `rt o` read ab (L03, before seruidore, where L17 has et) - blocker: workable; check at the image
- eight signs that occur once (G, B, 4, H, pp, F, ao, hbar) - blocker: no-key-material; single occurrences, no key sheet
- the nomenclator signs Eu (L01, L16) and E (L11 twice) - blocker: no-key-material; no key sheet, two occurrences each

## Escalation

- [x] known-keys: CXIX 115-125, 127, LXXII 178-188 and Gabbrielli vol. 1 compared by eye (contributor; Dudout for CXIX); none fits
- [n/a] clear-pages: bare leaf, verso blank (catalogue, Dudout)
- [ ] siblings: no letter in the same cipher searched for yet (Medici correspondence before 1464)
- [ ] print: Marco Vito, HistoCrypt 2025, not opened
- [x] key-rebuild: the 47-entry key is the rebuild; ten signs left unvalued on purpose
- [ ] retry: the emended words and the doubts below at the image

## Transcription doubts

From `relabel_checks.md` (contributor's checks on 6x-9x crops, with the decode in view) and this review. None was
checked by a second reader at the image.

- qb in eosa (L03 sign 32) and faeesse (L06 sign 14) - read: qb = e; checked: image (contributor), decode; the sense wants c both times; qb against b (= c) is a confusable pair, open
- rt (L16 sign 23, hauere) - read: rt = a; checked: image (contributor), decode, two blind transcriptions (both read + or pl); open
- phi (L17 sign 22, seruidore) - read: phi = u; checked: image (contributor), decode, two blind transcriptions (both read q3); open
- ce in colo (L12 sign 4) - read: ce = l; checked: image (contributor), decode, two blind transcriptions (both ce); the sense wants como: a writer's slip or a misread sign, open
- phi in quusta (L15 sign 30) - read: phi = u; checked: image (contributor), decode, two blind transcriptions (both phi); kept as the writer's slip
- 9 (L15 sign 34, faded right margin) - read: 9 = p (parola); checked: image (contributor, contrast-stretched), decode, two blind transcriptions (both [?]); open
- L18 signs 30-34 (faded right margin) - read: ac rt phi 4o; checked: image (contributor, contrast-stretched), decode, blind reader A ([?] rt rt q 4o); open
- al against a (L04 sign 28, L13 sign 9) - read: al = n; checked: image (contributor), decode, blind readers (flat o at L13); open
- Eu against E (L01, L16; L11) - read: two different signs; checked: image (contributor); both unvalued

## Files added in review

- `NOTES.md` (this file). `profile.json`: `outcome.texts` entry with `reading_review`, gaps, corrected `system.summary`,
  `key_evidence`, review step.

## H2: key refitted from lines 1-11 alone (PR #1841, 11 Dec 2026; review of PR #1841)

The contributor (Viktor Kvant, with AI agents) answered the round-34 ask with `verification/refit_L01_L11.py`: a
simulated-annealing refit that reads only lines 1-11 of `transcription.txt` (437 tokens), never `key.tsv`, and values the
44 signs that occur twice or more there, scored on 4-grams of `lang/corpora` it-renaissance + it-nunziature. The key
(`verification/key_v2_L01_L11_only.tsv`) was frozen with `PROTOCOL_v2.json` (lex metric, threshold 0.45, margin 0.25,
200 controls) in commit 5ead731ef7 with an RFC 3161 token of 2026-12-11 06:25:01 UTC, then measured once on Blind Reader
A's transcription of lines 12-19 (259 groups): coverage 0.969, score 0.7364 against best control 0.4298 (mean 0.223),
0 of 200 at or above: **VALIDATED** (`RESULT_v2.json`).

- Checked in review: `tools/holdout/check.py medici1460_2353` valid (2 results); the score, coverage and controls of
  `RESULT_v2.json` recomputed exactly from the frozen files with `tools/holdout/measure.py`'s functions.
- The refit itself was re-run here: it does not reproduce the frozen key byte for byte (best score -2.890 here against
  -2.982), because `lang/corpora` is fetched, not tracked, and the contributor's corpus copies were not hashed. The key
  it gave here agrees with the frozen one on 39 of 44 signs, and with `key.tsv` on 36 of 44 (the frozen one: 33). Measured
  on the same held-out with the same protocol (not a registered test), it scores 0.746 against best control 0.389. So the
  result does not depend on the corpus copy.
- What H2 shows: values fitted on lines 1-11 alone read the unseen transcription of lines 12-19 as Italian words far
  above chance. Limits: the script's design (digraph set et/qu/ss/tt/ll/ch, null limits, 20-letter alphabet) was written
  by someone who had seen the full decode, and the sign labels of lines 1-11 come from the same transcriber. A sibling
  letter in the same cipher would be a cleaner test.
- Also in PR #1841: `[Eu]` no longer called Cosimo in `key.tsv`, `reading_words.tsv`, `reading.md` and `README.md` (the
  round-34 correction), and `relabel_checks.md` records zoomed re-checks of L16 sign 23, L17 sign 22 and L03 signs 5-6;
  these are the contributor's own checks with the decode in view, so the doubts in "Transcription doubts" stay open.
  The count stays 140 of 161 (87.0%); with the two overrides as holes, 138 of 161 (85.7%).
