# buys1800 — W. Buys at Stockholm, 1800 (Nationaal Archief 2.01.08 inv. 313)

Status: in progress (maintainer review, 9 Dec 2026, PR #1590). The 16 dispatches transcribed are already solved by
their clear copies of the time; No. 26 (March 1800), long thought to have no clear copy, has one on scan 0451R (found by
Muthana03, PR #2841, 20 Dec 2026), not yet transcribed here. The texts entries, translations and reading reviews of the
other 15 dispatches are still to do before a page. Method in the profile: read from existing decipherment (the table alone places about half the letters).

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

## Review (9 Dec 2026, maintainer)
- The 29 RFC 3161 DigiCert replies in `validation/` were checked with `openssl ts -reply -text`: each imprint equals the
  SHA-256 of its `GEL-*.sha256` / `RESULTAT-*.sha256` file. PREREG-313e was stamped at 11:16:07 GMT on 9 Dec 2026 and
  RESULTAT-313e at 11:20:22 GMT, so the order "frozen, then measured" for the 313e PASS rests on the stamps, not only on
  the contributor's record. The test is not in the `tools/holdout/` format (no MANIFEST/RESULT pair), so
  `tools/holdout/check.py` does not score it.
- Profile made valid: method `read from existing decipherment` (was the non-schema "key recovered from adjacent
  plaintext"; the texts come from the copies, the key is partial), `contemporary` field for the clear copy, an English
  translation of No. 46 (`translation_U341.md`), credit roles and enum values fixed.
- Lead 7050 stays open in `research/leads.json` until No. 26 is decoded or found to have a copy elsewhere. (20 Dec 2026: 7050, by then a catalogue entry for No. 26, is closed as read elsewhere, since No. 26's clear copy is on scan 0451R; see Remaining gaps.)

## Remaining gaps
- No. 26 (March 1800, scan 0450 right) - blocker: workable. **Its clear copy has been found (20 Dec 2026):** Muthana03 (PR #2841) located it on scan 0451 (right page) of inv. 313, and the round-18 review opened scan 0451 at 2400 px: "N° 26 Secreet / van den Minister Buys / Wilhelmsberg by Norkoping den 29e Maart 1800", clear Dutch beginning "Met den persoon dien De L'Isle en ik na Rusland wilden zenden ...", signed "(:get:) W: Buys". No. 26 is therefore a cipher with a contemporary clear copy like the other 16, and catalogue 7050 is closed as read elsewhere (the contemporary copy). Still to do here: transcribe the cipher of scan 0450R and the clear copy of 0451R as a 17th pair, and use it to test or extend table v5 (credit Muthana03 for the find).
- One-letter values and many homophones (920 doubtful codes of table v4) - blocker: open-codes; settle them from the 16 pairs
- Texts entries, translations and reading reviews for the other 15 dispatches with clear copies - blocker: not-attempted; needed before a write-up

## Escalation
- [x] siblings: the 16 dispatches of inv. 313 with clear copies transcribed; Buys's St Petersburg dispatches of 1801-02 (inv. 317-318, toulon1803) not compared
- [x] clear-pages: every clear copy in inv. 313 found by the sweep used; No. 26's clear copy found on scan 0451R by Muthana03 (PR #2841, 20 Dec 2026), not yet transcribed
- [x] known-keys: Berlin 1796-1800 table (PREREG-313: other code), Van Haeften's Vienna 1798 table (PREREG-313b: indeterminate)
- [ ] print: not searched (Colenbrander's Gedenkstukken for 1795-1840 is the likely edition)
- [x] key-rebuild: table v1 to v5 from the pairs; blind test PREREG-313e PASS (S_mono 0.949)
- [ ] retry: No. 26 not decoded (9 Dec 2026 write-up sweep: no image reachable, see Remaining gaps)

## Transcription doubts
- `?` groups in `transcriptions/CHIFFRE-*.txt` (single AI readings) - read: as marked; checked: decode (alignment with the clear copies); not checked on the image at review, no second transcription; each stays marked
- `=` and short-stroke tokens after some groups - read: kept as separate tokens; checked: decode; role not settled
