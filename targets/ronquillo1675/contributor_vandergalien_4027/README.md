# Pedro Ronquillo to the Marqués de los Balbases, Brussels, 9 March 1675

**Read in part: 1,832 of 2,018 cipher words (90.78%).** There are 186 unread words. Treating every tentative glyph identification as unread leaves 1,807 of 2,018 (89.54%). The edition does not meet Cyphersolver's 95% threshold (1,918 words). This is a candidate reading, not an externally confirmed decipherment.

The dispatch proposes coordinating three allied armies during the 1675 campaign: one in the Palatinate, one between the Meuse and Moselle and one of 45,000 men in Flanders. Ronquillo discusses protecting and drawing troops from strongholds, the need for a defensible frontier in a future peace, the Emperor's finances and the proposed arrangements with Denmark. He mentions letters from Regensburg (*cartas de Ratisuona*) reporting French tyranny and the burden of the crisis at Messina. The clear closing records an enemy convoy to Charleroi and expected French movements.

**Zenodo DOI:** [10.5281/zenodo.24965257](https://doi.org/10.5281/zenodo.24965257) (all versions; v1.0.0 is [10.5281/zenodo.24965258](https://doi.org/10.5281/zenodo.24965258)).

## Manuscript and texts

Pedro Ronquillo to Pablo Spínola Doria, marqués de los Balbases, Spanish ambassador in Vienna. Archivo Histórico Nacional, Diversos-Colecciones, 155, N.13, PARES unit 3688100, frames 33–43 (letter and signature; cipher on frames 34–43). [PARES description](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3688100) · [Images](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3688100) · [Cyphersolver catalogue 4027](https://cyphersolver.com/solve/4027.html).

- [Transcription](transcription.txt) and [literal, line-by-line A+B decryption](decryption.txt), covering the cipher passages.
- [Spanish reading](reading_es.md) and [English translation](translation_en.md) with clear-text context. Each numbered `[... Hnnnn: signs]` marks exactly one unread cipher word, identically in both languages. The remaining extent of the autograph postscript is unknown and explicitly marked; clear prose is provisional and excluded from the cipher count.
- [Key with sibling witnesses](key.json), [word ledger](words.tsv) (one row per cipher word, including the unedited output and sign positions), [count](count.json), and [transcription doubts](TRANSCRIPTION_DOUBTS.md).
- [Sources, prior work and image rights](SOURCES_AND_RIGHTS.md).

## Method and corrections

The syllabic nomenclator (System A) uses numbers, alphabetic groups, barred signs, whole-word codes and nulls. The starting key was reconstructed from five deciphered sibling dispatches, notably the marginal glosses on the Hamburg letter of 1 January 1675, PARES 3528993 frames 10–13. Credit to Brice Dudout for identifying the correspondence and independently recovering a related preliminary key from this letter ([issue #1215](https://github.com/dbourdeau/cyphersolver/issues/1215), [PR #1449](https://github.com/dbourdeau/cyphersolver/pull/1449), [merged integration #1457](https://github.com/dbourdeau/cyphersolver/pull/1457)). The other deciphered siblings used in the frozen key are:

- Brussels, 16 February (3528993, cipher 49–50, clear copy 56–57).
- Brussels, 25 March (3688100, cipher/gloss 63, clear copy 70–71).
- Brussels, 6 April (3688100, cipher 88–91, clear extract 92–97).
- Brussels, 13 April (3528993, cipher 84–85, clear extract 98).

Layer A is the frozen starting key (with the documented tilde form); Layer B contains corrected values witnessed in the siblings. The five target-inferred syllables of Layer C and its additional context rule are neither applied nor counted. The final transcription uses the pre-agreed glyph classifications where definite or likely; unresolved signs remain `?`. The glyph atlas and enlarged crops were used privately against the archive images. No images are redistributed.

The first Gemini edition reported 95.19%, which failed a Codex review. Claude adjudication proposed 95.49% after 347 sign corrections, but a blind Codex check confirmed only part of the proposed corrections. A further atlas-calibrated Gemini glyph pass independently classified the remaining 270 contested sites: 151 agreed with the corrections, 104 disagreed and 15 remained unread. The final conservative count is 90.78%. In particular, the final decode supports 45 thousand men and *cartas de Ratisuona*. The proposed *perdamos* does not match the final signs (`q_ 3 fe 53 mo`), so it is a hole.

The word ledger aligns the A+B literal output to the draft word divisions with the stated historical orthographic conventions. Only words whose aligned output agrees, with no unassigned letters after them and no unknown codes, are counted; conjectures, repairs and mismatches remain holes. The final text is an edited partial reading, not an automatic translation of every sign or an independent held-out validation. The glyph classifications were fixed locally before comparison with earlier proposals; no freeze timed by Cyphersolver's registry is claimed. The earlier first-pass random controls are not a measure of the final reading's word accuracy.

## Reproduce the edition

From a fresh clone, with Python 3.10+ and NumPy:

```sh
python3 -m pip install -r code/requirements.txt
python3 code/reproduce.py
```

This computes the literal A+B decryption, aligns it and the sure-only transcription against the word template, verifies the full word ledger and count, checks all counted Spanish words and checks the exact bilingual hole markers. It requires no archive scans or network access after installation. The word template is an alignment reference, not a reading: its unreproduced proposals are not accepted. The textual crop manifest and comparison records contain only this letter's observations.

## AI disclosure

Google Gemini supplied transcription, glyph atlas and final blind glyph classification. Anthropic Claude coordinated the work and adjudicated sign and key proposals. OpenAI Codex independently reviewed the first claim, blind-checked the proposed corrections, and prepared and replayed the edition. The tools checked the images and texts; no human specialist has examined each word. Craig Vander Galien directs the edition and takes responsibility for it.
