# CTTS loop pilot, January 2027

Status: first round finished 1 January 2027, with a model as corrector. The decision rule was not met. A round corrected by a person
has not been run. The protocol below was written before any arm was scored; what was changed later is dated where it stands.

George Lasry suggested the test: does a model read a cipher better end to end, or when it transcribes into a CTTS
project, a person corrects a few signs there, and the model learns from those corrections? He reports that the
difference was "dramatic" in his own trials. Our four earlier CTTS projects (`research/ctts/README.md`: bordeaux1653,
marburg1635, it1583, tsnsj479) never measured the learning step. CTTS is used as it is.

## Documents

| folder | document | what is used | held-back reference |
|---|---|---|---|
| `pilot_saintluc` | BnF fr. 15572 f. 43r, 1586 | first 12 lines | Lasry's CTTS project (`targets/saintluc1586/lasry2022`) |
| `pilot_esp318` | BnF esp. 318 f. 122r, 1497 | first 12 lines | Lasry's CTTS project (`targets/esp318no95/lasry2021`) |
| `pilot_sabran` | BnF Baluze 155 f. 79r, 1631 (from "Sur le premier") | first 12 lines | Lasry's CTTS project (`targets/sabran1633/lasry2022`, image a2) |
| `pilot_mercoeur` | BnF fr. 15564 f. 78, 1587 | first 12 lines | none independent: see "Reference" |
| `pilot_visconti` | BnF fr. 3045 f. 28, 1528 | first 12 lines | none independent: see "Reference" |

Chosen for graphic signs, legible images and a date from 1497 to 1631. All five have been deciphered already, so the pilot
measures transcription; it cannot show that the loop opens an unread cipher.

Lines 1-6 (bands 1-2) are the **correction lines**. Lines 7-12 (bands 3-4) are the **held-out lines**: no one corrects
them until every arm is finished, and only they are scored.

## Arms

All arms use the same model, started fresh. No arm may open `targets/`, `docs/` or the web, or be told the key, the language,
the sender or any earlier reading.

- **A, end to end.** Gets the plain page image, transcribes it in its own notation and deciphers it. No boxes.
- **B, first pass.** Labels numbered candidate boxes, in shape-only notation (`FIRST_PASS.md`). Written as a CTTS project.
- **C, loop.** Labels the held-out lines again, given the correction lines as the person left them, and the list of changes.
- **D, control.** The same as C, except that the correction lines are the model's own, uncorrected. C minus D is the effect of
  the corrections; B minus D is the effect of a second look.

The person corrects lines 1-6 in CTTS for at most 20 minutes a document. Who, and the minutes, go in `log.tsv`.
A second round of corrections (on lines 7-9, scored on 10-12) is run only if C beats D.

**Changed on 1 Jan 2027, before arms A, C and D were run: this round was corrected by a model, not a person.** At Daniel
Bourdeau's request Claude Opus 5.6 made the corrections, working in the CTTS window by computer use. This round therefore
tests a careful second review in CTTS. It does not test Lasry's point, which is about a person's corrections. The corrector
had earlier seen decipherments or readings of parts of all five documents, and the first lines of Lasry's Sabran
transcription; it judged by shape, but was not blind.

| | boxes changed | signs changed in lines 1-6 | of signs |
|---|---|---|---|
| Saint-Luc | 13 | 9 | 194 |
| Espagnol 318 | 10 | 1 | 240 |
| Sabran | 1 | 1 (a name only, `b` to `6`) | 198 |
| Mercoeur | 1 | 1 | 215 |
| Visconti | 12 | 7 | 263 |

The other box changes confirm a doubtful label (`?x` to `x`) or redraw a box. Lines 7-12 are unchanged. With one sign changed in
each of three documents, arms C and D get almost the same input there, so a difference between them in four of five documents
would be mostly chance: this round has little power to meet the decision rule.

## Measures

1. **Sign error rate** on lines 7-12: (wrong + missing + extra signs) / signs in the reference, by `score.py`. The notations
   differ, so the scorer learns which of our types answers to which reference type. Two of our types may answer to one reference
   type (reported as "extra types"), never the reverse: a merged pair of signs is counted as errors.
   Strokes that only fill out the end of a line are dropped (added after the first passes, before any scoring).
2. **Decipherment.** A fresh model per arm gets only that arm's transcription and recovers the key. Reported: share of signs
   given the value of the reference key, and share of words read under the README read bar.
3. **Plausibility and completeness**, 0-100 each, by a model that did not do the decipherment and is not told the arm.
4. **Cost:** the person's minutes and the number of changes.

**Reference.** For the first three, Lasry's CTTS project. It was corrected while he was solving, so it is good but not
error-free. For Mercoeur and Visconti a person corrects lines 7-12 after all arms are finished; that reference starts from
arm B's boxes and so favours B, C and D over A. Results for the two groups are reported apart.

## Decision rule

The loop goes into the standard workflow for graphic-sign ciphers if, on the held-out lines, C has a lower sign error rate than D
in at least four of the five documents, and the pooled difference is at least 2 percentage points with a 95% interval
(lines resampled) above zero. Otherwise the README's present wording stands. Five documents can show a large
effect, not a small one.

## Results, first round (1 January 2027)

**The corrections did not show a benefit, and the rule was not met.** C was below D in three documents of five and level in the
other two; the pooled difference was 1.4 points, under the 2 required. This round says nothing about a person's corrections.

### 1. Sign error rate, lines 7-12 (`scores.tsv`)

