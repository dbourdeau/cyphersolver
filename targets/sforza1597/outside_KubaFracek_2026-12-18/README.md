# Catalogue 2400 (cart. 1597 sign family B): R5466 decoded in part, R5420 and R5441 transcribed (issue #2688)

Jakub Frąckiewicz (KubaFracek), 18 Dec 2026, with OpenAI Codex (GPT-6): scan review, sign analysis, solver work,
interpretation and translation; no independent human second reading. Working material, not a write-up: nothing here is
counted as read. Contributed transcriptions: DECODE use held until he agrees (asked on #2688).

- `decode.py <key.json> <rows.txt>`: replays a working key over the coded rows (also used for `targets/sforza1598/outside_KubaFracek_2026-12-18/family_H/`).
- `crop_samples.py`: his crop script; cuts the samples in a `signs.tsv` from an authorised copy of the DECODE PDFs
  (DECODE images are not committed).

## R5466 (cart. 1597 no. 166, DECODE I30510): decoded in part, 82 of 110 words (74.5%)

- `key.json` (30 labels, `+` a provisional null), `coded_rows.txt` (10 rows, CT and PT), `segmentation.txt` (counted:
  82 read, 28 holes, 110 words), `signs.tsv` (label, value, count, sample centres), `trial_input.txt`,
  `trial_vs_final.tsv`, `alignment_changes.tsv`.
- The key started from a trial key of a Spanish 4-gram anneal (seed 2) in his own workspace, then six f+a, three n+t,
  three t+a and two tt+g joins and one recut (row 2, o to d in *hauere*), with the values refitted in Italian context.
  His `hs.py` is not posted, so the trial cannot be rerun here. No key evidence from outside the text.
- Review (18 Dec 2026): `decode.py` gives 10/10 rows as posted; label counts agree with his table; the count recounts
  82/110; all 32 sample centres, cut from the project's DECODE PDFs, land on the labelled sign.
- Lines 1-6 build Italian sentences (*messere petro cara respondendo ad uno scrito in zifera quando partite me disse che
  haueua grato potere hauere separato parlamento*); lines 7-8 do not.

## R5420 (cart. 1597 no. 120, DECODE I30436): hypothetical, transcription only

- `rows_submitted.txt` and `key_submitted.json`: the submitted 54-label key and output, **hypothetical**: 22 labels were
  split from context (six x variants with six values, 1+, 1t, po, Xl, Bg ...) and no visible rule separates them; the
  author withdrew the reading. `decode.py` gives 14/14 rows as posted.
- `first_pass.txt`: the 32-class first-pass stream (736 slots), identical to his reverted stream.
  `segmentation_reverted.txt`: the submitted key applied literally to it, 73 word slots and 91 holes in 164 (recounted).
  `signs.tsv`: the submitted labels with sample centres; in review the x-family samples all show the same x stroke.

## R5441 (cart. 1597 no. 141, DECODE I30471): `r5441/transcription.txt`, preliminary sign transcription only.

## Proposals, not checked

- R5420: the clear subscription and the subject fit Pietro da Gallarate and Giovanni Angelo Talenti, Milanese envoys at
  Naples, winter 1479-80 (his proposal; no year read on the slip).
- R5466: Pietro Cara, the Piedmontese diplomat (his proposal; no year, addressee or second name established).
