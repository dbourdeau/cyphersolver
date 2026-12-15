# Frozen test plan: does the Albertoni 97 key "cum Johanne Blanco" (Milan, 31 Aug 1465) fit Giovanni Bianco's cipher letter from Lyon, 6 June 1466?

Written 12 Dec 2026 by an AI agent (Claude Opus 5.5) for Andrew Beling's Historical Ciphers project, before the letter was decoded with the key. Local only.

## Material
- **Key.** Biblioteca Statale di Cremona, ms. Albertoni 97 ("Cifrario diplomatico"), f. 150v (new foliation; old 154v?), heading "Mediolani ultimo augusti 1465 / Zifra cum Johanne Blanco ducali cancellario". Image: DECODE record 2853 (whole-volume PDF, page 159 left) and record 10067 (f. 150v), "small" images only (about 880 px a page). Read twice: reading A (this agent, `inputs/key_A.tsv`) and reading B (a blind helper agent, Claude Opus 5.5, `inputs/key_B.tsv`; it copied the heading "ultimo augusti 1465 / Zifra cum Johanne Blanco ducali canc." as proof of loading). 61 of 126 alphabet/syllable cells agreed exactly; the rest differed mostly in small tail marks (dot counts, `{div}` against colon, slanted `4` against upright `t`) that the image resolution does not settle. Settled into `key_settled.tsv` on the enlarged image, before any decoding. Names in the nomenclator and the word row are partly illegible; only the entries listed are used.
- **Letter.** BnF italien 1591, f. 348r-v (Gallica btv1b100373919, views 358-359, through openapi.bnf.fr at full resolution): Johannes Blanchus to [Galeazzo Maria Sforza], Lyon 6 June 1466, about 19 lines of cipher between clear text, no interlinear decipherment. Two blind helper transcriptions (`inputs/transcription_B1.txt`, `inputs/transcription_B2.txt`, Claude Opus 5.5, each seeing only the strips and `NOTATION.md`); 91% of tokens agreed after notation equivalences; the 69 difference blocks were settled on enlarged crops by this agent (`../settle/`, `../scripts/settle_apply.py`) into `inputs/settled.txt` (958 tokens).

## Exposure before the freeze (stated honestly)
- This agent read the key (reading A) and settled both key and letter, so the settlement was not blind to the key's shapes; it was blind to any decoded text: no decoding with the real key was run or looked at.
- Run before the freeze, without values: the count of letter tokens that the settled key cannot parse (26 holes, by sign type) and the null calibration with shuffled keys (`calibration.txt`).
- The clear text around the cipher was read (Savoy, the Count of Geneva's wedding, Madama Bona, the King's wish for "doy altri parentadi").

## Fixed decoding rules (`decode.py`)
- Strips are joined in order R01-R12 (f. 348r) and V01-V06 (f. 348v) into one token stream; clear text is excluded.
- Equivalences: `- j` = `- i`; a bare tall stroke `j` = `j'`; `{double-stroke}` = a null.
- Greedy longest match (up to 3 tokens) from the left; at each length an exact sign first, then a sign that differs only in one look-alike tail token (`{dot-dash}`/`{div}`/`:`; `4`/`t`), flagged doubtful. Dots, colons and dashes left over are separators. A sign not in the key is a hole. When a sign is listed twice in the key, the first entry wins (plain `p` = qua, though que and non may share it).

## Measurement (`measure.py`, run once)
- Decode with the settled key. Runs of spelled letters (letters, syllables, double letters) are split at holes, nulls, word signs and names; j = i, v = u. Coverage = share of spelled letters covered by non-overlapping words of at least 4 letters from the fixed Italian list `lex_italian.txt` (7,207 words, built 28 Nov 2026 for an earlier test), maximised by dynamic programming.
- Null: 1,000 keys made by shuffling the values among the spelling signs (seeds 1-1000); word signs, names and nulls keep their values.
- **Pass mark, fixed now:** coverage at least 0.20 AND above all 1,000 shuffled keys. Calibration: shuffled keys on the letter, mean 0.051, max 0.110 (200 keys); positive control (an Italian passage written for the purpose, enciphered with this key): clean 0.56-0.57 (the list lacks many period spellings), with 12% token noise and 3% deletions 0.26-0.29. The bar 0.20 lies between.
- Secondary, reported but not part of the pass mark: whether the decoded text reads as Italian sentences that continue the clear text. Fluent nonsense counts as a miss.
- A pass says the key fits this letter. It does not give a strict read share: words are counted afterwards by hand by the repository's rule, cipher words only, holes and doubtful signs as holes.
