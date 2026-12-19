# Leticia crisis telegrams in the War Ministry's numeric Clave No. 1, Sept-Nov 1932 (catalogue 1526: No. 143)

Status: in progress (maintainer review, 9 Dec 2026, round 28; 17 Dec 2026, PR #2622). No. 143, Pasto No. 17, Tunja No. 359 and,
since 17 Dec 2026, Of. No. 13 (GARV..2.3.2 ff. 75r-76r) and No. 358 (GARV..2.4.1 f. 46r) are deciphered with the War Ministry's
Clave No. 1: 231 of 246 cipher words certain (0.939), under the 95% bar. Still held in progress (17 Dec 2026): the RFC 3161 tokens
of the C02 test are not in the repository, and the readings of the two added telegrams have no second reading of the images.
Split from `leticia1932` (one key, one entry).

Contributed by Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents (PR #1565, 9 Dec 2026). Lead: catalogue 1526 (Daniel
Bourdeau), which listed No. 143 as open. Text only: the AGN DataViva images carry no explicit licence and are not reproduced.

## Documents

- GARV..2.2.4 f. 151r, telegram No. 143, Lt-Col. Paz, Puerto Asís, 25 Sept 1932 (144 numbers): `transcription_no143.txt`.
- GARV..2.3.1 f. 55r, Official No. 17 "Defensa Nacional", 2nd Lt. Alberto Lara, Pasto, 14 Oct 1932 (360 numbers with clear words):
  `transcription_garv231_f55.txt`.
- GARV..3.1.4 f. 178r, Orden Público #359, Regimiento Bolívar, Tunja, 18 Nov 1932 (ratings of 2nd Lt. Alberto Lara, numbers
  mixed with clear words): `transcription_garv314_f178_no359.txt`.

## Key

"Clave No. 1 del Ministerio de Guerra para los Comandos superiores y demás Comandos de Unidades del Ejército" (GARV..2.3.1
f. 5r: numbers 1-99 = letters, 2 to 5 homophones each, with RR, LL, Ñ; the "Para transmitir" and "Para descifrar" tables agree
to the last number; f. 6r: "Clave número 1 - Palabras", 100-209 = words, 166 blank and 178 missing; f. 4r is the same word list
in alphabetical order). `key_minguerra_clave1.tsv`. The key sheet is in another file of the fonds and was not connected with
No. 143 before: read after matching with a key from an external source.

## Validation

`validation_c02.txt`: the transcription of No. 143 was frozen and RFC 3161-timestamped (DigiCert, 06:49:42 GMT) before the key was
found; the protocol, the key, the transcription of Pasto No. 17 and the scripts were then hashed and timestamped (07:43:08 GMT)
before any number was decoded. One measurement on the 504 numbers of both telegrams: S = 0.994 (f. 151: 144/144) against 0.091
for the best of 200 keys with the plaintexts permuted among the numbers: PASS. Scope (contributor's note): the reference
(`validation_c02_reference.txt`) was written from the decoding, so a score near 1 was almost given; the main evidence is the
order of operations and that the key decodes the frozen numbers into connected Spanish with the names of the front's posts. The
timestamp tokens are kept by the contributor and are not in the repository.

## Reading

`decryption_1932b.txt`, `reading_1932b.md`, `translation_1932b.md` (No. 143, Pasto No. 17); `decryption_lot2.txt`,
`reading_lot2.md`, `translation_lot2.md`, `reading_lot2_marked.txt` (No. 359). Split section by section from the files of
`leticia1932`. Counts: No. 143 26 words, all certain (167 letters); Pasto No. 17 59 words, 57 certain; No. 359 33 words, 29
certain, 3 probable, 1 unresolved. With probable words as holes: 112 of 118 (0.949).

No. 143: the commander of the [Puerto] Ospina garrison reports that on the 17th a Peruvian seaplane landed on the water at Güepí,
"ordering the track from Güepí to Puerto Pantoja put in order to reinforce Güepí with troops and a gun, and constant
reconnaissance". Güepí and Puerto Pantoja were Peruvian in 1932: second-hand intelligence on Peruvian orders (contributor's
reading), not an order of Paz.

## Transcription doubts

