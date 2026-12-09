# buys1800 — W. Buys at Stockholm, 1800 (Nationaal Archief 2.01.08 inv. 313)

**Lead 7050 (issue #1519).** Found in the TAMIS visual sweep on 8 Dec 2026. Class **already solved**: every dispatch tested has a contemporary clear copy inserted next to it in the volume. The contribution is the cipher (new to the catalogue), 16 transcribed dispatches (9,098 groups), and a rebuilt table that passed a pre-registered blind test.

## System
- Dutch homophonic nomenclator. Numbers 1-999, each with one of four marks written above it: none, short stroke `'`, small ring `°`, bar `-`. The mark is part of the code (`77-`, `77°` and `77'` are different codes).
- Whole short words, syllables, some single letters, and nulls. Function words (de, en, het, van, te, zijn…) have homophones in every series.
- Content words are roughly split by initial across the marked series: `-` ≈ a-g, `°` ≈ h-p, `'` ≈ r-z. There are many exceptions (a block of h- words in the `-` series near 846-996, f/g words in `°` near 47-145).
- A short stroke or `=` after some groups (noted as separate tokens, not groups); role not settled.
- Not the Berlin 1796-1800 table (PREREG-313) and no sign of Van Haeften's Vienna 1798 table (PREREG-313b).

## Files
- `transcriptions/CHIFFRE-<u>.txt` — cipher, one manuscript line per line, marks as suffixes, `?` = doubtful. `contemporary/CLAIR-<u>.txt` — clear copies. Cipher and copy of each pair were transcribed by different AI agents that did not see each other's file.
- `key/TABLE-BUYS-v4.tsv` — full table (565 sure, 446 probable, 920 doubtful codes; occurrences and attestations per dispatch). `key/TABLE-BUYS-v5-mesure.tsv` — the measured table (574 values). `key/CHANGEMENTS-FABLE-313e.tsv` — the 23 changes from v4 to v5.
- `scripts/` — alignment (`al.py`, Viterbi with prior), status rules (`tab.py`), training (`run3.py`), leave-one-out (`cv3b.py`), table writer (`wt4.py`), change rule (`apply.py`).
- `decryption_U341.txt` — the held-out dispatch decoded mechanically with the measured table, for comparison with its clear copy (machine output, not a reading).
- `validation/` — all pre-registrations, results and post hoc notes (in French), with RFC 3161 DigiCert tokens (`GEL-*.sha256` + `.tsr`).

## Measurements (one run per pre-registration)
| | table | held-out | result |
|---|---|---|---|
| PREREG-313 | Berlin 1796-1800 | 3 pages | other code |
| PREREG-313b | Van Haeften 1798 | No. 110, No. 18 | indeterminate |
| PREREG-313c | v1 (No. 18) | No. 110 | S = 0.786, controls max 0.500: **FAIL** |
| PREREG-313d | v3 (8 dispatches) | No. 17 | S_mono = 0.703, controls max 0.248: **FAIL** |
| PREREG-313e | v5 (15 dispatches) | No. 46, 16 May 1800 | S_mono = **0.949**, controls max 0.179: **PASS** |

Bar: S ≥ 0.85 and ≥ best of 200 shuffled tables + 0.30. S_mono (metric proposed by Claude Fable after seeing training data, adopted by Brice Dudout before 313d) is the share of decoded letters (values of ≥ 2 letters) found as exact substrings, in order, near their proportional position in the clear copy.

**The 313d failure is ours.** We pre-registered 196 placeholder groups for a cipher page we believed lost (a catchword not followed). The clear copy shows nothing was missing (3.5 letters per group, as elsewhere); without placeholders it would have scored 0.905. The verdict stands. For 313e, the held-out choice was frozen with a mechanical check of clear-copy length against group count (ink profile, no reading), and no placeholders.

**313e in detail.** Held-out dispatch chosen and timestamped before any clear copy of the batch was read. Table v4: method of v3 unchanged, 15 dispatches (8,605 groups); leave-one-dispatch-out 14 PASS / 15 (No. 29 Jul, 138 groups, 0.786). This triggered, by a rule fixed beforehand, one Claude Fable 5.2 API audit (USD 3.21; the held-out dispatch was never sent): 7 removals and 16 promotions, adopted by a rule fixed before reading its output → v5. Clear copy prepared mechanically (line labels removed; `y` → `ij`, declared before the measurement). Cipher transcribed blind by a fresh agent (493 groups, both catchwords followed); clear copy transcribed by another fresh agent after the freeze. Result: 493 groups, coverage 0.544, 940 decoded letters, S_mono 0.949, controls mean 0.142 / max 0.179. Post hoc (no verdict): 0.949 without the `y` → `ij` step, 0.948 with table v4.

## Limits
- A PASS says the table is right where it decodes; it does not read a dispatch on its own. About half of the letters of No. 46 are placed (0.52); one-letter values and many homophones are open.
- Single AI transcriptions, no human check. Images (Nationaal Archief) are private and not included.
- Dispatches whose clear copy is missing (e.g. No. 26, March 1800) are not read here.
