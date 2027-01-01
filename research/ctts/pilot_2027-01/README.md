# CTTS loop pilot, January 2027

Status: in progress. The protocol below was written on 1 January 2027, before any arm was scored.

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

## Files

`FIRST_PASS.md` prompt for arm B · `CORRECTING.md` what the person does · `score.py` the scorer, `test_score.py` its test ·
`build.sh` how the boxes were made · `make_project.py` labels to CTTS project · `project_lines.py` CTTS project to lines · `review_sheet.py` sheets for the corrector ·
`changes.py` what was changed, and that lines 7-12 were not · `corrected/` the changes and the corrected lines · `refs.py` Lasry's lines · `log.tsv` who did what, when. Images and CTTS projects are in
`research/ctts/projects/pilot_*` (git-ignored); the labels are copied here under `labels/`.
