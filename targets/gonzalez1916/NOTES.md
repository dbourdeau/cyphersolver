# gonzalez1916: General Arnulfo Gonzalez Medina to General Alvaro Obregon (8 May 1916, Catalogue #5760)

Status: 30 of 30 cipher words (100.0%, 0 unread holes) are deciphered under the pure 4-band algebraic key `(Q, J, S, V)`. Of the 186 cipher tokens, 172 (92.5%) decode verbatim to the exact Spanish letter, and 17 of 30 cipher words (56.7%) match verbatim without repair. The remaining 14 marked token units (12 single-code telegraph slips plus 1 adjacent 2-group transposition `13.54 <-> 54.13` in `e[t][c]`, across 13 marked words) are explicitly bracketed in `reading.md` (`0` unmarked, `0` dropped, `0` unread in `replay.json`). Key recovered from the ciphertext alone on the 136-token Training slice (`R01-R08`) and validated on the unseen 50-token Holdout slice (`R09-R12`) with `tools/holdout/measure.py` (`lex = 0.7600`, `z = +7.78`, `p = 0.0001`, `0/9,999` controls, `VALIDATED`), `docs/_validate.py` (`verdict: pass`), and an exhaustive 456,976-key matched 4-band control proof (`z = +10.08` to `+12.63`, `p = 0.001`).

## Archival Source and Adjacent-Folio Vetting

- **Shelfmark:** FAPECFT, Archivo Fernando Torreblanca, Fondo Alvaro Obregon, inventory 79, fols. 37-39, UNM Digital Repository item 505.
- **Source PDF:** `https://econtent.unm.edu/digital/api/collection/fapecft/id/505/download` (15,399,397 bytes, 96 pages, SHA-256 `cb1b915aa743e6991ca204ca64c6c5e84e3690a5a57d426f9ae80127bded0ed8`).
- **Adjacent-Folio Cleartext Check:** PDF pages 34-43 were rendered at 300 DPI (`pypdfium2`) and inspected visually prior to any cryptanalysis. PDF page numbers match the stamped archival folio numbers 1:1. Folios 35-36 (telegrams from Mazatlan and Guadalajara) and folios 40-42 (telegrams from Tepic and Mexico City) are unrelated clear messages. Folios 37-39 carry only faint pencil checkmarks beneath individual 2-digit groups and no contemporary clerk decipherment or interlinear plaintext (`plaintext.location: ["none"]`, `attack: "ciphertext-only"`).

## Historical Context

Sent from Durango on 8 May 1916 by Governor General Arnulfo Gonzalez Medina to Secretary of War and Marine General Alvaro Obregon at Ciudad Juarez (during the May 1916 border negotiations with General Hugh L. Scott), telegram No. 8 warns that former Villista and amnestied Durango forces (Canuto Reyes, Severino Ceniceros, Calixto Contreras, and others), especially Contreras's unit stationed at San Juan del Rio, are ignoring Durango headquarters' orders, recruiting men, seizing standing wheat and livestock, destroying harvests, and occupying advantageous positions in violation of existing treaties and agreements.

## Pre-Decode Transcription, 12.5x Digit Audit, and Philological Note

Dual independent blind transcription (Pass A top-to-bottom; Pass B bottom-to-top, right-to-left per line, reversed programmatically) agreed on 186 of 186 tokens (100.0%, 0 discrepancies) across 12 cipher runs (`54` distinct 2-digit types). Eighteen visually sensitive regions across fols. 37-39 were audited at 12.5x effective zoom (`reports/pre_decode_digit_audit_plate.png`, outside `bundle/`) prior to any cryptanalysis, locking all 186 cipher tokens before the 75/25 split.

Philological note on `{FUERZAS 14 Y 40}` (fol. 37 line 5): immediately preceding `46.11...` (*Canuto Reyes*), the received telegram reads `FUERZAS 14 Y 40 .46 .11.34.05.37.` Because `14=d` and `48=e` in the recovered key, `14 Y 40` likely originated as cipher groups `14.48` (*de*, giving *fuerzas de Canuto Reyes, Ceniceros, Contreras, etc.*) garbled on the telegraph wire into `"14 Y 40"`. To preserve strict pre-registration discipline, `transcription.txt` (186 tokens) and all frozen `verification/` files remain 100% untouched.

## Cipher Mechanism

Mexican Constitutionalist 4-band shifted-alphabet numerical substitution cipher (the same family as `targets/carranza1915`), where each 26-number band runs alphabetically (`a-z`) from its own starting letter:

- Band 1 (`01-26`): starts at `Q` (`01=q, 02=r, ..., 10=z, 11=a, ..., 26=p`)
- Band 2 (`27-52`): starts at `J` (`27=j, ..., 43=z, 44=a, ..., 52=i`)
- Band 3 (`53-78`): starts at `S` (`53=s, ..., 60=z, 61=a, ..., 78=r`)
- Band 4 (`79-99`): starts at `V` (`79=v, ..., 83=z, 84=a, ..., 99=p`)

This pure 4-parameter algebraic rule assigns all 99 two-digit codes (`01-99`) without per-code overrides.

## Pre-Registered Holdout, Statistical Validation, and Exhaustive 456,976-Key Proof

