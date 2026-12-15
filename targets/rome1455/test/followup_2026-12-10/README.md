# Follow-up of 10 Dec 2026: record of work

Text only; no image or crop is included (DECODE material, licensed).

Order of work (times GMT):
1. `PROTOCOL_v2.md` written before any key sheet or further letter was opened: test A (match family E's signs against
   the Sforza key sheets of ASMi cart. 1591, 1597, 1598 on DECODE, then read the sheet's values for the probable signs)
   and test B (test the probable values on a further letter in this key, transcribed blind and stamped before
   decoding). Hashed with `key_frozen_v2.json` (key.json as it stood on main) and `../transfer_test.py` in
   `MANIFEST_v2.sha256`, stamped by DigiCert's RFC 3161 service at 10 Dec 2026 04:07:33 GMT (`MANIFEST_v2.tsq`,
   `MANIFEST_v2.tsr`); `python verify_v2.py` checks the files and prints the stamp.
2. Tests A and B did not run: the DECODE images were not reached (from 04:07:56 GMT every image list answered that
   a reader account is needed). Nothing of either was seen; the plan stands for a later session.
3. Three doubted signs re-read on the image: `SIGN_RECHECK.md`, `SIGN_RECHECK_blind_helper.md`; two corrections in
   `../../transcription_corrections.tsv`.
4. Strict recount: `../../count_words_strict.py` (marks `[?word]` in the readings, `COUNTS_strict.json`,
   `probable_words.tsv`).
5. A check outside the plan: `r5523_value_check.py` (output `R5523_VALUE_CHECK.json`) asks whether the two probable
   values that also occur in the sister letter R5523 rank first there under the frozen test's 4-gram model. R5523's
   decode had been seen, so this is not a held-out test, and its criterion (rank first) was written in the script
   before it ran but not stamped. Result: 2 alone = b ranks 12th of 20 letters on R5523's 4 tokens (n, m, r ahead;
   "Iacomo" scores as well as "Iacobo"), s = h after a c-sign 4th (i, o, e ahead). On the four letters both rank
   first, which is internal evidence. No value was promoted.
6. Later on 10 Dec 2026 the DECODE images could be reached. `PROTOCOL_v2_amend1.md` (a shuffled-key null for a sheet's
   agreement; the four letters named) was hashed with `MANIFEST_v2.sha256` in `MANIFEST_v2a.sha256` and stamped at
   04:43:54 GMT before any sheet or letter was opened; then tests A and B ran. Both missed: `KEYSHEET_SCREEN.md`,
   `keysheet_screen.tsv` (one row per key record) and `match_null.py` (scores a sheet against family E's 29 shapes and
   10,000 shuffles; it takes the sheet as a table made locally from the image). No value from any key sheet is copied
   here: the screen cites the records and describes the comparisons in words. `verify_v2.py` now verifies both RFC 3161 signatures with OpenSSL as well as the hashes.
