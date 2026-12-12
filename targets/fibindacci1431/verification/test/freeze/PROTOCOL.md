# Frozen test plan: does Gabbrielli's key 5 ("Fibindaccius (de) Bindaccius de Ricasolis", 1430) fit Bindaccio Fibindacci's letter from Pontremoli, 4 March 1430, Dieci di Balìa, Responsive 8, no. 82 (old 75; DECODE R3764)?

Written 11 Dec 2026 by an AI agent (Claude Opus 5.5) for Andrew Beling's Historical Ciphers project, after the transcription was settled and before any decoding. Local only.

## Material
- Key: ASF, P. D. Gabbrielli, Chiavi delle cifre delle lettere ai Dieci di Balìa, vol. 1 (1863-64), key 5, headed "an. 1430 / Cifra / Carteggio de' X di Balìa, filza n. 8 / 5. Fibindaccius (de) Bindaccius de Ricasolis commissarius", signed Gabbrielli; DECODE record 5691 (ASFi_SIVol1_5); Yale Ilardi reel 58 frame 58-7 (CC0). Read twice by shape names fixed before decoding (`GLYPHS5.md`): reader A (this agent, `key/KEY5_A.tsv`) and blind reader B (a fresh AI helper, `blind_fib/KEY5_B.tsv`): all 51 signs and values agree (`key5_settled.tsv`). Alphabet of 20 letters with one to three signs, six nulls, six word signs (del, et, che, come, per, tra).
- Letter: R3764, two pages, Italian; page 1 clear for 19 lines, cipher in lines 20-43 and at the ends of lines 1-2; page 2 cipher in lines 1-26, then a clear closing "Ex Pontremulo 4 martij 1430" and the signature. Two complete blind transcriptions by two fresh AI helpers, B (`blind_fib/R3764_B.txt`) and C (`blind_fib_C/R3764_C.txt`), neither seeing the other: 2,528 of 2,600 aligned signs identical (0.972). Settled on crops (`../settle/SETTLEMENT.txt`) into `../texts/R3764_S.txt` (C as base) before this plan.

## Exposure before the freeze (stated honestly)
- This agent looked at both pages and the key at preview size, wrote the glyph names from the key's shapes, read the key, and looked at about two cipher lines of page 1 at reading size while choosing names. It did not decode any sign against the key, in a script or in its head. The helpers decoded nothing.

## Fixed decoding rules (`decode.py`)
- Each sign name is looked up in `key5_settled.tsv`: letter signs give letters, word signs give words, the six nulls are dropped; `name?` is read as name; a sign above the line is read as that sign; commas are ignored; `NEW:` signs (among them the open S, 20 times), `[?]` and names not in the key are unknown and end a segment; clear text in braces ends a run. No emendation.

## Measurement (`measure.py`, run once on `../texts/R3764_S.txt`)
- As for alderotti1431: decoded segments normalised (lower case, j = i, v = u, y = i, h dropped, doubled letters single); coverage = share of decoded letters covered by non-overlapping words of at least 4 letters from `lex_italian.txt` (7,207 words), maximised by dynamic programming.
- Null: 1,000 keys with the letter values shuffled among the letter signs and the word values among the word signs (seeds 1-1000).
- **Pass mark, fixed now: coverage at least 0.35 AND above all 1,000 shuffled keys.** Calibration (`calibration.txt`): shuffled keys on reader B's transcription mean 0.022, 99th percentile 0.077, max 0.092 (200); positive control (reader B's clear Italian of page 1, 1,440 letters, enciphered with the key) 0.637.
- Secondary, not part of the pass mark: whether the decryption reads as Italian of 1430 that fits the clear text; fluent nonsense is a miss. Words are counted afterwards by hand, strictly.
