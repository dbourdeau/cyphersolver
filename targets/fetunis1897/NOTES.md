# fetunis1897: F. / E. in La Dépêche tunisienne, 16 September 1897

Status: **read**
Key state: recovered

Not in the catalogue. Listed with near-readable machine text as row 10483 of `research/audit_2026-12-13_french_shifts/review.tsv`. *La Dépêche tunisienne* (Tunis), *Petite Correspondance*, BnF. No archival scan is redistributed here.

- 16 September 1897, p. 4, [bpt6k579406p](https://gallica.bnf.fr/ark:/12148/bpt6k579406p/f4.item): 11 of 11 cipher words exact (100.0%), 47 of 47 ciphertext letters exact (100.0%), read

11 of 11 cipher words read verbatim from the recovered key (100.0%), 0 holes, 0 unmarked diffs. Method: key recovered from ciphertext-only (`first_break: false`, see Found before).

## Found before

This project's review of French newspaper notices (13 December 2026, PR #2206) lists the notice as row 10483 with the reversed alphabet and the machine text *tzurzi je le aonheur de poser sur voslevres un douw aziser*. Its alphabet of 26 letters turned *a*, *b* and *x* into wrong letters; the rest is plain. It has no copy from the scan and no translation. No other earlier reading was found.

## The key

25-letter French-alphabet Atbash (reversed alphabet omitting `w`; `key.json`):

```
Plain:  a b c d e f g h i j k l m n o p q r s t u v x y z
Cipher: z y x v u t s r q p o n m l k j i h g f e d c b a
```

## Why the key is right

- **Exact 100% deterministic decryption:** 15 distinct ciphertext symbols over 47 ciphertext letters produce 11 connected French words (*Aurai-je le bonheur de poser sur vos lèvres un doux baiser???*) with zero errors (`voslevres` printed without an internal space).
- **Control 1 (2,000 random 25-letter bijections on frozen repo French LMs):**
  - `fr-modern.o4.ns`: real = `-1.9239`, random = `-7.9773 ± 0.8931`, `z = +6.78`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-1.8708`, random = `-9.1070 ± 0.8169`, `z = +8.86`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts solved by SA on `fr-modern.o5.sp`):**
  - `fr-modern.o5.sp`: real = `-1.8708`, synthetic SA mean = `-4.0230 ± 0.2007` (max `-3.6374`), `z = +10.72`, `0/25` beats.

## Transcription doubts

- none: the contributor's agent compared all 47 letters with the scan at 5x and lists no doubtful sign; the review did not open the scan.

## Remaining gaps

- None: every cipher word and letter is reproduced verbatim by the key.

## Escalation

- [x] siblings: all `review.tsv` rows were scanned with 25-letter Atbash; no other *La Dépêche tunisienne* `F.` / `E.` notice was found.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: standard 25-letter French Atbash (also seen in unrelated Paris newspapers such as `zazgilblas1892` and `mimosjournal1901`), here used by an unrelated Tunis correspondent `F.` / `E.`.
- [x] print: checked `targets/`, `catalogue.json`, `research/`, GitHub issues/PRs, and web search.
- [x] key-rebuild: complete 25-letter French-alphabet Atbash.
- [x] retry: every letter verified visually at 5x zoom on the native BnF Gallica IIIF scan (`bpt6k579406p/f4`).

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: 5x BnF scan verification, ciphertext-only key recovery, reading, translation, replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts); pull request #6085.
