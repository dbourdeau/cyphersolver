# Reader exam on the decipherer's hand (letters 1 and 2), 18 Dec 2026

Why: four blind readings of letter 3's German by AI readers failed at the same ten places. Before trusting any
reader there, readers were examined on the same clerk's hand where the answer is known: 41 lines of the German
decipherments of letters 1 and 2 (fol. 1r and 3r), whose text is secure (the cipher key above each line gives it
independently, and Hurter printed both letters in 1853). Only a reader that passed would read letter 3. None passed.

Done by an AI agent of ours (Claude Opus 5.5) with four blind helpers (Claude Opus 5.5, one per fold, run one after
another). The plan, the ground truth and the scoring scripts were hashed in `EXAM_PLAN.sha256` before any reader
read an exam line (a local hash, not a timestamp; the order rests on local file times).

## Result
| reader | character error | words right | short words (2-6 letters) | pass mark |
|---|---|---|---|---|
| (a) handwriting model as downloaded | 0.214 | 0.524 | 0.615 | fail |
| (b) the same model fine-tuned per fold on the other folds' lines | 0.189 | 0.566 | 0.648 | fail |
| (c) blind AI readers given the other folds' lines and text as examples | 0.208 | 0.545 | 0.577 | fail |

Pass mark, set before the run: words ≥ 0.90, short words ≥ 0.90, character error ≤ 0.08, pooled over held-out lines
(286 scored words, 213 short). `python3 summarise.py` reproduces every figure here and in the target's NOTES from the
files in this folder (no images or model needed); it also gives accuracy by letter height and ink contrast (no clear
dependence), by word length, and the words all three readers miss.

## Files
- `EXAM_PLAN.md`, `EXAM_PLAN.sha256`: the plan (readers, folds, measures, pass mark) and the hashes taken before the
  run. `shasum -a 256 -c EXAM_PLAN.sha256` checks them.
- `exam/EXAM_GT.tsv`: the 41 lines (image, position, struck-word masks, text as the ink has it);
  `exam/GT_NOTES.md`: how the text was checked, and where Hurter's print departs from the ink.
- `scripts/`: `cut_lines.py` (cuts the lines from the archive images), `trocr_common.py` (loads the model from its
  safetensors file only and reads with beam search), `run_zeroshot.py` (reader a), `finetune.py` (reader b; recipe
  fixed in the plan), `score.py` (the measures, hashed with the plan) and `score_exam.py` (applies them; written before the run but not
  in the hashed set), `helper_to_tsv.py` (maps the helpers'
  readings to line ids), `explore_halves.py` (an exploratory run after the verdict: each long line read in two halves).
- `results/`: each reader's raw output (`reader_a_zeroshot.json` with 8 beams per line, `reader_b_finetuned.json`
  and `b/` with per-fold outputs and training logs, `reader_c_helpers.tsv`), the score files written at the time
  (`reader_*_score.json`), and per-line and per-word tables (`*_lines.tsv` with letter height and ink contrast,
  `*_words.tsv`); `helper_key.json` maps the helpers' neutral file names to line ids.
- `helper/`: the brief each helper received (`BRIEF_TEMPLATE.md`; FOLDER was the helper's own folder) and, per fold,
  the example text it was shown (`EXAMPLES_TEXT.tsv`) and its reading (`READING.tsv`).
- `RESULTS.md`: the exam agent's report as written on the day, with a note at its head; figures marked [†] there are
  from the exam run and no committed script reproduces them, and where `summarise.py` gives the same figure it
  supersedes them. In particular: it gives 22 places where
  two or three readers agree against the ground truth (and 0.64 if all were credited); the rule behind that count was
  not recorded. `summarise.py` counts any two of the three readers giving the same folded word: 39 places (all three
  at 9; the blind AI reader with one of the two model runs at 5; the two model runs are not independent of each
  other), 0.70 if all were credited to the best reader. Either way no reader comes near the mark.
- `model_listing.json`: the model repository's file listing at the revision used.

Not here: no image, line crop or model weight is in this folder.

## Rerunning it
1. Images: fetch images 3 and 7 of the archive record (Haus-, Hof- und Staatsarchiv, Wien, Hausarchiv, Familienakten
   2-3, archive information system ID 3483953) as in `../../sources.md`:
   `https://www.archivinformationssystem.at/getimage.aspx?veid=3483953&deid=10&sqnznr=3&width=6000` (and `sqnznr=7`).
   Save them as `img03.jpg` and `img07.jpg` (3723 x 4965 pixels each; SHA-256 of our copies `c5e6e7ef...be874b` and
   `dbf49ace...35f1`). Cut the lines: `python3 scripts/cut_lines.py exam/EXAM_GT.tsv <image_dir> lines/`.
2. Model: the open handwriting model `dh-unibe/trocr-kurrent-XVI-XVII` (Kurrent of the 16th-17th centuries, MIT
   licence), revision `c599751f3f93fc80542aa0f4082ecaff0dd952bf`. Fetch `model.safetensors` (1,335,747,112 bytes,
   SHA-256 `dfb88d0a11fecc1fb92152a9d435e16c787bb6190c4995f277e4dfeb2976d065`, the hash in the repository's own
   listing) and the small files `config.json`, `generation_config.json`, `preprocessor_config.json`,
   `tokenizer_config.json`, `special_tokens_map.json`, `vocab.json`, `merges.txt`
   (`https://huggingface.co/dh-unibe/trocr-kurrent-XVI-XVII/resolve/<revision>/<file>`). The pickle files
   (`pytorch_model.bin` and the training state) are not needed and were not used. `scripts/trocr_common.py` looks for
   the files in `../../../sources/raw/trocr_kurrent_2026-12-18/` from `scripts/` (that is,
   `targets/prague1611/sources/raw/trocr_kurrent_2026-12-18/`, never to be committed); `trocr_common.load(<dir>)`
   takes another folder. Used with Python 3.12, torch 2.16.0 and transformers 5.27.1.
3. Reader (a): `python3 scripts/run_zeroshot.py lines/ results/reader_a_zeroshot.json`. Reader (b):
   `python3 scripts/finetune.py exam/EXAM_GT.tsv lines/ <fold 0-3> results/b/`, then join the four folds. Score:
   `python3 scripts/score_exam.py exam/EXAM_GT.tsv <reader file> <label> lines/`. Beam search is deterministic; the
   fine-tuning is seeded (1611) but may differ slightly by hardware.
