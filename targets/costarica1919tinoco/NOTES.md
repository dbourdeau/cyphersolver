# costarica1919tinoco: Costa Rica, Tinoco government, "Telegramas en clave" (1919), the cipher clerk's working sheets

Status: in progress. **Key only, no new reading: the plaintext is the cipher clerk's own working sheets.** Class: not read (decoded, not read). Method: key recovered based on adjacent plaintext (the Spanish plaintext written on the same sheets by the clerk). The table of the digit-pair to syllable superencipherment is rebuilt and measured once on held-out pages; the numeric code book under the 5-digit groups is not recovered. No `reading_review` is recorded and none is claimed.

Credit: the Archivo Nacional de Costa Rica (ANCR) for the file CR-AN-AH-PREP-DPRES-EXPFTG-000093, "Telegramas en clave" (69 pages); the cipher clerk of the Costa Rican Foreign Ministry, whose name is unknown, for the plaintext written on the sheets. Table, transcriptions and measure: Brice Dudout with Claude agents. **No image is in this folder:** the ANCR images are private (no licence to pass on); transcriptions only, with the shelfmark.

## The document

ANCR, CR-AN-AH-PREP-DPRES-EXPFTG-000093, PDF of 69 pages (SHA-256 `77c928a891480ce56f36c35cfc067bd28b3bea357dab01c16c50256a0224cdcb`). Government of Federico Tinoco. Main addressee of the sheets: "Ferguardia, Washington" (R. Fernandez Guardia); also Macario Sagastume (Guatemala) and the minister in Paris.

- About 56 pages are working sheets: Spanish plaintext (usually in the right margin), two 5-digit groups written one above the other, and a group of five 2-letter syllables. About 215 lines.
- 8 pages are clear telegrams (pp. 3, 12, 23, 37, 57, 63, 66; p. 68 is a letter in English); p. 4 is a list of word equivalences ("Prensa = Presbiterio"), see `mask_words.tsv`; a few drafts have no numbers.
- **Date gap with the catalogue.** The catalogue dates the file "20 July - 9 August 1919". The headers of the sheets run from **18 June 1919** (for instance "26 de Junio 1919" on p. 5, "25 de Junio 1919" on p. 4, "24 Junio 1919" on p. 3) to 9 August 1919. Telegrams of 13-18 July sit on pp. 58-62. The catalogue range covers only the end of the file.

## The system (analysis)

1. A numeric code of 5-digit groups, about one word or phrase each; 00000 and 00001 act as filler. The code book is not identified.
2. Superencipherment: groups A (above) and B (below) are read in columns; each vertical pair (Ai, Bi) gives a 2-letter syllable through a table of 100 cells. Examples: 40 = am, 90 = li, 33 = ci, 30 = bu, 10 = su, 87 = ke. The 5 pairs of a line give 5 syllables.
3. Names are hidden by mask words beginning with O (analysis, from the plaintext beside them): Obuis = Nicaragua, Ocasf = Secretary of State of the United States, Ocaifobuis = President of Nicaragua, Ocaifobsol = President of the United States, Obel = Costa Rica, Ocaigoemic = the signature. See `mask_words.tsv`.

## How it was done

