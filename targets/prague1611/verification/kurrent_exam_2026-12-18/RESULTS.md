# Kurrent reader exam: results as they fell (kurrent_exam_2026-12-18, Claude Opus 5.5)

> **Note added 18 Dec 2026 when this record was packaged (AI agent of ours, Claude Opus 5.5), after an independent
> cold check.** This is the exam agent's report as written; its text is not changed. Figures marked [†] are from the
> exam run and are not reproduced by any committed script; `summarise.py` reproduces the others. Where `summarise.py`
> gives a figure for the same thing, it supersedes the marked one: word-length shares 2-3 letters 0.67-0.75, 4-6
> letters 0.49-0.55, 7 and more 0.31 (zero-shot) / 0.33 / 0.45; training loss 3.44-4.18 at epoch 1 to 0.08-0.14;
> held-out diagnostic 0.17-0.39 after epoch 4 (0.17-0.34 after epoch 8); 39 places, not 22, where two or three
> readers agree against the ground truth, and 0.70, not 0.64, if all were credited. The letter 3 line measures, the
> leaf size and the pixels-per-millimetre estimate come from crops in the working folder that are not committed. The
> plan's hash file has no outside timestamp: the order of plan and run rests on local file times. `score_exam.py`
> applies the hashed measures but was not itself in the hashed set.

Plan frozen 19 Dec 2026 00:07 UTC (`EXAM_PLAN.sha256`). Pass mark: word accuracy ≥ 0.90, short-word (2-6 letters)
accuracy ≥ 0.90, CER ≤ 0.08, pooled over held-out lines.

## Reader (a): Bern model as downloaded (all 41 lines; 286 scored words, 213 short)
CER 0.214; word accuracy 0.524; short-word accuracy 0.615; within PREREG tolerance 0.650. **Fail.**
By fold: CER 0.189 / 0.185 / 0.202 / 0.298. Files: `results/reader_a_zeroshot.json` (8 beams per line),
`results/reader_a_zeroshot_lines.tsv`, `_words.tsv`, `reader_a_score.json`.

## Reader (b): Bern model fine-tuned per fold (each line read by the model trained on the other three folds)
CER 0.189; word accuracy 0.566; short-word accuracy 0.648; within tolerance 0.703. **Fail.**
By fold: CER 0.172 / 0.158 / 0.164 / 0.283. Against reader (a): CER 0.214 → 0.189, words 0.524 → 0.566: a small gain.
Training loss fell from about 3.6 [†] to 0.08-0.14 while the held-out diagnostic (beam 4, logged only) stayed at 0.17-0.34 [†]
after epoch 4: the model memorised its 29-31 training lines and learned little that carries to unseen lines (overfits).
Memory: peak footprint 4.95 GB per run (micro-batches of 1, gradients accumulated to the planned batch of 4; the
first attempt at batch 4 hit the 5.1 GiB cap and was rerun this way: an implementation change, not a recipe change).
About 35 s of training per fold on mps. Files: `results/b/`, `results/reader_b_finetuned.json`, `reader_b_score.json`.

## Reader (c): Opus helpers reading blind (four fresh helpers, one per fold, run one after another)
CER 0.208; word accuracy 0.545; short-word accuracy 0.577; within tolerance 0.689. **Fail.**
By fold: CER 0.191 / 0.200 / 0.181 / 0.274. Fine-tuned model (b) against this baseline: CER 0.189 v 0.208, words
0.566 v 0.545, short words 0.648 v 0.577 — slightly better, nowhere near the mark. On long words (7+ letters) the
helpers are best (0.45 v 0.33 fine-tuned, 0.26 zero-shot [†]). Files: `helper/fold*/report/READING.tsv`,
`results/reader_c_helpers.tsv`, `reader_c_score.json`.

