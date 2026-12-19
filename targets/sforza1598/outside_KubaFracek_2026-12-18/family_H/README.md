# Catalogue 2635 (cart. 1598 sign family H, R5551 and R5561): a shared working key, decoded, not read (issue #2689)

Jakub Frąckiewicz (KubaFracek), 18 Dec 2026, with an AI assistant. Decoded, not read: short Italian runs, no sentences.
Not a write-up. Contributed transcriptions: DECODE use held until he agrees (asked on #2689).

- `key.json` (46 labels, joint key for both letters), `R5551_rows.txt`, `R5561_rows.txt` (coded rows and unedited
  output; braces are clear insertions, his transcription decisions), `first_pass.txt` (first sign list),
  `signs.tsv` (label, value, counts per letter, sample centres), `segmentation.txt` (counted), `unvalued_positions.tsv`,
  `sensitivity_replay.txt`, `crop_samples.py`.
- Replay: `python ../../../sforza1597/outside_KubaFracek_2026-12-18/decode.py key.json R5551_rows.txt` gives 10/10 rows,
  and R5561 5/5, as posted.
- Review (18 Dec 2026): R5551 403 cipher slots and 10 inserts, R5561 214 slots and 5 inserts; per-letter label counts
  agree with his table for all 46 labels; counted segmentation recounts R5551 59 read, 16 holes, 24 unresolved spans and
  R5561 19 read, 8 holes, 14 spans (spans can hide several words, so no percentage; far under 60% on any count). All 58
  sample centres, cut from the project's DECODE PDFs, land on the labelled shapes; X and Xs show the same x stroke (his
  own note: the split is contextual).
- Sensitivity: with four splits reversed (Xs->X, Mf->M, nn->n, mc->n) *posono* and *promeso* no longer come out, so
  they depend on the split alphabet.
- What reads: R5551 l. 5 *in bona hora*, l. 6 *sono cosi pochi che non lo posono fare*; R5561 *a uenetia*, *non
  prouede presto*. R5561 line 1 is clear: *CCCC fanti* (four hundred infantrymen). No null is secure.
