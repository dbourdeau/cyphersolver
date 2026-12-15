# Blind reader B: one sign catalogue for a key sheet and a cipher slip (14 Dec 2026)

You see two things, both photographs of 15th-century Italian chancery documents:
1. `key/`: crops of the cipher signs of a key sheet, with every plaintext label cut away. You are not told the values.
2. `letter/`: a cipher slip, six lines, each cut in three overlapping parts (`M<line>_<part>.png`, parts 1-3 left to right, about 15 px overlap: do not read overlapped signs twice).

Your job is to name shapes, not to decipher. Do not guess at plaintext; there is nothing to gain from it.

## Step 1. Key catalogue (`key_catalogue_B.tsv`)
Give every sign on the key crops a position id and a shape token. Columns: `pos<TAB>token<TAB>short description`.
- `A_alpha_signs_part1-3.png` together are one table of three rows of signs (read part1, then part2, then part3; the parts overlap by a few signs, list each sign once). Row 1 has 23 signs, row 2 has 19, row 3 has 6 scattered signs. Ids: `A1.01`...`A1.23`, `A2.01`...`A2.19`; for row 3 give `A3.<nn>` where nn is the number of the row-2 sign it stands under (or nearest to).
- `B_word_signs.png`: 11 signs, ids `B01`-`B11` left to right (a sign may be two pieces; treat what stands together as one sign).
- `C_extra_signs.png`: a dotted list, ids `C01`... left to right, write each item as you see it.
- `D1_col1_top.png` rows 1-12 and `D2_col1_bottom.png` rows 13-24: ids `D1.01`-`D1.24`. `D3_col2_top.png` rows 1-13 and `D4_col2_bottom.png` (its first, cut sign is row 13 again) rows 13-24: ids `D2.01`-`D2.24`. `D5_col3.png`: ids `D3.01`-`D3.12`.
- `E1_list_top.png` and `E2_list_bottom.png`: one column of 28 signs (the first sign of E2 repeats the last of E1), ids `E01`-`E28`.

## Step 2. Letter (`letter_B.txt`)
Transcribe every sign of the slip left to right, one line of output per manuscript line: `L1: tok tok tok ...`.
- Use the catalogue tokens. When a letter sign has the same shape as a key sign, use exactly that key sign's token. When several key signs differ only by a small mark (dot, bar, ring, tail), look for the mark on the letter sign and pick accordingly; if you cannot see it, write `tok1?|tok2`.
- A shape that is not in the key at all gets a new token in braces, `{description}`, reused consistently.
- Keep word gaps: write ` / ` where the scribe leaves a clear gap between groups.
- Ordinary handwriting (Latin or Italian letters) goes as `<clear>text</clear>`.
- `[illegible]` where you cannot see.

## Token rules (one token per sign, no spaces inside a token)
Use short ASCII names you invent, for example `pi`, `phi`, `inf` (lying 8), `lam` (lambda), `hash`, `div` (dot-bar-dot), `o`, `3`, `9`, `7`, `bz` (a b joined to a z), and marks appended: `^` bar above, `_` bar below, `'` dot above, `:` two dots, `o` ring above written as `@` (e.g. `9@`), `~` tilde or wave, `/` stroke through. What matters is that the same shape always gets the same token and that a key sign and a letter sign of the same shape share one token.

## Output
Write `key_catalogue_B.tsv`, `letter_B.txt` and `doubts_B.md` (the 10-20 places you were least sure of, with the alternatives) into this folder. Then compute `shasum -a 256` of the three files into `B.sha256`. Use only the images here; do not open any other file in the project and do not use the internet.