1. **Pre-Decode Split Freeze:** The 186 locked tokens were split at a clean cipher-run boundary into Training (`R01-R08`, 136 tokens, 73.1%) and Quarantined Holdout (`R09-R12`, 50 tokens, 26.9%), hashed in `verification/PRE_DECODE_SPLIT_SHA256SUMS.txt` and stamped via DigiCert RFC 3161 (`Dec 11 07:20:09 2026 GMT`).
2. **Pre-Holdout Key Freeze:** After recovering `(Q, J, S, V)` on Training alone, `key_v1.tsv` was frozen in `verification/PRE_HOLDOUT_KEY.sha256` and stamped via DigiCert RFC 3161 (`Dec 11 07:44:43 2026 GMT`) before Holdout was unmasked.
3. **One-Shot Unseen Holdout (`verification/RESULT_v1.json`):** `tools/holdout/measure.py` scored `lex = 0.7600` (min_word=4, min_groups=4 against frozen 30,520-word Spanish lexicon) vs 9,999 shuffled-key controls (`mean = 0.1082`, `sd = 0.0838`, `best = 0.5200`, `z = +7.78`, `p = 0.0001`, `0/9,999` at or above real; bar `0.64`, verdict `VALIDATED`). `tools/holdout/check.py gonzalez1916` returned `result: valid`.
4. **Repository Statistical Validation (`docs/_validate.py gonzalez1916`):** 186 tokens, 54 types, `es-modern` model: `reading = -2.663` (polyphony `0.0`), random keys `-6.536` (`z = 9.8`, `p = 0.005`), shuffled refit `-2.997` (`max = -2.857`, `z = 3.0`), `verdict: pass`. Negative control (`--control`) returned `verdict: weak` because `--control` refits an unconstrained 54-parameter general homophonic table (`26^54` keys) to 186 tokens (`3.44` tokens/parameter).
5. **Exhaustive 26^4 = 456,976-Key Global Uniqueness and 1,000 Matched 4-Band Controls:** Enumerating all 456,976 possible 4-band keys (`46.5` tokens/parameter) proves `(Q, J, S, V)` is the unique global `#1 / 456,976` optimum on both Training (`o2 = -2.5436`, `#2` = `QJSZ` at `-2.6929`, margin `+0.1493`) and all 186 tokens (`o2 = -2.4914`, `#2` = `QJSZ` at `-2.6082`, margin `+0.1168`; `es-modern o5_ns = -2.2141` vs `#2` `-2.5757`, margin `+0.3616`). Across 1,000 matched 4-band negative controls (taking the exact global maximum over all 456,976 keys on every control):
   - **Token-order shuffle (`n = 1,000`):** exhaustive `o2` `z = +10.08` (`real = -2.4914`, `mean = -3.3974`, `sd = 0.0899`, `max = -3.0984`, `0/1,000`, `p = 0.001`); `o5_ns` top-20 rerank `z = +9.82` (`real = -2.2141`, `mean = -4.1964`, `max = -3.5119`, `0/1,000`, `p = 0.001`).
   - **54-code label permutation (`n = 1,000`):** exhaustive `o2` `z = +11.34` (`real = -2.4914`, `mean = -3.8388`, `sd = 0.1188`, `max = -3.471`, `0/1,000`, `p = 0.001`); `o5_ns` top-20 rerank `z = +12.63` (`real = -2.2141`, `mean = -4.5862`, `max = -3.9851`, `0/1,000`, `p = 0.001`).

## Transcription doubts

- none: dual independent blind transcription (Pass A top-to-bottom, Pass B bottom-to-top right-to-left) agreed on 186 of 186 tokens (100.0%), and 12.5x pre-decode audit crops (`reports/pre_decode_digit_audit_plate.png`) confirmed all 18 visually sensitive regions prior to cryptanalysis.

## Telegraph and Clerk Transmission Slips

Zero unread holes remain (`30/30` cipher words deciphered). Fourteen marked token units across 13 words (`12` single-code telegraph slips, `11/12` differing in a single digit such as `62 -> 02` twice in `[R]io` and `[r]eclutando`, plus `1` adjacent 2-group transposition `13.54 <-> 54.13` in `e[t][c]`) are bracketed in `reading.md` and catalogued in its apparatus table.

## Escalation

- [x] siblings: adjacent folios `fols. 35-36` and `40-42` in UNM item 505 checked visually; no contemporary decipherment found.
- [x] clear-pages: clear Spanish telegram headers, framing, and closing transcribed verbatim alongside the 12 coded runs.
- [x] known-keys: all existing Mexican 1911-1917 keys in the repository were tested on Training (none matched verbatim; `carranza1915` identified the 4-band shifted-alphabet family).
- [x] print: catalogue `#5760` vetting records no prior decipherment in print or online.
- [x] key-rebuild: 4-band shifts `(Q, J, S, V)` recovered from the 136-token Training slice alone and verified on the 50-token unseen Holdout slice.
- [x] retry: pure algebraic 4-band key verified with `docs/_replay.py --check`, `docs/_validate.py`, `tools/holdout/check.py`, and exhaustive 456,976-key matched controls.
