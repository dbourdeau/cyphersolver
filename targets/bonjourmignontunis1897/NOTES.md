# bonjourmignontunis1897: La Dépêche tunisienne personal notices headed 18 juin. (Bonjour mignon), 1897-1898 (two notices)

Status: **read**
Key state: recovered

Not in the catalogue. Previously held as unsolved in `research/audit_2026-12-13_french_shifts/review.tsv` (original IDs `10507`, `10473`). *La Dépêche tunisienne* (Tunis), *Petite Correspondance*, BnF Gallica. No archival scan is redistributed here.

- 4 November 1897, p. 4, [bpt6k579439v](https://gallica.bnf.fr/ark:/12148/bpt6k579439v/f4.item): 73 of 76 cipher words (3 marked typesetting slips), read
- 12 March 1898, p. 4, [bpt6k5795272](https://gallica.bnf.fr/ark:/12148/bpt6k5795272/f4.item): 112 of 115 cipher words (2 marked typesetting slips, and *va s* for *vais*), read

185 of 191 cipher words read (96.9%). Strict count of the review: a word with a wrong, missing or supplied letter inside it is a hole. Method: key recovered from ciphertext-only.

## Found before

This project's review of French newspaper notices (13 December 2026, PR #2206) lists both notices with a shift and near-readable machine text, so the step was known there; it has no reading. No other earlier reading was found. Neither notice came out clean in that 26-letter shift audit in `research/audit_2026-12-13_french_shifts/review.tsv` because the cipher omits `w` (shifting mod 25 rather than mod 26). This series (`18 juin.` / *Bonjour mignon*) is entirely distinct in key and correspondent from the `5x + 4` affine *La Dépêche tunisienne* series documented in `research/audit_2026-12-13_french_shifts/substitutions.tsv`. Five additional sibling notices in the same `18 juin.` series appear in `review.tsv` (`10462`, `10472`, `10478`, `10493`, `10500`).

## The key

25-letter French alphabet omitting `w`, shifted `+8 mod 25` on encryption (`-8 mod 25` on decryption, `key.json`):

```
Plain:  a b c d e f g h i j k l m n o p q r s t u v x y z
Cipher: i j k l m n o p q r s t u v x y z a b c d e f g h
```

23 of 25 ciphertext letters occur across the two notices (`h` and `s` do not occur).

## Why the key is right

- **Joint key across two long notices:** One 25-letter shift key decodes 908 ciphertext letters across two separate issues (November 1897 and March 1898) into fluent French correspondence naming *Tunis* and *Sfax*, with 185 of 191 cipher words verbatim (96.9%) and 0 unmarked diffs.
- **Control 1 (2,000 random bijections over the 23 occurring ciphertext letters on frozen repo French LMs):**
  - `fr-modern.o4.ns`: real = `-2.0430`, `z = +8.92`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-1.7068`, `z = +12.30`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts with identical word lengths and symbol frequency distribution, solved by the same SA optimizer on `fr-modern.o5.sp`):**
  - `fr-modern.o5.sp`: real = `-1.7068`, synthetic SA mean = `-6.5829 ± 0.0575` (max `-6.4278`), `z = +84.84`, `0/25` beats.

## Scan verification and transcription corrections

Both notices were visually verified at 2x zoom against native BnF Gallica IIIF crops (`bpt6k579439v/f4`, `bpt6k5795272/f4`), restoring exact headings (`18 juin. —` / `18 JUIN. —`), clear initials (`R. I. E.`), the trailing editorial rate notice in 12 March 1898, word-separating stops, and rejoining hyphenated line-breaks.

## Transcription doubts

- `idrjamb` (4 November 1897) - read: *aujbres*, for *auprès*, open; checked: image (by the contributor, at two times enlargement), decode; the letters stand so on the sheet; not compared again in our review.
- `mcaibomab` (4 November 1897) - read: *etrasgers*, for *étrangers*, open; checked: image (by the contributor, at two times enlargement), decode; the letters stand so on the sheet; not compared again in our review.
- `iqmvcxc` (4 November 1897, fold line) - read: *aientot*, for *bientôt*, open; checked: image (by the contributor, at two times enlargement), decode; the letters stand so on the sheet; not compared again in our review.
- `zdm'zdmb` (12 March 1898) - read: *que'ques*, for *quelques*, open; checked: image (by the contributor, at two times enlargement), decode; the letters stand so on the sheet; not compared again in our review.
- `bxdémvc` (12 March 1898) - read: *souéent*, for *souvent*, open; checked: image (by the contributor, at two times enlargement), decode; the letters stand so on the sheet; not compared again in our review.
- `ei b` (12 March 1898) - read: *va s*, for *vais*, open; checked: image (by the contributor, at two times enlargement), decode; the letters stand so on the sheet; not compared again in our review.

## Remaining gaps

- 4 November 1897: *idrjamb* (*aujbres* for *auprès*), *mcaibomab* (*etrasgers* for *étrangers*), *iqmvcxc* (*aientot* for *bientôt* on the bottom fold line) - blocker: illegible; wrong letters on the sheet, printed once.
- 12 March 1898: *zdm'zdmb* (*que'ques* for *quelques*), *bxdémvc* (*souéent* for *souvent*), *ei b* (*va s* for *vais*) - blocker: illegible; wrong or missing letters on the sheet, printed once.

## Escalation

- [x] siblings: at least ten more notices in the machine text of the project's review read with this key (rows 10462, 10465, 10466, 10472, 10475, 10478, 10479, 10481, 10493 and 10500), among them 31 July and 26 August 1897, 12 February, 26 May and 24 December 1898 and 23 February 1899. They are not copied from the page yet.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: compared with the other keys of the French newspaper notices; it is not the affine key of *La Dépêche tunisienne* and not the key of `avril20tunis1897`.
- [x] print: this repository, its issues and pull requests, and the web; only the project's own review of 13 December 2026 had the notices.
- [x] key-rebuild: the step is the best of all 25 in both notices by a wide gap; 23 of the 25 letters occur.
- [x] retry: the contributor checked the misprinted words again on the scan at two times enlargement.

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity (Gemini Neon): 2x BnF scan verification, ciphertext-only key recovery, readings, translations, and replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts); pull request #6055.
- The project's review of 13 December 2026 (PR #2206): the shift and the machine text.
