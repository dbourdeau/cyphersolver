# Jefatura civil y militar del Amazonas: cipher telegrams of the Leticia crisis in the 1931 day key, Sept-Nov 1932 (from catalogue 1526)

Status: read (maintainer review, 9 Dec 2026, round 28). The 1931 Sección I day key: the 17 telegrams of GARV..2.2.4
(4 Nov 2026) and ten more of GARV..2.3.1, 2.3.2 and 2.4.1 (lot 2, 9 Dec 2026), 1306 of 1340 cipher words (0.975, probable
words counted as holes). The other keys of the 9 Dec 2026 pull request have their own folders (one key, one entry):
`leticia1932_clave1` (Clave No. 1: No. 143, Pasto No. 17, Tunja No. 359), `leticia1932_clave2` (Clave No. 2) and
`leticia1932_presidencia` (the Presidency key).

Contributed by Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents, building on Daniel Bourdeau's vetting of 28 Oct 2026:
he transcribed the key (`research/latam_vetting/1526_key_garv114.tsv`) and read ff. 149 and 153 first (`1526_sample.txt`).
Text only: the DataViva images carry no explicit licence and are not reproduced.

## Documents

AGN Colombia, Archivos Privados, Fondo General Amadeo Rodríguez Vergara, Asuntos militares, CO.AGN.AP.GARV..2.2.4, ff. 85-177
(DataViva 68e57156a1660dc4d1aa35ed). Seventeen cipher telegrams read here (copies counted once), Bogotá <-> Puerto Asís,
9-27 Sept 1932. Cipher telegrams between the Ministry of War in Bogotá and Gen. Amadeo Rodríguez Vergara, civil and military chief of the Amazonas, at Puerto Asís, 9-27 September 1932, the first weeks after the Peruvian seizure of Leticia (1 Sept 1932): ammunition from Bofors, the gunboats Cartagena, Santa Marta and Barranquilla, the state of the troops (499 men, corrected to 599), the move to Caucayá, the passage of Güepí, the Napo and the risk of a conflict with Ecuador, Peruvian reinforcements to Loreto, censorship of soldiers' letters.

Five of them have a contemporary clear text in the same file (f. 117 for No. 57, image Folio_127Recto for No. 83, f. 137 for
No. 110, f. 139 for No. 12599, f. 157 for No. 12.441) and f. 141 carries a pencil gloss of its last sentence: for those, this is a
verification of the period decipherment, not a new reading. The other eleven have no decipherment in the file.

## Split by key (9 Dec 2026, round 28)

