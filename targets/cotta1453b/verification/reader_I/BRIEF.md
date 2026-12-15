# Blind transcription of 15th-century cipher letters with a fixed sign catalogue (reader I, 14 Dec 2026)

Your folder holds:
- `key/`: crops of the cipher signs of a key sheet, with every plaintext label cut away (you are not told the values).
- `key_catalogue.tsv`: an existing catalogue of those key signs: position id, shape token, short description. Position ids refer to the crops: `A1.nn`, `A2.nn` = rows 1 and 2 of `A_alpha_signs_part1-3.png` (row 1: 23 signs, row 2: 19 signs, read part1 -> part3, overlapping signs listed once); `A3.nn` = the few row-3 signs, standing under row-2 sign nn; `B01-B11` = `B_word_signs.png` left to right; `C..` = `C_extra_signs.png`; `D1.01-24` = `D1_col1_top.png` then `D2_col1_bottom.png`; `D2.01-24` = `D3_col2_top.png` then `D4_col2_bottom.png` (first cut sign of D4 = row 13 again); `D3.01-12` = `D5_col3.png`; `E01-E28` = `E1_list_top.png` then `E2_list_bottom.png`.
- One or more letter folders (`R....`), each with every manuscript line cut in three overlapping parts `Lnn_1/2/3.png` (left to right, about 120 px overlap: list each sign once). A crop may show bits of the lines above/below; transcribe only the line the crop is centred on.

Job: transcribe every sign of each letter, using the catalogue's tokens. Do not try to decipher; that is not wanted.
1. First study the key crops against the catalogue until you know each token's shape, especially the small marks (dots, bars, rings, tails, the hooked-v "Y" family, the reversed-c "rc" family, the "t" family, the 7/8/ring family, the "n" family).
2. For each letter write `<letter>.txt`, one output line per manuscript line: `Lnn: tok tok / tok ...`. A compound sign (a base with a letter or ring attached, as in the D and E families) is ONE token. Use ` / ` for clear word gaps.
3. Ordinary handwriting (Italian/Latin words written normally, e.g. "et como ha ditto", "bus", "data ut in litteris", signatures) goes as `<clear>text</clear>`; read it as best you can.
4. A sign not in the catalogue: `{short description}`, reused consistently. Doubt: `tok1?|tok2`. Unreadable: `[illegible]`.
5. Write `doubts_<letter>.md` with the 10-20 places you were least sure of.
6. Then `shasum -a 256` of your output files into `SHA256SUMS_reader.txt`.
Use only the files in your folder; do not open anything else in the project and do not use the internet.

## Exemplars (read this before step 2)
`exemplars/` holds enlarged signs cut from another letter in the same cipher, the catalogue descriptions say which file shows which token. The following shapes are easy to merge and must be kept apart:
- `lamf` (lambda with a foot at the base of the left leg) is not `lam` (plain lambda, often with a dot inside) and not `lam@` (lambda with a ring at the apex);
- `arck` (big X whose lower-right foot ends in a ring) is not the hooked-v family `Y...`;
- `7/` (a 2 or 4 crossed by an upright) and `z'` (a flat 2/z with a small mark above) are catalogue signs: use them rather than new tokens.
If in doubt between two of these, write `tok1?|tok2`.
