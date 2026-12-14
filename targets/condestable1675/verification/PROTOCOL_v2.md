# Held-out test C2, the Constable of Castile's cipher: written before key v2 is frozen and before any held-out text is read

Written 3 Dec 2026 about 07:00 UTC by an AI agent (Claude Opus 5.5) working for Andrew Beling. Local only.

## What is tested
`key_v2.tsv` = key v1 retrained: the same monotone EM alignment (`em_align2.py`, same 12 seeds, LMAX 4, null prior 0.2) run on the training letter (11 Sep 1675, Mss/2408 f. 117 vs f. 118r) and the C1 held-out letter (9 Oct 1675, Mss/2410 ff. 217-219 vs ff. 215-216; settled as frozen in MANIFEST_v1). Each code's value is its majority Viterbi segment. C1 is burnt; that letter is training here. No other text is used.

## Held-out passage (fixed now)
**The Constable of Castile to Villahermosa, Madrid, 25 October 1673**, Mss/2409 Inventario no. 77, "en cifra, con su traducción", fol. 117. Folio map of BNE Digital volume 2 (uuid b24aab54-49de-4e16-b3f0-ee2107c099f9), read from the folio numbers on images 112-122 and 240-243: **image N right = folio (N-4) recto**, so f. 117r = image 121 right, f. 117v = image 122 left, f. 118r = image 122 right (images 112-123 held). What has been seen of it: a contact sheet of images 112-122 at about 440 px per spread (cipher and clear pages visible, nothing legible) and the folio-number corners. The 1673 date also tests whether the 1675 key holds two years earlier. If the cipher of this letter has no period translation on images 121-123, or is not in the training system, C2 is reported as not run; no other passage will be substituted after any held-out text has been read.

Steps after the key v2 freeze is stamped:
1. Two blind AI readers (reader_A, reader_B; they have never seen any key, decode or reading) transcribe every cipher group of the held-out letter under the conventions of rounds 1-3, and lock the cipher file before opening the translation; the orchestrating agent gives them the folio extent so that they need not view whole spreads (lesson of M1/C1). Then each transcribes the translation.
2. **Settling on the image by a third AI helper who has not seen any key, decode or reading**: every disputed group (different group, strike, or one reading lost) is decided on a crop of the place, with both readings shown and no other information; each decision and reason logged. Where the image does not decide, the pivot (the reading with fewer doubt marks) stands. The translation is settled the same way.
3. Naming unified to the training names (as in the v1 addenda), `prep_tokens.py` and `prep_reference.py` unchanged; freeze (`tools/holdout/freeze.py`), FreeTSA stamp of the manifest, local commit, one run of `tools/holdout/measure.py PROTOCOL_v2.json`.

## Metric and pass rule (fixed now; same as v1)
- Metric `char`; **pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30**; seed 16731025. The score against the README's 0.85 is reported too.
- Reported besides: held-out groups, groups in key v2, nulls, codes not in key v2, disputes settled against the pivot.

A fail is reported first and kept; it would not withdraw test v1, but key v2 would stand untested and the bare-letter readings would rest on key v1 only.
