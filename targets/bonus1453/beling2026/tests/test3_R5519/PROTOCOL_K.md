# Frozen test plan, third test: the key "Cum Johanne bono de Mo[r]tano", Cremona, Biblioteca Statale, ms. Albertoni 97 c. 47r (new library scan, 1993 x 2926 px), on Johannes Bonus's letter DECODE R5519 (ASMi Carteggio Sforzesco cart. 1598)

Written 18 Dec 2026 by an AI agent (Claude Opus 5.5) for Andrew Beling's Historical Ciphers project, before R5519 was decoded with any key. Local only.

## Burnt material (not used here)
- Test 1 (12 Dec 2026) measured R5516 p. 1, all 20 lines (`output/decode_marburg_cremona_2026-12-12/famG/freeze/`).
- Test 2 (12 Dec 2026) measured R5522 p. 1, all 17 lines (`.../famG/freezeH/`).
- R5519 has never been decoded by this project with this key. Outside readings exist upstream (Jakub Frąckiewicz, `targets/bonus1453`, 16-17 Dec 2026) and prabal-rje's ciphertext-only decode (PR 825); the builder has not opened either reading of R5519. The builder has seen Frąckiewicz's key table (`key.tsv` upstream) while reading the brief; for that reason the builder made no shape-to-key decision: the key and the letter were read by two blind helpers, and the mapping of letter shapes to key signs was made by the key reader alone from isolated sign crops (below).

## Material (hashes in MANIFEST_K.txt)
- Key: `key_K_frozen.tsv`, converted mechanically from `../helper_key/key_K.tsv`, the blind reading of the new scan by helper K (Claude Opus 5.5), which saw only crops of c. 47r and a blank grid (no earlier key file, no letter). 23 alphabet columns with 31 signs, 12 double letters, 26 names, 19 words, 14 null units, two note signs. Year read independently by helper K and by the builder as MCCCCLIIJ = 1453.
- Letter: `letter_R5519.txt`, blind shape transcription of R5519 (22 cipher lines, 896 sign tokens) by helper L (Claude Opus 5.5) from 2.2x strips of DECODE's image (1736 x 1664 px), using a catalogue of helper K's labels and descriptions with all values removed (`../helper_letter/CATALOGUE_SHAPES.md`); 13 new labels where nothing fitted.
- Mapping: `mapping_K.tsv`, made by helper K from 87 single-sign crops of the letter (cut by helper L), without the letter's text and without decoding: for each letter label, the key sign it is by construction, or NONE. Used as given.

## Rules (`decode_K.py`)
First choices only (`A?|B` -> A). Clear text is a run break. Greedy longest match up to 3 tokens. Separators are skipped; unknown signs are holes. The sheet's own rule: everything between the note's two signs (BRACKET_OPEN ... BRACKET_CLOSE) is null. Word and name signs are word breaks.

## Measurement (`measure_K.py`, run once per arm)
Coverage of spelled letters by Italian words of 4+ letters (`lex_italian.txt`, the list of tests 1-2), against 1,000 keys shuffling the letter values among the key's letter signs.
- **Arm M (primary): letter labels mapped by `mapping_K.tsv`. Pass mark, fixed now: coverage at least 0.20 AND above all 1,000 shuffled keys.** (0.20 rather than a higher bar because the noisy positive control fell to 0.24 in one seed; 0.20 is about twice the highest shuffled score seen.)
- Arm S (secondary, reported): no mapping (new labels are holes; 194 holes). Mark: coverage at least 0.15 AND above all 1,000 shuffled keys.
Calibration before the freeze (`calibration_K.txt`; no letter values used): Italian passage enciphered with the frozen key, clean 0.676, with 15% tokens replaced from the letter's own tokens and 3% dropped 0.24-0.39; shuffled-key maxima 0.07-0.11; on the letter, shuffled keys (200) mean 0.012, max 0.058 (arm S).

## Afterwards (not scored)
If the pass mark is met: read the decode as Italian, settle doubtful signs on the image, and count cipher words read against all cipher words (the project's 95% count). If not: decide between wrong key, other version of the key, or letter transcription as the limit.