1. Prior art (read only, 19-20 Dec 2026): cyphersolver clone at `87f0c4ba` (18 Dec 2026, 22:55 UTC), no hit for EXPFTG, Sagastume or archivodigital; "Tinoco" only for Antonio Tinoco Escandon (AGN Mexico); "Costa Rica" only other targets. `gh` (open and closed pull requests, issues): nothing on this file. DECODE full text, checked in a logged-in browser on 20 Dec 2026: "Costa Rica" 0, "Tinoco" 0, "Nicaragua" 0. Web searches: no publication on this system. Cryptiana, Lasry/Biermann and Klaus Schmeh's blog were **not** searched site by site: weak check.
2. Protocol written and hashed **19 Dec 2026, 00:22:10 CET** before any table: SHA-256 `36e26076931d40a3aebf04b37c8785b512d836b35204df7d4415857fdf860887` (the French working file, not in this folder). It fixed the hypothesis (one table of 100 cells, independent of position and date), the held-out part (all lines of PDF pages 58-69, reserved before any table), the exclusions and the criterion: coverage >= 0.85, agreement >= 0.85 and >= best of 200 witnesses + 0.30; one measure.
3. Held-out transcription frozen 00:23:17 CET (`holdout_reading_A.tsv` before this folder's header lines: sha256 `73b590d70f4f42adf40cd8ef944941c65df847a54a88e068569fecbbb44af96c`). Training lines (pp. 1, 2, 5, 6, 7, 14, 16, 17, 18, 20, 39, 54; 422 positions) transcribed afterwards; table T = majority vote per pair, a tie leaves the cell empty; frozen 00:24:13 CET (training file `d790922d...a728c`, table `table_T.json` `eceb83c0f8fb25fdaea4c5855fc8f148384a720d4312752b152691afa555be16`): 97 cells of 100.
4. One measure, 00:24:19 CET (`scripts` of the working folder; the 200 witnesses are T with its syllables shuffled among the cells, seed 1919).

## Freeze: local only

The convention of pull request #1014 (the freeze manifest must have left the machine before the measurement) was **not respected**: the hashes above were written to local files only, and this pull request is their first public appearance. The measure is a locally frozen protocol, not a verifiable pre-registration. The files of this folder carry the same text as the frozen ones, but header comment lines were added, so their own hashes differ from those quoted above (`table_T.json` is byte-identical).

## Measure (one, 19 Dec 2026)

- Held-out pages 58-69, reading A: 154 positions, **coverage 0.981** (151), **agreement 0.881** (133/151); best of 200 shuffled tables **0.079**, mean 0.011. Criterion met.
- Robustness check with a second, blind reading (reader B, 20 Dec 2026): the same frozen table applied to reader B's digits and syllables for pp. 58-69: 153 positions, coverage 0.980, agreement 0.887 (133/150). This is **not a second measure** (the pages are the same, so they are spent); it checks that the result does not hang on one transcription. On the 398 positions of pp. 1-39 that reader B also read (partly the training pages, so informative only): coverage 0.995, agreement 0.912.
- Deviations from the protocol: the protocol dates pp. 58-62 "19 July - 9 August", yet their telegrams run 13-18 July (the part is defined by page numbers, so unaffected); the pair 38079/37910 appears twice in the held-out part (pp. 58 and 69) and was kept; two lines were left out (a cut group, pp. 59 and 62); reader A read both the training and the held-out lines.
- The 18 disagreements of reader A are mostly confusions of handwritten letters (p/f/s, r/s, a/d, l/t): probable reading noise, not shown. There are internal disagreements in training too (pair 10: su 9 / pu 3; pair 43: as 5 / ar 3).

## Reservations

- Both readers are models of the same family; no human has read the images (licence: private use). Reader B is blind (it saw neither the table nor reader A) but not independent of reader A in the sense of a different system.
- About 30 of reader B's lines are doubtful (glued corners on pp. 59 and 62, verso showing through on pp. 6, 38, 61, pen strokes, struck lines). The plaintext is often written in the margin and attached to a line by its height: uncertain on 11 pages.
- About 100 lines (pp. 8-13, 21-36, 40-56) are not transcribed. 3 cells of 100 are empty (06, 37, 74), some cells are thinly attested, and the syllable column shows that several cells give the same syllable (58 and 59 both give "et"; 59 rests on one training attestation and one held-out line disagrees).
- The measure tests the table, not a reading. No enciphered telegram without its plaintext has been identified in this file, so no new text is read.

## Replay

`python3 -I replay_tinoco.py` (standard library) checks the frozen `table_T.json` hash, applies `table_T.tsv` to `holdout_reading_A.tsv` and `holdout_reading_B.tsv` and prints coverage, agreement and the disagreements: 0.981 / 0.881 (reader A) and 0.980 / 0.887 (reader B). It does not replay the 200 witnesses. It is not named `replay.py` because `docs/_replay.py` expects a reading to compare with, and none is claimed.

## Files

`table_T.tsv` (the 100 cells with their attestations in reading A and reading B), `table_T.json` (frozen table and votes, byte-identical), `train_reading_A.tsv` (the 86 training lines of reading A that define T), `code_extract_clair.tsv` (training-page lines as read by reader B, with the Spanish plaintext), `mask_words.tsv`, `holdout_reading_A.tsv`, `holdout_reading_B.tsv`, `replay_tinoco.py`, `profile.json`, `SHA256SUMS`. Only text transcriptions of the plaintext written on the sheets, no image and nothing derived from an image.

## Remaining gaps

- the 5-digit code groups (about 430 with their plaintext on the sheets) are not turned into a lexicon - blocker: workable; needs the remaining pages (about 100 lines) and a second reader.
- no enciphered telegram without plaintext identified in this file - blocker: no-key-material; other "Telegramas en clave" files of 1917-1919 and the telegrams received from Washington may hold some.

## Escalation

- [x] siblings - the other pages of the same file were triaged; other expedientes of ANCR are not yet located.
- [x] clear-pages - the sheets themselves carry the plaintext; that is the source of the table.
- [n/a] known-keys - no other Costa Rican key of the period is known in this repository.
- [ ] print - no printed edition searched; Cryptiana, Lasry/Biermann and the Schmeh blog not searched site by site.
- [x] key-rebuild - table built by vote per pair, frozen, measured once.
- [n/a] retry - the table was not re-fitted after the single measure, by protocol.

## Next

Transcribe the remaining lines to complete the table and extract the code lexicon; locate enciphered Costa Rican telegrams of 1918-1919 without plaintext (ANCR, Fernandez Guardia papers, US interception files, FRUS); get a human second reader; measure on a part not used here with the freeze pushed before the measure.

Prepared with Claude agents.
