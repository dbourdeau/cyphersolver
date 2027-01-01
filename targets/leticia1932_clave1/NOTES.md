# Leticia crisis telegrams in the War Ministry's numeric Clave No. 1, Sept-Nov 1932 (catalogue 1526: No. 143)

Status: in progress (maintainer review, 9 Dec 2026, round 28; 17 Dec 2026, PR #2622). No. 143, Pasto No. 17, Tunja No. 359 and,
since 17 Dec 2026, Of. No. 13 (GARV..2.3.2 ff. 75r-76r) and No. 358 (GARV..2.4.1 f. 46r) are deciphered with the War Ministry's
Clave No. 1: 235 of 246 cipher words certain (0.955; 233 before 28 Dec 2026). No. 359 is under the bar (30 of 33). Still held in progress (17 Dec 2026): the RFC 3161 tokens
of the C02 test are not in the repository, and the readings of the two added telegrams have no second reading of the images.
Split from `leticia1932` (one key, one entry).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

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
timestamp tokens, their requests and the frozen files are in `verification/rfc3161/` (see "Follow-up, 18 Dec 2026" below).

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
- No. 359, '01' before '8,31' (q15 of ../leticia1932/proofreading_c03.txt) - read: 01 (= s), so the cipher gives 'sirigido' and 'dirigido' is made probable (was certain); checked: image (Brice Dudout, by eye, 9 Dec 2026), decode. Since 27 Dec 2026 counted as read by the one-digit rule (below).
- No. 143 and Pasto No. 17 - none listed by the contributor; checked: image (contributor's agents), decode (every number gives a letter of a Spanish word); not re-checked in the review.

## Remaining gaps

- No. 359: two probable words and one unresolved number; Pasto No. 17: two probable words - blocker: illegible; proofread by Brice Dudout (`../leticia1932/proofreading_c03.txt`).
- Of. No. 13: 7 probable words; No. 358: 1 probable word - blocker: illegible; clerk's slips or doubtful numbers; no second reading of the images.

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

## One-digit slips (27 Dec 2026)

README Conventions, 14 Nov 2026: a group one digit off counts as read when the key is the surviving period key, a single
digit changes, and the other groups of the word are read from the key; the slip must be seen on the image.

| Piece | Word | Written | Wanted | Image | Count |
|---|---|---|---|---|---|
| No. 359 | dirigido | 01 = s | 91 = d | 0 confirmed by eye, 9 Dec 2026 | read |
| No. 358 | cumplido | 01 = s | 91 = d | 0 confirmed on the sheet of 17 Dec 2026, 4 of 4 controls | read |
| Of. No. 13 | dirigióse | 83 = h | 88 = s, or 81 = l (dirigióle) | 83 confirmed on the same sheet | hole: two one-digit corrections, two words |
| No. 359 | tanto | 11 = l | 20, 49, 78 or 95 = t | not in doubt | hole: two digits off |
| No. 359 | reglamentos | 41 = g | 4, 1 = o, s | one number, same sheet | hole: a group is missing |

The 01 = 91 cases were left on 17 Dec 2026 as a decision to take; they are now taken by the rule, not by the sheet, whose own
rule gave them nothing. 231 + 2 = 233 of 246 (0.947).

## The page turn of Of. No. 13 (issue #4789, 28 Dec 2026)

- The "70-" alone at the foot of f. 75r is a catchword: f. 76r starts with 70 again. Without it the key gives *mayor* exactly (86 | 70-60-36-50); with it the word has one *a* too many. The telegram has 678 numbers. The transcription file is hashed and stays as it is, with 679.
- *colocar* comes exactly from the key (24-12-81-4-45-79-50). A second reader, who saw only the key and the numbers, cut it so too. The earlier {colocarse} {mismo} needed changes in two words.
- 57-1-47-12-52 gives *esmos*. 47 (m) for 49 (t) gives *estos*. It is the only change of one digit that makes one Spanish word here, and the other four groups are read from the key. The 47 is clear in both copies. *colocaremos* would need a number struck out, which the rule does not allow, and it does not follow *aspiran*.
- New reading: *aspiran colocar es{t}os mayor precio corriente*, "aspire to place these at a higher current price".
- Count: Of. No. 13 104 of 109 (0.954); all five texts 235 of 246 (0.955). No. 359 stays under the bar with 30 of 33 (three holes of 33), so the target stays "read in part".

## Follow-up, 18 Dec 2026: RFC 3161 tokens and second reading (the two points left open after PR #2622)

### RFC 3161 tokens of the C02 test (committed under `verification/rfc3161/`)

The two tokens exist; they were kept by the contributor and were not in the repository until this follow-up. Each is a DigiCert RFC 3161 reply (status Granted, policy OID 2.16.840.1.114412.7.1, SHA-256) with its request. Both verify with `openssl ts -verify -data <manifest> -in <token>.tsr -CAfile /etc/ssl/cert.pem` (run from `verification/rfc3161/`; `verification/rfc3161/README.md` gives the exact commands) ("Verification: OK", checked 18 Dec 2026, TSA certificate "DigiCert SHA256 RSA4096 Timestamp Responder 2026 1", chain to DigiCert Trusted Root G4). Each token timestamps the SHA-256 of a manifest file (the digest in the request equals the SHA-256 of the manifest); the manifest lists the files frozen.

| token | time stamp (GMT) | timestamped digest = SHA-256 of | files frozen (all re-hashed 18 Dec 2026: OK) |
|---|---|---|---|
| `f151/GEL-F151.tsr` (SHA-256 e59b20f0de22598d...) with `f151/GEL-F151.tsq` (d5b99aebe3d1ef1a...) | 9 Dec 2026 06:49:42 | `f151/GEL-F151.sha256`: 632688fd118575b0...3650e | transcription of No. 143 (GARV..2.2.4 f. 151r), `f151_transcription.txt` b94cd5ce3279d68a...; the two C02 scripts `decode_num.py`, `mesure_num.py`; the draft protocol `PROTOCOLE-C02-BROUILLON.md`. Frozen before the key was found. |
| `PREREG-C02.tsr` (fb6674f2cce4faf6...) with `PREREG-C02.tsq` (3d370aadbcf69477...) | 9 Dec 2026 07:43:08 | `PREREG-C02.sha256`: 0793e5fc5d5eddc6...b44d | `PROTOCOLE-C02.md` 43ea6766a075fb86..., the key tables (`clave1_minguerra_garv231.tsv`, the Presidency key), the transcription and numbers of Pasto No. 17 (`f231-055_*`), the held-out portion file, the scripts. Frozen before any number was decoded; the single measurement (`MESURE-C02.txt`, S = 0.994, best of 200 controls 0.091, PASS) was made afterwards. |

These dates agree with the two times already given in `validation_c02.txt` (06:49:42 and 07:43:08 GMT).

Not part of C02, listed so they are not mistaken for it (these two tokens are not committed here):
- `PREREG-C03.tsr` (9 Dec 2026 08:37:15 GMT, digest 82a1a30d...dc1c): protocol of the separate C03 test (another key, 1931 day key), not of this key.
- `PROTOCOLE-EXTENSION-ADDENDUM-0.sha256.tsr` (17 Dec 2026 23:38:28 GMT, digest = SHA-256 of `PROTOCOLE-EXTENSION-ADDENDUM-0.sha256`, verifies OK): addendum 0 and protocol of the extension scan. It does not cover the Of. No. 13 / No. 358 shuffled-key control (`PROTOCOLE-CLES-MELANGEES.md` has no token; see `GEL-TRANSCRIPTION.sha256` for its late hash).

Limits, said plainly: a token proves that the manifest existed at that time, not that its files are the ones in this repository, so the repository holds the manifests and the files named in them, copied byte for byte and laid out at the manifests' relative paths (the paths are relative to the contributor's folder), so that `sha256sum -c` passes from `verification/rfc3161/`. Missing, said plainly: no RFC 3161 token exists for the Of. No. 13 and No. 358 control (not documented as ever requested); the f. 55r transcription of Pasto No. 17 is covered only by the 07:43:08 token.

### Second reading of the images

Documented (all by Brice Dudout, by eye, one human reader; images at screen resolution; AGN DataViva images, not reproduced):
- 9 Dec 2026, C03 proofreading sheet (`../leticia1932/proofreading_c03.txt`): No. 359 doubts q14 ('8/' read 8) and q15 ('01' read 01 = s); recorded in "Transcription doubts" above. Reader not independent of the project.
- 17 Dec 2026, 21:44 UTC, reading sheet `leticia1932_clave1-1612b`: three signs, Of. No. 13 `{dirigióse}` (83), No. 359 `{reglamentos}` (one number, 4 and 1 joined), No. 358 `{cumplido}` (first character of '01' = 0). The sheet mixed 4 hidden control items; the reader got 4 of 4 right (threshold 3 of 4). The reader declared he did not know the expected result; the sheet's "not independent" default label was removed on that declaration. All three readings agree with the frozen transcription: no word changed (231/246 = 0.939 unchanged). This is a second look at three signs, not a second reading of the two added telegrams.

Status: partial (one person, 3 signs); full independent second reading not done.

Not documented / not done: an independent second reading of the full images of Of. No. 13 and No. 358 (and of the rest of the 246 words); the nine probable words other than the three above are not covered by any second reading; a reading by a person who has not seen the transcription. The 7 + 2 probable words stay probable until then. A re-read at higher zoom by an agent: not documented.

**27 Dec 2026, recount.** This was not a blind test: the README rule is older, but we decided to apply it to these two words after we saw the result, and nothing was hashed beforehand.
