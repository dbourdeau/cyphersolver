# Re-solve by a second model (11 December 2026)

Inside the project, by another provider's model (Anthropic Claude Opus 5.5), after the first recovery (OpenAI GPT-6.3 Astra). This is a replication within our own toolchain, not independent verification.

- **Transcription.** Made from cropped, contrast-stretched views of the WBH scan (PDF p. 21). The working copy had been printed on screen before the image was opened, so the transcription was not fully blind. It differs from the working copy at 9 cells. In 6 of them the scan shows the letter the Russian needs; these are the corrections in telegrams/6784/corrections.tsv. In the other 3 (groups 63, 80, 111) the working copy's н was kept.
- **Model.** Letter quadgrams and trigrams from about 660,000 characters of Russian Wikipedia article text fetched separately (not the stomoniakov1921 corpus). ё merged into е; no other letters merged.
- **Solver.** Simulated annealing over the order of the wire columns with swap, block-move and reversal moves; the short columns follow the order (12 long columns of 22 letters, 14 short of 21). Then a deterministic hill-climb.
- **Result.** 2 of 8 random-start runs (seeds 21 and 28) ended on `3 25 21 11 23 8 10 1 0 12 6 19 4 15 13 24 5 16 20 22 9 17 2 7 18 14`, the order of frozen/key.json. It scored −2933 (quadgram log10 over the text); the other six runs stopped at local optima between −3190 and −3558. No order scored higher.
- **Scan check.** Every cell of the 25 repaired words was located and viewed at 2x to 4x; the scan shows the letter transcribed, so these are errors in the received text. Four cells (groups 15, 16, 36, 77) admit the letter the Russian needs and are listed as transcription doubts in NOTES.md.

The re-solve's scripts were not kept; replay.py has its own statistical control.
