# Blind reader G: one sign catalogue for a key sheet and a cipher letter (14 Dec 2026)

You see photographs of 15th-century Italian chancery documents:
1. `key/`: crops of the cipher signs of a key sheet, every plaintext label cut away. You are not told the values.
2. `letter/`: a cipher letter of 21 lines, each cut in three overlapping parts `Lnn_1/2/3.png` (left to right, about 120 px overlap: list each sign once). A crop may show bits of the neighbouring lines; transcribe only the line it is centred on.

Your job is to name shapes, not to decipher. Do not guess at plaintext.

## Step 1. Key catalogue (`key_catalogue_G.tsv`, columns pos, token, short description)
- `A_alpha_part1.png` + `A_alpha_part2.png`: one table of signs in three rows. Part 2 repeats the last column of part 1 (list it once). Row 1 has 25 signs, row 2 has 25, row 3 has 5 scattered signs. Ids `A1.01`-`A1.25`, `A2.01`-`A2.25`; row 3: `A3.nn` with nn the row-2 sign it stands under.
- `B_word_signs.png`: 10 signs left to right, `B01`-`B10` (dots are separators, not signs).
- `C_null_signs.png`: 6 items left to right, `C01`-`C06` (each item may be several marks; the long underline strokes are part of the page ruling).
- `D1_col1_a.png` (14 rows) then `D2_col1_e.png` (15 rows): `D1.01`-`D1.29`. `D3_col2_i.png` (15 rows) then `D4_col2_o.png` (its first, cut sign repeats D3's last row; then 15 rows): `D2.01`-`D2.30`.
- `E1_names_left.png` (7 signs) then `E2_names_right.png` (27 signs): `E01`-`E34`.

## Step 2. Letter (`letter_G.txt`)
One output line per manuscript line: `Lnn: tok tok / tok ...`. Use the catalogue tokens; when a letter sign has the same shape as a key sign use exactly that token. Watch small marks (dots, bars, rings, tails, the d/p/b-with-letter compounds). A compound sign (a base with a letter, ring or mark attached, as in the D columns) is ONE token. A shape not in the key gets `{description}`, reused consistently. Doubt: `tok1?|tok2`. Unreadable: `[illegible]`. Word gaps: ` / `. Ordinary handwriting (e.g. "Post data", "data ut in litteris", a signature) as `<clear>text</clear>`.

## Token rules
Short ASCII names, one token per sign, no spaces inside a token, and never use the characters `|`, `/`, `?`, `{`, `}` or `<` inside a token name. Marks appended: `^` bar above, `_` bar below, `'` dot above, `:` two dots, `@` small ring above, `~` wave, `x` crossed.

## Output
`key_catalogue_G.tsv`, `letter_G.txt`, `doubts_G.md` (10-20 least sure places), then `shasum -a 256` of these into `G.sha256`. Use only the files in this folder; do not open anything else and do not use the internet.
