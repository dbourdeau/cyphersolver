# cheriegp1900journal: Le Journal personal notices headed G.P. and P. G. (chérie), October 1900 and February 1901 (two notices)

Status: **read in part**
Key state: recovered

Not in the catalogue. *Le Journal* (Paris), *Petite Correspondance*, BnF JOD-220. No archival scan is redistributed here.

- 27 October 1900, p. 8, headed `G.P.`, [bpt6k76233078](https://gallica.bnf.fr/ark:/12148/bpt6k76233078/f8.item): 11 of 15 words (73.3%; 74 of 77 letters exact), 4 printed slips, read in part: the bar is 75% of the words.
- 23 February 1901, p. 8, headed `P. G.`, [bpt6k76287239](https://gallica.bnf.fr/ark:/12148/bpt6k76287239/f8.item): 14 of 17 words (82.4%; 75 of 78 letters exact), 3 printed slips, read.

25 of 32 words read (78.1%; 149 of 155 letters exact). Strict count of the review: a word with a wrong, missing or supplied letter inside it is a hole. Method: key recovered from ciphertext-only.

## Found before

This project's review of French newspaper notices (13 December 2026, PR #2206, rows 10022 and 10203) lists both notices with a shift and near-readable machine text, so the step was known there; it has no reading. No other earlier reading was found.

## The key

25-letter Caesar shift (+6, omitting `w`) (`key.json`):

```
Plain:  a b c d e f g h i j k l m n o p q r s t u v x y z
Cipher: g h i j k l m n o p q r s t u v x y z a b c d e f
```

21 of the 25 ciphertext letters occur across the two notices (155 enciphered letters total; `e, f, m, r` do not occur).

## Why the key is right

- **Joint key across both notices:** A single 25-letter Caesar shift (+6, omitting `w`) decodes both notices (headed `G.P.` and `P. G.`, four months apart) into connected telegraphic French sharing the exact vocabulary `inkyok` (*chérie*) and `akshygzzk` (*t'embrasse*), with 149 of 155 enciphered letters exact (96.1%).
- **Control 1 (2,000 random 25-letter bijections on frozen repo French LMs):**
  - `fr-modern.o4.ns`: real = `-2.7473`, `z = +7.88`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-2.5286`, `z = +10.70`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts with identical word lengths and symbol frequency distribution, solved by SA on `fr-modern.o5.sp`):**
  - `fr-modern.o5.sp`: real = `-2.5286`, synthetic SA mean = `-5.4940 ± 0.2003` (max `-4.9741`), `z = +14.81`, `0/25` beats.

## Scan verification and printed slips

Both notices were visually verified at 2x zoom against the native BnF Gallica IIIF scans (`bpt6k76233078/f8` and `bpt6k76287239/f8`). All 7 marked words in `reading.md` reflect genuine single-letter printed slips visible in the scans:

- 27 October 1900 (`G.P.`): `zgcuoq` -> `savoik` (`savoi[r]`, `q` for `y`); `sokd` -> `miex` (`mie[u]x`, omitted `b`); `vbgtj` -> `puand` (`[q]uand`, `v` for `x`, cf. `xbgtj` = `quand` in the second notice); `ayosk` -> `trime` (`t'[a]ime`, `y` for `g`).
- 23 February 1901 (`P. G.`): `cgog` -> `vaia` (`vai[s]`, `g` for `z`); `zubs` -> `soum` (`sou[v](ent)`, `s` for `c`); `skst` -> `memn` (`mêm[e]`, `t` for `k`). Telegraphic abbreviations `pourq(uoi)`, `nouv(elles)`, `sou[v](ent)`, `resta(nte)`, and `touj(ours)` are completed in parentheses in `reading.md`.

## Remaining gaps

- Seven words with one wrong or missing letter (*savoik*, *miex*, *puand*, *trime*, *vaia*, *soum*, *memn*) - blocker: illegible; the slips are on the sheet, and each notice is printed once.

## Escalation

- [x] siblings: the machine text of the project's review has eight more notices that this key reads and that seem to carry the same heading: 9 June, 30 June, 28 July, 25 August, 6 October and 13 October 1900, 1 January and 28 February 1901 (rows 10010, 10313, 9857, 10056, 9886, 10325, 9768, 10195). They are not copied from the page yet.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: checked against all French newspaper keys in `targets/` and `research/`.
- [x] print: checked `targets/`, `catalogue.json`, `research/`, Müller's *Le Figaro* list, open GitHub issues/PRs, and web search.
- [x] key-rebuild: 25-letter Caesar shift (+6, omitting `w`) determined unambiguously across 21 occurring symbols.
- [x] retry: every letter verified directly against the 2x BnF Gallica scans.

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: discovery, 2x BnF scan verification, ciphertext-only key recovery, readings, translations, and replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts); pull request #6058.
- The project's review of 13 December 2026 (PR #2206): the shift and the machine text.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [G.P., Le Journal, 27 October 1900](https://www.ww1ciphers.com/m/16559). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 73% letter for letter. State kept: no higher state by our count.
- [P. G., Le Journal, 23 February 1901](https://www.ww1ciphers.com/m/16560). 74% of the words of his text stand without brackets. Our own key on our own transcription gives 63% letter for letter. State kept: no higher state by our count.