| | signs | A plain page | B first pass | C corrected lines | D uncorrected lines |
|---|---|---|---|---|---|
| Saint-Luc | 190 | 5.3% | 5.8% | 4.2% | 5.8% |
| Espagnol 318 | 230 | 1.7% | 5.2% | 5.2% | 6.5% |
| Sabran | 206 | 1.5% | 1.9% | 1.5% | 2.9% |
| **pooled, Lasry's reference** | 626 | **2.7%** | 4.3% | 3.7% | 5.1% |
| Mercoeur, own reference | 253 | 10.7% | 11.1% | 10.3% | 10.3% |
| Visconti, own reference | 241 | 6.6% | 7.1% | 7.1% | 7.1% |

Lasry's reference, 95% intervals from resampled lines: D minus C +1.4 points (+0.2 to +2.9); B minus C +0.6 (-0.6 to +2.0);
B minus D -0.8 (-2.0 to +0.3); B minus A +1.6 (+0.3 to +2.9).

- **The gain cannot be traced to the corrections.** In Saint-Luc it is three signs (two abbreviation marks, one `phi`), and no
  correction concerned either shape. In Sabran the only correction was a name. The interval counts chance between lines, not
  chance between runs, and each arm was run once.
- **A second look without corrections did not help** (D is no better than B).
- **The plain page did best** on Lasry's references. In Espagnol 318 the three box arms have 10 to 14 extra signs each, A has 2.
- The Mercoeur and Visconti references (`refs_own/`) are this project's earlier transcriptions, made with the decipherment in
  view and not checked by an outside person. They replace, for this round, the person's correction the protocol asked for.

### 2. Decipherment: share of the known reading's letters recovered, lines 1-12 (`decipher_scores.tsv`)

| | A | B | C | D |
|---|---|---|---|---|
| Saint-Luc | 60.4% | 0%; second run 89.1% | 85.5% | 88.6% |
| Espagnol 318 | 97.7% | 98.8% | 97.7% | 97.9% |
| Sabran | 91.3% | 92.7% | 95.7% | 94.9% |
| Mercoeur | 89.0% | 87.1% | 90.9% | 91.1% |
| Visconti | 95.8% | 95.0% | 96.2% | 95.6% |

- **One run per arm is too few on a hard text.** The first run on Saint-Luc B found no language. B and D differ there in 9 of 378
  signs, so a second run on the same B transcription was added, after that result was seen: 89.1%. Both are reported.
- C and D are within about 3 points everywhere, in both directions.
- In arm A one model both transcribed and deciphered, so its figures also carry that difference.
- Measured otherwise than planned: letters of the known reading, not signs given the reference key's value and words read. The
  notations differ by arm, and several decipherments have no word division. These figures are not the README read bar.
- Known readings: Lasry's for the first three, this project's own for Mercoeur and Visconti.

### 3. Plausibility / completeness, by blind readers (`reader_scores.tsv`)

| | A | B | C | D |
|---|---|---|---|---|
| Saint-Luc | 12 / 15 | 91 / 88 (second run) | 58 / 62 | 68 / 62 |
| Espagnol 318 | 93 / 92 | 92 / 88 | 82 / 78 | 82 / 82 |
| Sabran | 94 / 95 | 94 / 95 | 95 / 96 | 93 / 92 |
| Mercoeur | 77 / 74 | 70 / 75 | 90 / 92 | 88 / 88 |
| Visconti | 68 / 75 | 62 / 62 | 64 / 66 | 66 / 68 |

Four readers, five texts each, never two versions of one document, so differences between readers are mixed into a row. C and D
are again about equal. A text that is 85% right scored 58 and one 89% right scored 91: how far the decipherer tidied the text
(words divided, unread signs filled) weighs on the score as well as how right it is.

### 4. Cost

Corrections: 13 minutes with CTTS open, 19 signs changed, the review before them not timed. Model runs: 5 (A), 5 (B), 10 (C, D),
16 decipherments, 4 readers.

### Limits

- The corrector was a model and not blind. Only 19 signs were changed, one each in three documents.
- Every agent is given this repository's instructions and memory index automatically. They hold no keys, but name many documents.
  The agents' logs were searched for any file opened outside their folder: none found.
- All five letters had been deciphered before; the model may have met some of the texts.

### What a second round needs

A person correcting lines 1-6, ideally on documents where the first pass is worse than these (2 to 6% leaves little to correct);
several runs of C and D per document; and a person's correction of lines 7-12 of Mercoeur and Visconti.

## Files

`FIRST_PASS.md` prompt for arm B · `CORRECTING.md` what the person does · `score.py` the scorer, `test_score.py` its test ·
`build.sh` how the boxes were made · `make_project.py` labels to CTTS project · `project_lines.py` CTTS project to lines · `review_sheet.py` sheets for the corrector ·
`changes.py` what was changed, and that lines 7-12 were not · `corrected/` the changes and the corrected lines · `refs.py` Lasry's lines · `log.tsv` who did what, when ·
`SECOND_PASS.md` prompt for arms C and D · `PLAIN_PASS.md` arm A · `DECIPHER.md` the decipherment test · `READER.md` the readers · `arm_folders.py`, `arm_lines.py`,
`reader_folders.py` folders in and lines out · `arms/` each arm's lines 7-12 (`_A_all`: all twelve) · `score_arms.py`, `score_decipher.py` write the two score
tables · `decipher/` every decipherment · `readers/`, `reader_key.json`, `reader_scores.tsv` the readers' scores. Images and CTTS projects are in
`research/ctts/projects/pilot_*` (git-ignored); the labels are copied here under `labels/`.