## Verdict: no reader qualifies
All three fail all three conditions by a wide margin (best word accuracy 0.57 against 0.90; best short-word 0.65
against 0.90; best CER 0.19 against 0.08). By the plan, no reader reads letter 3.
Check on our own ground truth: 72 of 286 words are missed by all three readers; at 22 [†] of them two or three readers
agree with each other against the ground truth (e.g. ein/in, ewig/wenig, vill/will, behandelt/verhandelt, jezt/
jetzt). Some of these may be ground-truth slips; crediting all 22 would lift the best reader only to 0.64 [†].

## What limits the reading (step 6 of the brief), with the exam evidence
- **Not the pixels, on this evidence.** Within the exam, accuracy does not depend on letter size or ink strength:
  word accuracy on lines below / above the median letter height (45 px) is 0.56 / 0.50 (zero-shot), 0.56 / 0.57
  (fine-tuned), 0.54 / 0.55 (helpers); below / above the median ink contrast 0.48 / 0.56, 0.57 / 0.56, 0.52 / 0.56.
  Letter 3's lines are not paler than the exam lines on the same measures (median ink contrast 83 v 85 [†]; the open
  words' boxes 58-103, inside the exam's range) and their median letter-band height is the same (46.5 v 46 px [†]),
  though its last five lines measure smaller (21-31 px [†]) on this crude measure.
  Readers fail on the large dark lines of letters 1 and 2 about as often as anywhere.
- **Not the model's input squeeze either** (exploratory, run after the verdict, not a qualifying test): reading each
  long line as two halves (so each letter gets about twice the model's input pixels) moved the zero-shot model only
  from CER 0.214 to 0.198 and words 0.524 to 0.535 (`results/explore_a_halves.json`).
- **Too few lines of this hand to tune on.** Fine-tuning on 29-31 lines drove training loss to about 0.1 (memorised)
  while held-out error barely moved (CER 0.214 → 0.189). Handwriting models for one hand are normally trained on
  thousands of words; letters 1 and 2 give about 300.
- **The script itself, for these readers.** Short words are where they fail: 2-3 letter words 0.66-0.78 [†], 4-6 letter
  words 0.53-0.57 [†]. The confusions are the same kind as at letter 3's open places (ein/in, dan/dien, vill/will,
  ewig/wenig, behandelt/verhandelt): e, n, u, r and the ver-/be- loops of this clerk are not told apart.
- **Resolution of the image we hold:** 3723 × 4965 px for the opening; the leaf spans about 2535 × 3875 px [†]. The
  leaf size is not in the archive record or our notes. If it is the usual chancery folio of about 21.5 × 33 cm, that
  is about 11.8 px/mm [†] (about 300 ppi); the open words are about 110-400 px wide [†] (9-34 mm). The archive serves nothing
  larger (fetch log of 18 Dec).
- **Would a higher-resolution scan of fol. 5r change the result?** Unlikely: at 300 ppi the strokes are already many
  pixels wide, and readers fail at the same rate on the largest, darkest exam lines. A better scan might settle a
  single stroke (the txl middle sign), not the reading of the hand.
- **What would lift it:** (1) a person who reads early 17th-century Kurrent, reading fol. 5r lines blind (the
  existing next step), or (2) a much larger training set in this clerk's hand: other decipherments or papers in the
  same clerk's hand (where they survive is not known to us; HHStA is the first place to look), transcribed, perhaps
  50-100 pages, then the same exam; (3) a stronger general Kurrent model (for example a Transkribus public model for 17th-
  century German) put through this same frozen exam before it is trusted. None of these was done here.

## Downloads
`sources/raw/trocr_kurrent_2026-12-18/`: dh-unibe/trocr-kurrent-XVI-XVII at revision c599751f: model.safetensors
(1,335,747,112 bytes, SHA-256 matching the Hub listing) and the small config, tokenizer, README and LICENSE files
(about 1.4 MB together); `SHA256SUMS`, `fetch_log.txt`, `hf_api_listing.json`. Pickle files (pytorch_model.bin,
optimizer.pt, rng_state.pth, scaler.pt, scheduler.pt, training_args.bin) were not downloaded. The base model was not
needed. Python 3.12 venv in `venv/` (torch 2.16.0, transformers 5.27.1, from PyPI).