- No. 359, '8/' (81 with the 1 struck out; q14 of ../leticia1932/proofreading_c03.txt) - read: 8 (i, 'actividad'), corrected from 'actlvidad'; checked: image (Brice Dudout, by eye, 9 Dec 2026), decode.
- No. 359, '01' before '8,31' (q15 of ../leticia1932/proofreading_c03.txt) - read: 01 (= s), so the cipher gives 'sirigido' and 'dirigido' is made probable (was certain); checked: image (Brice Dudout, by eye, 9 Dec 2026), decode.
- No. 143 and Pasto No. 17 - none listed by the contributor; checked: image (contributor's agents), decode (every number gives a letter of a Spanish word); not re-checked in the review.

## Remaining gaps

- No. 359: three probable words and one unresolved number; Pasto No. 17: two probable words - blocker: illegible; proofread by Brice Dudout (`../leticia1932/proofreading_c03.txt`).
- Of. No. 13: 7 probable words; No. 358: 2 probable words - blocker: illegible; clerk's slips or doubtful numbers; no second reading of the images.

## Escalation

- [x] siblings: GARV..2.2.1, 2.3.1, 2.3.2, 2.4.1 and 3.1.4 opened (contributor, 9 Dec 2026); the telegrams in this key are listed above.
- [x] clear-pages: no contemporary decipherment of these telegrams found.
- [x] known-keys: Clave No. 1 (GARV..2.3.1 ff. 4r-6r) fits; the 1931 day key and the Presidency key do not apply (letter ciphers).
- [x] print: none (catalogue 1526 searches).
- [n/a] key-rebuild: the key is a contemporary key sheet.
- [x] retry: Of. No. 13 and No. 358 decoded with the frozen key, 17 Dec 2026 (PR #2622)

## Maintainer review (9 Dec 2026, round 28)

- Split from `leticia1932` with the files of this key (git history shows the moves).
- Read share recounted by words with probable words as holes: 112 of 118. No. 143 reads in full under the short-text floor.
- Held in progress: the two remaining telegrams in this key are workable. The C02 test needs its RFC 3161 tokens in the
  repository (or an issue comment) as a second proof of the order of events.

## Update, 17 Dec 2026: two more telegrams, shuffled-key control (lighter rule)

Of. No. 13 (GARV..2.3.2 ff. 75r-76r) and No. 358 (GARV..2.4.1 f. 46r) are decoded with the frozen Clave No. 1 (`decryption_ext.txt`, `reading_ext.md`, `translation_ext.md`): 128 cipher words, 119 certain, 9 probable, 0 unresolved. Contributed by Brice Dudout (with Claude agents).
**Control.** Because these pieces were not pre-registered with a held-out portion, a lighter control for short texts was applied (a rule we adopted for short texts on 17 Dec 2026; not yet agreed with the maintainer, who may judge it insufficient): protocol hashed before the run (`verification/PROTOCOLE-CLES-MELANGEES.md`, sha256 in `.sha256`; read the erratum in `verification/PROTOCOLE-ERRATUM.md`), 803 decoded letters scored by a letter 4-gram model trained on 4.76 M letters of 1880-1926 Spanish prose (book list and sha256 in `verification/corpus-es1900-MANIFEST.json`, rebuilt by `scripts/build_corpus_es1900.py`, corpus not shipped); real key -2.247 per window against 2,000 shuffled keys (same letters, same number frequencies) max -6.813, mean -8.029: 0/2,000 reach the real score. **What this shows:** the key produces continuous Spanish on these pieces. **What it does not show:** the word-by-word reading, the choice of the probable words, or the order of operations (the transcription hash of Of. No. 13 was taken after the first decoding; see `verification/GEL-TRANSCRIPTION.sha256`). The readings were made by an AI agent from the images and not yet compared by a second person.
**Which rate is in `profile.json`.** (Maintainers, 17 Dec 2026: `fraction_read` is now **0.939 (231/246)**, the measured share of the whole target, as README Conventions require; the author's text below kept for the record.) The author kept `fraction_read` at the published, measured **0.949 (112/118)** of the original three pieces, and the class stays "read in part": the extension is not a measured validation, so it is not folded into the headline number. Counted with the extension the strict rate is **231/246 = 0.939**, below 95 % (234 needed), the entry stays "read in part" either way. Each new piece has its own `read_share` (Of. No. 13 102/109 = 0.936; No. 358 17/19 = 0.895). Verification files in `verification/` are in French (working files, kept as produced): RECOMPTE.md, TROUS.md, the protocol.
The two telegrams are no longer "not attempted"; the remaining gaps above are unchanged otherwise.
In `profile.json` the two new texts were entered as "decoded, not read": the repository's reading check requires a reviewer's `reading_review` for a "read in part" entry, and the author does not set it. They are read as sentences by the AI agent (reading_ext.md; 102/109 and 17/19 certain words); the reviewer may re-class them "read in part" with a review.

## Maintainer review (17 Dec 2026, PR #2622)

- Both transcriptions redecoded with the committed key by an independent script (« » clear words skipped): identical to `decryption_ext.txt`. Counts reproduced: Of. No. 13 679 numbers, 109 words, 102 certain; No. 358 139 numbers, 19 words, 17 certain.
- The two texts are re-classed "read in part" with `reading_review` grade B each; `fraction_read` is 0.939 (231/246); the not-attempted gap is closed and the 9 probable words added as a gap; `retry` ticked.
- `translation_ext.md` corrected: No. 358 read with its clear words ("needs watching because he likes drink"; "makes himself respected and liked by his subordinates"); in Of. No. 13 "del Diviso" is marked as probably the place El Diviso (Nariño), not "the Division" (not checked against a gazetteer).
- `verification/GEL-TRANSCRIPTION.sha256`: the line for `scripts/segmentation_of13.py` (an earlier version of the script) is removed. The script is the word-by-word reading aid, not part of the shuffled-key measurement (`scripts/cles_melangees.py`); its committed hash is in `verification/SHA256-scripts-et-resultat.txt`.
- The shuffled-key control without a held-out portion is accepted for these two short texts because the key was already validated on No. 143 and Pasto No. 17 (C02) and is a known key applied to siblings (maintainers' decision, 17 Dec 2026). It is not a general rule: it does not replace a held-out test when a key is recovered.
