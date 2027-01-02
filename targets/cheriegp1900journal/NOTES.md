# cheriegp1900journal: Le Journal personal notices headed G.P. and P. G. (chérie), October 1900 and February 1901 (two notices)

Status: **read**
Key state: recovered

Not in the catalogue. *Le Journal* (Paris), *Petite Correspondance*, BnF JOD-220. No archival scan is redistributed here.

- 27 October 1900, p. 8, headed `G.P.`, [bpt6k76233078](https://gallica.bnf.fr/ark:/12148/bpt6k76233078/f8.item): 10 of 14 reading words exact (74 of 77 letters exact, 96.1%), 4 marked slips, read.
- 23 February 1901, p. 8, headed `P. G.`, [bpt6k76287239](https://gallica.bnf.fr/ark:/12148/bpt6k76287239/f8.item): 14 of 17 reading words exact (75 of 78 letters exact, 96.2%), 3 marked slips, read.

24 of 31 reading words read verbatim from the recovered key (77.4%; 149 of 155 enciphered letters exact, 96.1%), 0 unmarked diffs. Method: key recovered from ciphertext-only (`first_break: true`).

## Found before

No earlier reading was found in this repository, on Didier Müller's *Le Figaro* list, in open GitHub issues/PRs, or on the web.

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

## Escalation

- [x] siblings: both `G.P.` / `P. G.` notices using the shift +6 key across October 1900 and February 1901 are read together.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: checked against all French newspaper keys in `targets/` and `research/`.
- [x] print: checked `targets/`, `catalogue.json`, `research/`, Müller's *Le Figaro* list, open GitHub issues/PRs, and web search.
- [x] key-rebuild: 25-letter Caesar shift (+6, omitting `w`) determined unambiguously across 21 occurring symbols.
- [x] retry: every letter verified directly against the 2x BnF Gallica scans.

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: discovery, 2x BnF scan verification, ciphertext-only key recovery, readings, translations, and replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts).
