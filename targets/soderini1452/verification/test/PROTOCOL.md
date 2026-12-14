# Frozen test plan: does Gabbrielli's key 12 ("Soderini Niccolò", 1451-53, filza 22) fit the cipher slip Dieci di Balìa, Responsive 22, no. 243 (DECODE R3788)?

Written 12 Dec 2026 by an AI agent (Claude Opus 5.5) for Andrew Beling's Historical Ciphers project, after the transcription was settled and before any decoding. Local only.

## Material
- Key: ASF, P. D. Gabbrielli, Chiavi delle cifre delle lettere ai Dieci di Balìa, vol. 1 (1863-64), key 12, headed "an. 1451-53 / Cifra / 12. Soderini Niccolò / Carteggio de' X di Balìa, filza n. 22", signed Gabbrielli; DECODE record 5699 (ASFi_SIVol1_13). Read twice by shape names fixed before decoding (`k12/GLYPHS12.md`): reader A (this agent, `k12/KEY12_A.tsv`) and blind reader B (a fresh AI helper, `blind_B12/KEY12_B.tsv`): all 47 letter signs, 19 word signs and 7 nulls agree (B names three word signs differently; see the settled key's header). Settled key: `key12_settled.tsv`. Alphabet of 21 letters with one to four signs (U and V share two signs), seven nulls, 19 word signs, five clear cover words (Prato, Multum, Fuoco, Sale, Magro).
- Slip: R3788, one small sheet, nine lines of signs with some words in ordinary letters ("cur", "solet", "et", "ne", "a"), photographed upside down; no clear text, no date, no signature. It sits in filza 22 just before no. 244 (R3789), a clear letter of Niccolò Soderini, orator, to the Dieci (18 May). Two complete blind transcriptions by two fresh AI helpers, B (`blind_B12/R3788_B.txt`) and C (`blind_C12/R3788_C.txt`), neither seeing the other: 343 of 390 aligned signs identical (0.879). Settled on enhanced crops (`settle12/SETTLEMENT.txt`) into `r3788/texts/R3788_S.txt` (B as base) before this plan.

## Exposure before the freeze (stated honestly)
- This agent read the key, wrote the glyph names, and looked at the slip at reading size while naming shapes and settling 33 differences. It did not decode any sign against the key, in a script or in its head. The calibration script computes nulls and a positive control only. The helpers decoded nothing.
- One naming decision touches values: the key's Genova sign is recorded as NEW:S8 (B's name); the slip's five open-S signs (NEW:S) are NOT given that value; they stay unknown.

## Fixed decoding rules (`decode.py`)
- Each sign name is looked up in `key12_settled.tsv`: letter signs give letters, word signs give words, the seven nulls are dropped; `name?` is read as name; `dots2` (two dots) is the key's E sign; single dots and marks above the line (`^...`) are ignored; `NEW:` signs, `[?]` and names not in the key are unknown and end a segment; words in ordinary letters (in braces) end a run. No emendation.

## Measurement (`measure.py`, run once on `r3788/texts/R3788_S.txt`)
- As for alderotti1431 and fibindacci1431: decoded segments normalised (lower case, j = i, v = u, y = i, h dropped, doubled letters single); coverage = share of decoded letters covered by non-overlapping words of at least 4 letters from `lex_italian.txt` (7,207 words), maximised by dynamic programming.
- Null: 1,000 keys with the letter values shuffled among the letter signs and the word values among the word signs (seeds 1-1000).
- **Pass mark, fixed now: coverage at least 0.35 AND above all 1,000 shuffled keys.** Calibration (`calibration.txt`): shuffled keys on reader B's transcription mean 0.036, 99th percentile 0.098, max 0.143 (200); on reader C's, mean 0.037, max 0.112; positive control (320 letters of clear Italian of 1430 from another letter, enciphered with key 12) 0.604.
- Language: Italian is the registered language (Soderini's letter no. 244 beside it is in Italian). Latin is not tested in this run; the words in ordinary letters are not used.
- Secondary, not part of the pass mark: whether the decryption reads as Italian of the 1450s; fluent nonsense is a miss. Words are counted afterwards by hand, strictly (cipher words only, a word with any doubtful, supplied or changed letter is a hole).
- A miss is reported as a miss. A key applied unchanged is a fit test of Gabbrielli's table on a text it carries no gloss for, not a held-out test of a key we built.
