# Held-out test M2, Monterrey's Madrid cipher of 1675: written before key v2 is frozen and before any held-out text is read

Written 3 Dec 2026 about 07:00 UTC by an AI agent (Claude Opus 5.5) working for Andrew Beling. Local only.

## What is tested
`key_v2.tsv` = key v1 retrained: the same monotone EM alignment (`em_align2.py`, same 20 seeds, LMAX 4, null prior 0.2) run on the training letter (24 Apr 1675, Mss/2408 f. 149 vs f. 150) and the M1 held-out letter (25 Sep 1675, Mss/2410 ff. 163, 166 vs f. 164; settled as frozen in MANIFEST_v1). Each code's value is its majority Viterbi segment. M1 is burnt; that letter is training here. No other text is used.

## Held-out passage (fixed now)
**Monterrey to Villahermosa, Madrid, 20 November 1675**, Mss/2410 Inventario no. 73, "en cifra, con su traducción", fol. 239 (BNE Digital volume 3; image N right = folio N recto; images 237-245 being fetched now). Nothing of it has been seen by any agent except, for the orchestrating agent, the Inventario summary. If the letter's cipher has no period translation on images 237-245, or is not in the training system, M2 is reported as not run; no other passage will be substituted after any held-out text has been read.

Steps after the key v2 freeze is stamped:
1. Two blind AI readers (reader_A, reader_B; they have never seen any key, decode or reading) transcribe every cipher group of the held-out letter under the conventions of rounds 1-3, and lock the cipher file before opening the translation; the orchestrating agent gives them the folio extent so that they need not view whole spreads (lesson of M1/C1). Then each transcribes the translation.
2. **Settling on the image by a third AI helper who has not seen any key, decode or reading**: every disputed group (different group, strike, or one reading lost) is decided on a crop of the place, with both readings shown and no other information; each decision and reason logged. Where the image does not decide, the pivot (the reading with fewer doubt marks) stands. The translation is settled the same way.
3. Naming unified to the training names (as in the v1 addenda), `prep_tokens.py` and `prep_reference.py` unchanged; freeze (`tools/holdout/freeze.py`), FreeTSA stamp of the manifest, local commit, one run of `tools/holdout/measure.py PROTOCOL_v2.json`.

## Metric and pass rule (fixed now; same as v1)
- Metric `char`; **pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30**; seed 16751120. The score against the README's 0.85 is reported too.
- Reported besides: held-out groups, groups in key v2, nulls, codes not in key v2, disputes settled against the pivot.

A fail is reported first and kept; it would not withdraw test v1, but key v2 would stand untested and the bare-letter readings would rest on key v1 only.