The pull request of 9 Dec 2026 (PR #1565, Brice Dudout) added telegrams in four keys to this folder. They were split so that
each key has its own folder: this folder keeps the 1931 Sección I day key. Moved: No. 143 (f. 151r), Pasto No. 17 and Tunja
No. 359 with the War Ministry's Clave No. 1, its validation C02 and scripts (`../leticia1932_clave1/`); the nine telegrams
in Clave No. 2 with its key and script (`../leticia1932_clave2/`); the Presidency key of 7 June 1932, the Ramírez key of
21 June and the six Presidency telegrams (`../leticia1932_presidencia/`). The lot 2 reading files were split section by
section (`reading_lot2.md`, `reading_lot2_marked.txt`, `translation_lot2.md`, `decryption_lot2.txt`); No. 181 (Clave No. 2)
and its repeat No. 189 (1931 key) appear in both translations. `proofreading_c03.txt` stays here and also covers No. 359.

## System and key

Sección I key of 31 Jan 1931 (GARV..1.1.4 f. 44r; rules f. 43r): seven simple-substitution alphabets, one per weekday, vowels to
vowels; day name and D (forwards) or R (reversed) in clear at the head. All telegrams seen are D. f. 134 is headed "Martes D" but
enciphered with the Lunes alphabet; ff. 109, 141, 170 have no heading (Lunes, Lunes, Martes). Many keying or transmission slips
(b/h, i/e/a, dropped letters). `key_garv114_f44.tsv` is Daniel's transcription, confirmed independently.

The other keys found in the fonds are described in their own folders (see Split by key).

## Validation

`validation.txt`: one pre-registered measurement on a held-out telegram (No. 82, 661 letters): characters 0.977, words 0.854,
against 0.381 / 0.039 for the best of 200 permuted keys.

`validation_c03.txt` (9 Dec 2026): the 1931 key (Daniel Bourdeau's transcription, unchanged) frozen with the protocol, a
telegram of another file (No. 170, GARV..2.3.1 ff. 41r-43r, 1282 cipher units) and its contemporary clear (ff. 44r-46r), hashed
and timestamped (DigiCert, 08:37:15 GMT) before the key was applied. One measurement: S = 0.989 against 0.351 for the best of 200
permuted keys: PASS. A second telegram with its clear (No. 468, 2.4.1 ff. 26r/27r) agrees at 0.983 (descriptive). The timestamp
token is kept by the contributor; it is not in the repository. (The key itself is a contemporary key sheet, so the test
checks the transcription of the key and of the telegram, not a recovered key.)

## Reading

`transcription.txt` (all telegrams, in order), `decryption.txt` (mechanical, per telegram), `reading.md` (Spanish, marked, with
the count per telegram), `translation.md` (English). 787 cipher words: 759 certain, 24 probable, 4 unresolved = 99.5%.
f. 138 was transcribed for this pull request; the other transcriptions date from the reading session.

Lot 2 (9 Dec 2026) in this key: `decryption_lot2.txt`, `reading_lot2.md`, `translation_lot2.md`, count in
`reading_lot2_marked.txt` (`scripts/compte_c02.py`): ten telegrams, 553 words, 547 certain, 6 probable.

Count for the target (maintainer recount, 9 Dec 2026), probable and unresolved words as holes: GARV..2.2.4 759 of 787, lot 2
547 of 553, together 1306 of 1340 = 0.975: read. The contributor's 99.5% (and 99.4% over all keys) counted probable words as read.

## Remaining gaps

- Four unresolved words of the GARV..2.2.4 telegrams (zeffe f. 107, pascama f. 153, hsla f. 159, gixhtlo f. 170) - blocker: illegible; keying or transmission slips, f. 159 to re-read at full resolution.
- 30 probable words (24 in GARV..2.2.4, 6 in lot 2), two or more letters corrected from keying slips - blocker: illegible; slips of the telegraphists, no second copy for most.
- One unresolved group of the extension, f. 11r: ppmi = ccya, right after the name {Orrantia} - blocker: no reading; decoded the same in both passes, no Spanish word at one letter; perhaps a name, a title or an abbreviation, not guessed.
- Groups found after the measurement in the extension (five, marked † in `reading_ext1.md`) are outside the measurement; {región} and {voltímetro} among them are probable (one blotted or overstruck sign each).

Also open, not blocking: the historiography of the Colombia-Peru war has not been searched beyond the catalogue's searches of 3 Nov.
Telegrams in the other keys are listed in their own folders.

## Escalation

- [x] siblings: the file's other telegrams were read; GARV..2.2.1, 2.3.1, 2.3.2, 2.4.1 and 3.1.4 opened on 9 Dec 2026; the 1931-key
  telegrams found there are read here, the others are in their own folders.
- [x] clear-pages: contemporary clear texts used as checks (ff. 117, 127, 137, 139, 157; gloss f. 141; No. 170 ff. 44r-46r; No. 468 f. 27r).
- [x] known-keys: the Sección I key of 1931 (GARV..1.1.4 f. 44r); GARV..1.1.4 ff. 33r-46r seen in full, no other key there.
- [x] print: no edition or study of these telegrams found (catalogue, 3 Nov 2026).
- [n/a] key-rebuild: not needed; the key is a contemporary key sheet.
- [x] retry: every unresolved or probable word re-decoded with the frozen key and regraded (reading.md; lot 2 proofread by Brice Dudout).

## Transcription doubts

- twelve doubtful signs of lot 2 in this key (q01-q09, q11-q13 of proofreading_c03.txt; blots, over-strikes, handwriting) - read: as in proofreading_c03.txt; checked: image (Brice Dudout, by eye), decode; six confirmed (q01-q03, q05, q06, q08), five corrected (q04, q07, q11-q13), one over-strike in No. 468 (q09, 'cincuenta') left as two superposed signs (the clear f. 27r has 'cincuenta'). Of the fifteen signs in the file, q10 is in Clave No. 2 (leticia1932_clave2) and q14-q15 in Clave No. 1 (No. 359, leticia1932_clave1); over all fifteen: six corrected (q04, q07, q11-q14), one made probable (q15).
- No. 170 f. 41r k -> x ('encanto llevando') - read: x; checked: image (Brice Dudout), decode, contemporary clear ff. 44r-46r; the frozen held-out transcription keeps k.
- GARV..2.2.4 doubtful letters marked ? in transcription.txt - read: as in reading.md; checked: image (contributor's agents, 4 Nov 2026), decode; not re-checked in the review (images not reproduced).

## Prior work

Daniel Bourdeau: key and sample reading (above); catalogue verdict "open" ("key lookup"). No publication found (catalogue, 3 Nov
2026: DECODE, Cryptiana, Lasry, FRUS 1932 vol. V, web searches). Contemporary clear texts for five telegrams, as listed. Checked again on 9 Dec 2026: catalogue 1526 (as of 27 Nov) lists No. 143 as
open and GARV..2.2.1, 2.3.1, 2.3.2, 2.4.1 as not worked; no other pull request or issue on 1526, Leticia or GARV.

## Lot 2 (9 Dec 2026): the 1931 key tested against a contemporary clear; ten more telegrams in this key

- GARV..1.1.4 ff. 33r-46r seen in full: the 1931 Sección I key (f. 44r, rules f. 43r) is the only key; the rest are Law 5 of 1931
  and decrees 492, 868, 761 of 1931. GARV..2.2.4 (lot 2) is the same set of images as before: nothing new.
- Test C03: see Validation.
- Read in the 1931 key: Nos. 170, 174, 182 (Martes), 189, 383, 446, 463, 468, the handwritten Viernes telegram of 7 Oct (2.3.1 f. 22r)
  and Diago's No. 306 (2.3.2 f. 92r): 553 words, 547 certain, 6 probable. No. 189 repeats No. 181 (Clave No. 2, leticia1932_clave2)
  word for word; No. 468 agrees with its clear f. 27r (0.983).
- Not cipher: 2.4.1 ff. 5r, 9r, 20r, 21r (clear).
- Twelve doubtful signs in this key proofread by Brice Dudout on 9 Dec 2026 (proofreading_c03.txt, q01-q09 and q11-q13; the other three of the fifteen are in Clave No. 2 and Clave No. 1).

## Extension (18 Dec 2026): two more pieces in the 1931 key, read in part

Two pieces of the fonds never decoded before, `GARV..2.2.1` f. 7r (Florencia, 7 June 1932, Col. Rodríguez to Gen. Balcázar, heading "CLAVE MIERCOLES D") and `GARV..2.3.1` f. 11r (no. 83, El Encanto, October 1932, heading "Sábado D"). The key file is not changed; the alphabet of each piece is the one named in its clear heading, with no other day tried. Two independent transcription passes (same agent, second pass made without reopening the first); only the groups identical in both are decoded, the others are listed (`verification/ACCORD_*.md`). No group falls outside the key.

- Read: 90 cipher groups, 77 certain, 7 probable, 6 unresolved = 0.856 (probable and unresolved as holes): `reading_ext1.md`, `translation_ext1.md`, `decryption_ext1.txt`, `transcription_ext1.txt`. State: read in part. These two pieces are not added to the 1306 of 1340 of the paragraph above, left to the maintainer.
- Found after the measurement (18 Dec 2026, on the maintainer's review of PR #2651), marked † in `reading_ext1.md` and `translation_ext1.md`, not in the measurement and not in the count above: five of the six unresolved groups, decoded with the same day alphabets and key file. f. 7r: usxquole (pass 2) = empleado, uzxquole (pass 1) = erpleado, one letter off, certain; xuz?evoq = per?onal = personal (one blotted sign, only Spanish word), certain; ?umaev = ?egion = {región} (first sign blotted; legión is also a word), probable; coeonos = colonos (one letter), certain. f. 11r: bidqolayku?bokha = mande volti?metro, mande certain, {voltímetro} probable (the passes disagree on one or two overstruck signs). With them, reported apart: 80 certain, 9 probable, 1 unresolved of 90 = 0.889; still read in part.
- Control (`validation_ext1.txt`): protocol and addendum hashed and RFC 3161-timestamped before the transcription; one measurement per piece against 2,000 permuted day alphabets: f. 7r observed -2.068, best witness -4.083, 0 witnesses at or above; f. 11r observed -3.219, best witness -4.117, 0 at or above; criterion (best witness + 0.30) met for both. No contemporary clear text, no held-out portion: the control shows that transcription and key give continuous Spanish, not the word-by-word reading.
- Scripts: `scripts/outils_1931.py` is hashed in `verification/GEL-TRANSCRIPTIONS.sha256` and in the timestamped `verification/PROTOCOLE-EXTENSION-ADDENDUM-0.sha256`, so it is kept as frozen, with the author's local paths for KEY and the corpus. `scripts/run_outils_1931.py` runs it from the repository: KEY relative to the script, outputs in a scratch folder (nothing under `verification/` is written), each output compared with its frozen copy. Corpus of the measurement: 13 public-domain Project Gutenberg books (ids 14307, 16082, 17013, 22899, 24601, 26947, 52795, 53413, 54283, 57982, 68154, 71339, 73064), letters a-z, 4,756,570 letters, SHA-256 c2c3b3ec...58ba; rebuilt by the runner from local copies (`--gutenberg-dir`) or from gutenberg.org (`--fetch`); `--corpus es-modern` uses the `lang/` model instead (not the corpus of the measurement). Checked on 18 Dec 2026: compare and decode of both pieces and the measurement of both pieces reproduce the frozen files exactly.
- Limits: second pass by the same agent, no second reader; the two pieces had been glanced at (first groups, by eye) in a triage before the protocol; credit for the earlier work: Brice Dudout.
- Prior work checked on 18 Dec 2026: no reading of GARV..2.2.1 f. 7r or GARV..2.3.1 f. 11r in the clone (d26954b5) or in open pull requests.

## Maintainer review (9 Dec 2026, round 28)

- PR #1565 (four commits by Brice Dudout) integrated, then split by key (see Split by key): a folder holds one key.
- Read share recounted by words with probable words as holes, per key. This folder: 1306 of 1340 (0.975), read; it was "read in
  part" only because No. 143 was open, and No. 143 is now in leticia1932_clave1.
- The C03 test is a check of the transcriptions against a contemporary clear (the key is a period key sheet); its RFC 3161 token
  is not in the repository. The ten lot-2 readings were read as sentences from reading_lot2.md and translation_lot2.md; the
  DataViva images are not reproduced and were not compared here.
