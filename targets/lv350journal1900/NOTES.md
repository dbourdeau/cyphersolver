# lv350journal1900: Le Journal personal notices headed L. V. 350. (Dec 1900 – Oct 1901, three notices)

Status: **read**
Key state: recovered

Not in the catalogue. Previously logged as unread OCR rows (`10433`, `10021`, `10280`) in `research/audit_2026-12-13_french_shifts/review.tsv`. *Le Journal* (Paris), *Petite Correspondance*, BnF JOD-220. No archival scan is redistributed here.

- 24 December 1900, p. 6, [bpt6k7623365q](https://gallica.bnf.fr/ark:/12148/bpt6k7623365q/f6.item): 22 of 22 cipher words exact (100.0%), read
- 18 January 1901, p. 6, [bpt6k7628687w](https://gallica.bnf.fr/ark:/12148/bpt6k7628687w/f6.item): 16 of 16 cipher words exact (100.0%), read
- 11 October 1901, p. 5, [bpt6k7624217m](https://gallica.bnf.fr/ark:/12148/bpt6k7624217m/f5.item): 17 of 19 cipher words exact (2 marked tokens: `Mi` -> `Tp` [Mi?], `ay.` -> `hf.` [af.?]), read

55 of 57 cipher words read verbatim from the recovered key (96.5%), 211 of 215 ciphertext letters exact (98.1%), 0 unmarked diffs. Method: key recovered from ciphertext-only (`first_break: true`).

## Found before

No earlier reading was found in this repository, on Didier Müller's *Le Figaro* list, in open GitHub issues/PRs, or on the web. The three notices were previously logged as unread rows in `research/audit_2026-12-13_french_shifts/review.tsv` because the 26-letter Caesar audit missed the 25-letter French-alphabet shift omitting `w`.

## The key

25-letter French-alphabet shift (`+18` / `-7 mod 25`, omitting `w`; `key.json`):

```
Plain:  a b c d e f g h i j k l m n o p q r s t u v x y z
Cipher: s t u v x y z a b c d e f g h i j k l m n o p q r
```

## Why the key is right

- **Joint key across three notices:** One 25-letter `-7` shift recovered from the three `L. V. 350.` notices (215 ciphertext letters across 57 words) decodes 55 of 57 cipher words verbatim (96.5%; 100.0% on both 24 December 1900 and 18 January 1901) into connected telegraphic French signed *Moumi* (`fhnfb`).
- **Control 1 (2,000 random 25-letter bijections on frozen repo French LMs):**
  - `fr-modern.o4.ns`: real = `-3.4737`, random = `-7.9750 ± 0.6290`, `z = +7.16`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-2.9966`, random = `-8.8287 ± 0.5531`, `z = +10.54`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts solved by SA on `fr-modern.o5.sp`):**
  - `fr-modern.o5.sp`: real = `-2.9966`, synthetic SA mean = `-6.0369 ± 0.1704` (max `-5.6494`), `z = +17.84`, `0/25` beats.

## Remaining gaps

- `Mi` (`Tp`) and `ay.` (`hf.`) in 11 October 1901 — blocker: short two-letter abbreviations or printed slips whose exact expansion (`Mi` / `af.`) is inferred from context.

## Escalation

- [x] siblings: all `review.tsv` rows were scanned with the `-7 mod 25` key; all three `L. V. 350.` notices are included here.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: checked against all `targets/*/key.json` files (0 overlaps >= 10/25).
- [x] print: checked `targets/`, `catalogue.json`, `research/`, GitHub issues/PRs, and web search.
- [x] key-rebuild: complete 25-letter French-alphabet shift (`-7 mod 25`, omitting `w`).
- [x] retry: every letter verified visually on 2x native BnF Gallica IIIF crops.

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: BnF scan verification, ciphertext-only key recovery, readings, translations, replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts).
