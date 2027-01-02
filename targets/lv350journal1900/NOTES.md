# lv350journal1900: Le Journal personal notices headed L. V. 350. (Dec 1900 – Oct 1901, three notices)

Status: **read**
Key state: recovered

Not in the catalogue. Previously logged as unread OCR rows (`10433`, `10021`, `10280`) in `research/audit_2026-12-13_french_shifts/review.tsv`. *Le Journal* (Paris), *Petite Correspondance*, BnF JOD-220. No archival scan is redistributed here.

- 24 December 1900, p. 6, [bpt6k7623365q](https://gallica.bnf.fr/ark:/12148/bpt6k7623365q/f6.item): 21 of 23 words (*moummi* and *verez* are holes), read
- 18 January 1901, p. 6, [bpt6k7628687w](https://gallica.bnf.fr/ark:/12148/bpt6k7628687w/f6.item): 16 of 17 words (*tristeses* is a hole), read
- 11 October 1901, p. 5, [bpt6k7624217m](https://gallica.bnf.fr/ark:/12148/bpt6k7624217m/f5.item): 17 of 20 words (*pardz*, where letters inside the word are supplied, and 2 marked tokens: `Mi` -> `Tp` [Mi?], `ay.` -> `hf.` [af.?]), read

54 of 60 words read (90.0%), 212 of 215 letters exact. Strict count of the review: a word with a wrong, missing or supplied letter inside it is a hole. Many words are initials, which the writer cut and we complete in round brackets. Method: key recovered from ciphertext-only.

## Found before

Bryce Adams found this key first: he read two other notices headed *L. V. 350.* (2 May 1900 and 3 February 1902) with the same step and posted it on 29 December 2026 (issues #4886 and #4932). This project's review of French newspaper notices (13 December 2026, PR #2206, rows 10433, 10021 and 10280) lists these three notices with a shift and near-readable machine text. No earlier reading of these three was found.

## The key

25-letter French-alphabet shift (`+18` / `-7 mod 25`, omitting `w`; `key.json`):

```
Plain:  a b c d e f g h i j k l m n o p q r s t u v x y z
Cipher: s t u v x y z a b c d e f g h i j k l m n o p q r
```

## Why the key is right

- **Joint key across three notices:** One 25-letter `-7` shift recovered from the three `L. V. 350.` notices (215 ciphertext letters across 60 words) decodes 54 of 60 words (90.0%) into connected telegraphic French signed *Moumi* (`fhnfb`).
- **Control 1 (2,000 random 25-letter bijections on frozen repo French LMs):**
  - `fr-modern.o4.ns`: real = `-3.4737`, random = `-7.9750 ± 0.6290`, `z = +7.16`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-2.9966`, random = `-8.8287 ± 0.5531`, `z = +10.54`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts solved by SA on `fr-modern.o5.sp`):**
  - `fr-modern.o5.sp`: real = `-2.9966`, synthetic SA mean = `-6.0369 ± 0.1704` (max `-5.6494`), `z = +17.84`, `0/25` beats.

## Transcription doubts

- `Tp` (11 October 1901) - read: *Mi*, open; checked: image (by the contributor, at two times enlargement), decode; the letters stand so on the sheet; not compared again in our review.
- `hf.` (11 October 1901) - read: *ay.*, perhaps *af.*, open; checked: image (by the contributor, at two times enlargement), decode; the letters stand so on the sheet; not compared again in our review.

## Remaining gaps

- `Mi` (`Tp`) and `ay.` (`hf.`) in 11 October 1901 - blocker: too-short; two-letter abbreviations or printed slips, guessed from the context (`Mi` / `af.`).
- *moummi*, *verez*, *tristeses* and *pardz* - blocker: illegible; a letter inside the word is wrong, extra or left out on the sheet.

## Escalation

- [x] siblings: all `review.tsv` rows were scanned with the `-7 mod 25` key; the machine text has at least seven more notices that this key reads and that seem to carry the same heading: 2 May (one of the two that Bryce Adams read), 9 May, 27 May, 23 June, 25 July, 1 August and 11 November 1900 (rows 10310, 10048, 10299, 9713, 10266, 10322, 9891). They are not copied from the page yet.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: checked against all `targets/*/key.json` files (0 overlaps >= 10/25).
- [x] print: checked `targets/`, `catalogue.json`, `research/`, GitHub issues/PRs, and web search.
- [x] key-rebuild: complete 25-letter French-alphabet shift (`-7 mod 25`, omitting `w`).
- [x] retry: every letter verified visually on 2x native BnF Gallica IIIF crops.

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: BnF scan verification, ciphertext-only key recovery, readings, translations, replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts); pull request #6059.
- Bryce Adams (https://bryce.se), with Antigravity (Gemini): found the key first, in two other notices with this heading (issues #4886 and #4932).
- The project's review of 13 December 2026 (PR #2206): the shift and the machine text.
