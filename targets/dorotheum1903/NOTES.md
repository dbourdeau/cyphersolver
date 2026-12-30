# Dorotheum Postcard (June 1903, Catalogue #7159)

Status: read since 30 December 2026, by the short-text floor (19 of 21 cipher words exact, 90.5%; 124 of 125 cipher units exact, 99.2%; 2 unconfirmed writer-slip holes).

30 December 2026: state set to read by the short-text floor of README Conventions (at most two holes in a text of under 40 cipher words). The count stays 19 of 21.

## Overview, Postal History, and Both Layers of "Doppelt chiffriert"

This picture postcard from the Wien Museum (inventory 304524, online object 2812336), digitized by the Photoinstitut Bonartes postcard project (`PKdM_2024.11.29`, feature #125 by Martina Nußbaumer), depicts the Kaiser Franz Josef-Saal of the Dorotheum auction house in Vienna (published by Gesellschaft für graphische Industrie). It was addressed to *Wohlgb. Fräulein Sophie Halbgebauer* in Bärn (Moravský Beroun), Moravia.

Independent inspection of both verso postmarks distinguishes dispatch from arrival:
- **Vienna departure postmark (lower-left, over stamp):** Circular Vienna cancel showing dispatch c. 13-14 June 1903.
- **Bärn arrival postmark (upper-right):** Crisp single-ring cancel reading `BÄRN / 15 / 6 / 03` (15 June 1903).

Bonartes titled the item *"Doppelt chiffriert"* ("doubly enciphered") because it carries two separate coding layers:
1. **Handwritten numerical cipher (recto):** Dash-delimited numerals with supra-digit `x` and `xx` marks wrapping around the right, top, and left margins, ending in the clear German closing `Mit Gruß` and a faint signature (`[?v. Ella.]`).
2. **Postage stamp language (*Briefmarkensprache*, verso):** A 5-Heller Austrian stamp (`KAIS. KOENIGL. OESTERR. POST 5 HELLER`) affixed in the lower-left corner at a 315-degree angle (45 degrees counter-clockwise from upright). Per Anett Holzheid (*Das Medium Postkarte*, Berlin 2011), in turn-of-the-century Austro-Hungarian and German *Briefmarkensprache* tables, a 315-degree tilted stamp conveyed romantic/flirtatious messages such as *"Schreibe sofort!"* ("Write immediately!"), *"Behalte mich lieb. Ich warte Dein."* ("Keep loving me. I wait for you."), or *"I love you"*. This playful romantic signal contrasts with the polite formal pronoun *Ihnen* ("to you") and *Freundschaftsgruß* ("greeting of friendship") in the enciphered verse.

Neither the postcard nor the Bonartes commentary contains any decipherment or key. Catalogue #7159 notes that Crackciphers problem 228 reported a partial reading (write-up pending); the contributor never consulted that page. Fetched on 17 Dec 2026 in the maintainers' PR review, it gives no text, key or reading (listed as partial and open, write-up not yet prepared).

## Cipher Mechanism

Each letter of the 26-letter alphabet (`A = 1` through `Z = 26`) is written as a base numeral from `1` to `10` carrying `0`, `1`, or `2` supra-digit `x` marks:

- Unmarked `1` through `10`: `A` through `J` (`+0`)
- Single `x` (`1x` through `10x`): `K` through `T` (`+10`)
- Double `xx` (`1xx` through `6xx`): `U` through `Z` (`+20`)

Because the base numerals run `1..10`, the digit `0` never occurs alone and appears exclusively in `10x` (`T`). Words are separated by dashes (`-`), except where `ansichtskarte` and `freundschaftsgrus` wrap across line breaks on Margin 1 and where `warten` wraps around the corner to `kan` on Margin 2. The writer consistently uses 1903 Austrian single-consonant and umlautless spellings (`las`, `last`, `freundschaftsgrus`, `kan`, `rewanche`, poetic syncope `weihn`), which are kept unemended in diplomatic `reading.md`.

## Pre-Decode Audit, Reproducible Controls, and Holdout Verification

All three margins were cropped upright with verified true geometry (Margin 1 right: 90 deg CW; Margin 2 top: 180 deg; Margin 3 left: 90 deg CCW) and transcribed in two independent passes reconciled before cryptanalysis across three local 16x diagnostic plates (allograph ductus matrix, 2D-FFT halftone-suppressed multi-channel plate, and full-span closing ruler; generated locally during transcription and not included in the repository). Quantitative ductus measurements confirmed two-stroke open `4x` (`46-49 px` span matching Margin-1 `4x` exemplars at `45 px`, versus `62 px` for consecutive `1x 1`) in `M2L1 W19` (`1x 1 4x`) and `M3L1 W23` (`5 4x 10x 6xx 5 9 4x`).

The locked 125-token transcription was split cleanly at the Margin 1 / Margin 2 corner into Training (Margin 1, 94 tokens, 75.2%) and Quarantined Holdout (Margins 2-3, 31 tokens, 24.8%, preserving `-` word separators as `|` per `becker1865`), stamped with DigiCert RFC 3161.

Running `python reproduce_controls.py --full` on Training alone yields:
- **20 period-matched 1903 Austrian German postcard controls:** `20/20 (100.0%)` exact key recovery.
- **Family A/B/C Training sweep:** Family A2 `A2_direct_shift0` achieved `lex_cov = 0.9787`, `lm5 = -2.610` (`mit - dieser - post - und - ansichtskarte - las`). Tested variants of Family B (`B1_drop_x_nulls`: `0.4565`), Family C (`C_intra_word_reversed_A2`: `0.6277`), and shifted/keyword A2 alphabets (including `A2_kw_ELLA`: `0.4681`, where `ELLA` is drawn from the clear recto closing) are not supported on the Training slice.

After freezing `key_v1.tsv` with a second DigiCert RFC 3161 stamp, the one-shot holdout test (`tools/holdout/measure.py`, 9,999 controls, `RESULT_v1.json`) achieved:
- `score = 0.7419` vs. `controls.best = 0.5806` (`controls.mean = 0.0772`)
- `criterion.bar = 0.7306` (`threshold = 0.45`, `margin = 0.15`)
- `z = 7.28`, `p_empirical = 0.0001` (`0/9999` controls at or above) -> **`verdict = VALIDATED`**
- `tools/holdout/check.py`: `result: valid`

Full-text statistical validation (`docs/_validate.py`, `de-modern`, 125 tokens) passed with `score = -2.006`, `null1 z = 9.1` (`p = 0.005`), `null2 z = 14.0`, while `--control` failed (`z = -0.4`).

Verbatim `docs/_check_reading.py dorotheum1903` output:

```
readable       0.8  4/5 sentences  holes 0.25  de reading  tr=y  decryption.txt  [read in part]
readable       0.75  3/4 sentences  holes 0.192  de reading  tr=y  reading.md  [read in part]
target: clean share 0.8, worst wien-museum-304524 0.8, shapes {'reading': 1}, translated 1/1
```

In `reading.md`, the in-word editorial brackets in `Freund[s]chaft` and `entz[w]ein` split those words in `_check_reading.py`, accounting for the remaining hole share.

## Remaining gaps

- M2L1 W21 (`Freund[s]chaft`, `6 8x 5 1xx 4x 4 9 3 8 1 6 10x`) - blocker: illegible (a writer slip; access to the card cannot improve it); writer omitted the supra-digit `x` over `9` on the unique postcard, and no second contemporary copy exists to confirm the slip externally.
- M3L1 W23 (`entz[w]ein`, `5 4x 10x 6xx 5 9 4x`) - blocker: illegible (a writer slip; access to the card cannot improve it); writer omitted `3xx` between `6xx` and `5` on the unique postcard, and no second contemporary copy exists to confirm the slip externally.
- M3L1 clear closing signature (`{Mit Gruß [?v. Ella.]}`) - blocker: illegible; faint abraded pencil strokes in Kurrent. Correction (write-up, 17 Dec 2026): the Wien Museum online collection does serve full images of the card (3500x2572 px, CC0; images 3342001 recto, 3342002 verso), not only `348x256` previews. Looked at on the recto at that size, the words after the cipher read *Mit Gruß* and a short name ending in a period; the name is still not certain (*v. Ella.* or similar). Not a cipher word, so it is outside the count. A reader of Kurrent hands, or the museum's master file, could settle it.

## Transcription doubts

- M2L1 W19 3rd glyph (`1x 1 4x`) - read: `4x` (`n` in `kan`); checked: image, decode; 16x allograph ductus span (`49 px`) and FFT-suppressed crossbar match Margin-1 open `4x` exemplars (`45 px`) rather than consecutive `1x 1` (`62 px`).
- M2L1 W21 digit `9` (`6 8x 5 1xx 4x 4 9 3 8 1 6 10x`) - read: `9` (`i` in `freundichaft`, read `Freund[s]chaft`); checked: image, decode; multi-channel and FFT-suppressed 16x crops confirm no supra-digit `x` above `9`.
- M3L1 W23 final glyph (`5 4x 10x 6xx 5 9 4x`) - read: `4x` (`n` in `entzein`, read `entz[w]ein`); checked: image, decode; 16x ductus span (`46 px`) and faded crossbar match Margin-1 `4x` exemplars (`45 px`), and no `3xx` appears between `6xx` and `5`.
- M3L1 clear closing (`{Mit Gruß [?v. Ella.]}`) - read: `[?v. Ella.]`; checked: image, decode; full-span 16x pixel ruler accounts for `Mit` (`45-135 px`), `Gruß` (`140-235 px`), an intermediate two-arch cluster (`245-280 px`), and a two-ascender name ending in a period (`285-365 px`), which remains tentative.

## Escalation

- [x] siblings: checked Wien Museum inventory 304524, Bonartes commentary (companion Dorotheum staircase card), and catalogue/DECODE for sibling postcards to Sophie Halbgebauer; none carry a cipher or key.
- [x] clear-pages: inspected both recto and verso scans plus Bonartes commentary; no contemporary decipherment or key table exists.
- [x] known-keys: checked published turn-of-the-century numerical postcard schemes and DECODE/Tomokiyo/Lasry; no prior key table found.
- [x] print: checked Wien Museum Online Collection (object 2812336; full images 3500x2572 px under CC0, found at the write-up on 17 Dec 2026), Martina Nußbaumer's Bonartes article (PKdM_2024.11.29), Cryptiana, and Lasry; catalogue #7159 notes Crackciphers problem 228 reported a partial reading with write-up pending, never consulted.
- [x] key-rebuild: reconstructed complete 26-letter decade-marked A1Z26 table from Training Margin 1 alone and validated on unseen 31-token Holdout.
- [x] retry: re-checked both writer-slip words and the faint clear closing signature against 16x multi-channel/FFT-suppressed crops; both cipher omissions and the abraded clear signature are physical defects of the unique postcard.

## Independent verification (29 December 2026)

Jakub Frąckiewicz with Gemini (Antigravity) performed an independent blind transcription and verification of all three recto margins from the full-resolution Wien Museum Online Collection scan (`3342001_full.jpg`, 3500x2572 px, CC0; verso `3342002_full.jpg`) before opening `transcription.txt` or `reading.md`.

- **Cipher transcription:** **125 / 125 exact agreement** across all three margins (Margin 1 right: 94 tokens; Margin 2 top: 24 tokens; Margin 3 left: 7 tokens), including every base numeral `1..10`, every supra-digit `x` and `xx` mark, and every `-` word separator.
- **Physical confirmation of both writer slips:** Independent inspection of the 3500x2572 scan confirms both physical omissions noted in `Remaining gaps`: unmarked `9` (no supra-digit `x`) in Margin 2 word 3 (`6 8x 5 1xx 4x 4 9 3 8 1 6 10x`, *Freund[s]chaft*) and no `3xx` between `6xx` and `5` in Margin 3 word 1 (`5 4x 10x 6xx 5 9 4x`, *entz[w]ein*). The abraded clear closing after the final dash reads *Mit Gruß* followed by a faint short name ending in a period, remaining tentative.
- **Verso check:** Confirmed `BÄRN / 15 / 6 / 03` arrival cancel, Vienna departure cancel over the 315-degree tilted 5-Heller Austrian stamp, and address to *Wohlgb. Fräulein Sophie Halbgebauer in Bärn, Mähren*.
- **Replay and verification scripts:** Independently re-ran `python verify_7159.py`: all checks pass (`SHA256SUMS.txt` verified, 125 tokens / 20 distinct, 21 cipher words, holdout `RESULT_v1.json` `VALIDATED`). Existing transcription, key, reading, and translation files left unchanged.
- **Extent:** an AI model did the reading, under a person's direction, and the first transcription was also made with Gemini. In the review of the pull request (29 December 2026) another AI model (Claude) looked at margins 2 and 3 on the same scan: the *9* has no mark over it and nothing stands between `6xx` and `5`. The count stays 19 of 21 words.

