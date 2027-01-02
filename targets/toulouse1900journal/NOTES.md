# toulouse1900journal: Le Journal personal notices 6 & 31. (May–June 1900, two notices)

Status: **read**
Key state: recovered

Not in the catalogue. Previously logged as unread OCR rows (`10049`, `10355`) in `research/audit_2026-12-13_french_shifts/review.tsv`. *Le Journal* (Paris), *Petite Correspondance*, BnF JOD-220. No archival scan is redistributed here.

- 9 May 1900, p. 6, [bpt6k7625309q](https://gallica.bnf.fr/ark:/12148/bpt6k7625309q/f6.item): 17 of 17 cipher words exact (100.0%, `vs` -> `ro` preserved as uncertain two-letter token), read
- 2 June 1900, p. 8, [bpt6k7625333c](https://gallica.bnf.fr/ark:/12148/bpt6k7625333c/f8.item): 12 of 13 cipher words exact (1 marked single-letter misprint `grqtekri` -> `cnmpagne` for `campagne`), read

29 of 30 cipher words read verbatim from the recovered key (96.7%), 146 of 147 ciphertext letters exact (99.3%), 0 unmarked diffs. Method: key recovered from ciphertext-only (`first_break: true`).

## Found before

No earlier reading was found in this repository, on Didier Müller's *Le Figaro* list, in GitHub issues/PRs, or on the web. Both notices were previously logged as unread rows in `research/audit_2026-12-13_french_shifts/review.tsv` because the 26-letter Caesar audit missed the 25-letter French-alphabet shift omitting `w`.

## The key

25-letter French-alphabet shift (`+4 mod 25`, omitting `w`; `key.json`):

```
Plain:  a b c d e f g h i j k l m n o p q r s t u v x y z
Cipher: e f g h i j k l m n o p q r s t u v x y z a b c d
```

## Why the key is right

- **Joint key across two notices:** One 25-letter `+4` shift recovered from the two May–June 1900 notices (147 ciphertext letters across 30 cipher words) decodes 29 of 30 words verbatim (96.7%, 146/147 letters = 99.3%) into connected French with one single-letter compositor slip (`grqtekri` -> `cnmpagne`).
- **Control 1 (2,000 random 25-letter bijections on frozen repo French LMs):**
  - `fr-modern.o4.ns`: real = `-2.2620`, random = `-7.9765 ± 0.6817`, `z = +8.38`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-2.0097`, random = `-9.3025 ± 0.6512`, `z = +11.20`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts solved by SA on `fr-modern.o5.sp`):**
  - `fr-modern.o5.sp`: real = `-2.0097`, synthetic SA mean = `-5.7614 ± 0.2158` (max `-5.3672`), `z = +17.38`, `0/25` beats.

## Remaining gaps

- `grqtekri` (`cnmpagne` for `campagne`) in 2 June 1900 — blocker: single-letter compositor slip (`r` for `e`).
- `vs` (`ro`) in 9 May 1900 — blocker: unclear two-letter abbreviation or slip in `prends ton [ro] entier`.

## Escalation

- [x] siblings: all `review.tsv` rows were scanned with the `+4 mod 25` key; both May–June 1900 notices are included here.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: checked against all `targets/*/key.json` files (0 overlaps >= 10/25).
- [x] print: checked `targets/`, `catalogue.json`, `research/`, GitHub issues/PRs, and web search.
- [x] key-rebuild: complete 25-letter French-alphabet shift (`+4 mod 25`, omitting `w`).
- [x] retry: every letter verified visually on 2x native BnF Gallica IIIF crops.

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: BnF scan verification, ciphertext-only key recovery, readings, translations, replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts).
