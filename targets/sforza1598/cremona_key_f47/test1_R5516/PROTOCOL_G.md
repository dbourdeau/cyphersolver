# Frozen test plan: does the Albertoni 97 key "cum Johanne Bono de Mortario" (Milan, 6 Feb 1453?) fit the ASMi cipher letter DECODE R5516 (cart. 1598, catalogue 2634, family G), signed "Johannes Bonus"?

Written 12 Dec 2026 by an AI agent (Claude Opus 5.5) for Andrew Beling's Historical Ciphers project, before the letter was decoded with this key. Local only.

## Why this pair
The letter (DECODE R5516; upstream `targets/sforza1598`, family G with R5519 and R5522) is signed "Servitor Johannes Bonus" (seen on the image). The key register's index lists "Cu Johe bono de Mortario fo 47"; f. 47 (PDF p. 60 right) is headed "Mti vi februar Mcccclii?" / "Cum Johanne bono de Mortario". Its null list ("8ap q/fr ‡ v' qq lp 8 zp oo gr ti cur fn") and its note ("Quicquid ponetur inter hec duo signa [a crossed o, a trefoil] in cifra et in latino nil importat") match what the letter shows before any decoding: runs of qq, ‡, V', "cur qn", and a passage between a crossed o and a trefoil on line 2. Prabal Gupta recovered a key for family G from the ciphertext alone (upstream, "key not confirmed"); that key was not opened or used here.

## Material
- Key: reading GB by a blind helper agent (Claude Opus 5.5; copied the heading "Die vi februarii ... / Cum Johanne bono de Mo...uzio" as proof of loading), `inputs/key_GB.tsv`; settled into `key_settled_G.tsv` by the builder against the letter readers' shape names (reading A, on enlargements). Small image (about 880 px a page).
- Letter: DECODE R5516 page 1 (img30587), 20 lines; two blind helper transcriptions G1 and G2 (Claude Opus 5.5); G1 normalised to G2's names, 77.7% agreement, 107 blocks, nearly all naming; G2 kept (`inputs/settled.txt`).

## Exposure before the freeze
The builder read the clear text (e.g. "el pensiero dela S.V. e bonissimo", "che Sforza(?) lontano", "qualche di fine che le admisa dele cose") and the key's word list. No decoding with the key was run or looked at. Run before the freeze, without values: count of unparsed signs (33 holes), shuffled-key nulls and positive controls (`calibration_G.txt`).

## Fixed decoding rules (`decode_G.py`)
Strips in order G01-G20; clear text replaced by a run break. Greedy longest match up to 4 tokens over the key's signs; at each length exact first, then one token with its trailing dots or bars dropped (flagged doubtful). Dots, virgules and dashes left over are separators; unknown signs are holes. Precedence when a sign is listed twice: alphabet, double letters, words, names, nulls. The group "6' c c {loop/}" is taken as the key's first null group (8ap); "‡" is o (alphabet) though it is also in the null row.

## Measurement (`measure_G.py`, run once)
Coverage of spelled letters by Italian words of 4+ letters (`lex_italian.txt`), against 1,000 keys shuffling the letter values.
**Pass mark, fixed now: coverage at least 0.15 AND above all 1,000 shuffled keys.** Calibration: shuffled keys mean 0.018, max 0.072 (200); positive control (an Italian passage written for the purpose, enciphered with this key): clean 0.46, with 12% noise and 3% deletions 0.23-0.30.
Secondary: whether the decode reads as Italian joining the clear text. Words counted afterwards by hand, strictly.
