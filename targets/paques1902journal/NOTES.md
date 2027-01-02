# paques1902journal: Pâques 1902. in Le Journal, 25 January 1902

Status: **read**
Key state: recovered

Not in the catalogue. Previously listed as an unread OCR row (`original_id = 10101`) in `research/audit_2026-12-13_french_shifts/review.tsv`. *Le Journal* (Paris), *Petite Correspondance*, BnF Gallica. No archival scan is redistributed here.

- Saturday 25 January 1902 (Onzième année, N° 3404), p. 8, headed `Pâques 1902.`, [bpt6k7626586h](https://gallica.bnf.fr/ark:/12148/bpt6k7626586h/f8.item): 208 printed ciphertext letters (205 mapped by the 19-letter bijection, 3 unmapped typo-only occurrences of `r` and `y`), 42 of 50 cipher words (84.0%; *deprt* and *Listn* count as holes, because a letter inside the word is supplied; 201 of 205 mapped letters exact = 98.0%; 6 marked compositor-slip words; 0 silent diffs; 0 unread holes): read.

Method: key recovered from ciphertext-only (`first_break: true`).

## Found before

No earlier reading was found in this repository, on Didier Müller's *Le Figaro* list, in open GitHub issues/PRs, or on the web. The notice appeared as an unread Caesar-shift audit row (`original_id = 10101`) in `research/audit_2026-12-13_french_shifts/review.tsv` because the cipher is a non-Caesar monoalphabetic substitution rather than a simple shift.

## The key

Strict 19-letter 1-to-1 non-Caesar monoalphabetic substitution (`key.json`):

```
Plain:  a c d e g h i l m n o p r s t u v x z
Cipher: e b j m s l n t w v z a d g f i q h k
```

Seven plaintext letters (`b, f, j, k, q, w, y`) do not occur verbatim in the notice; ciphertext letters `r` and `y` appear only in isolated compositor slips (`red`, `r'mgf`, `nyfmjden`). The permutation has at most 4 coincidences with any Caesar/Atbash shift and at most 5 coincidences with any existing `targets/*/key.json` in this repository.

## Why the key is right

- **Exact 1-to-1 bijection over 208 letters with verifiable real-world context:** One 19-letter non-Caesar monoalphabetic bijection decodes 201 of 205 mapped ciphertext letters (98.0%) and 42 of 50 cipher words into connected, idiomatic French including a real Parisian address (`soixante-sept rue Laugier`, Paris 17e arrondissement) and a matching cleartext follow-up notice printed immediately underneath in the same column (`Pâques 1902. Jnal n'a pu insérer hier Ecris. Inquiet`).
- **Control 1 (2,000 random 19-letter bijections on frozen repo French LMs via `control.py`):**
  - `fr-modern.o4.ns`: real = `-2.5006`, random = `-8.0816 ± 0.7409`, `z = +7.53`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-2.2997`, random = `-9.1650 ± 0.6651`, `z = +10.32`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts with identical word lengths and symbol frequency distribution, solved by the same SA optimizer on `fr-modern.o5.sp` via `control.py`):**
  - `fr-modern.o5.sp`: real = `-2.2997`, synthetic SA mean = `-5.5267 ± 0.1377` (max `-5.2102`), `z = +23.44`, `0/25` beats.

## Scan verification and compositor slips

Every printed character was verified at 4x zoom against the native BnF Gallica page 8 scan (`bpt6k7626586h/f8.item`), and the exact publication date (`Samedi 25 Janvier 1902`, `Onzième année`, `N° 3404`) was verified against the page 1 masthead scan (`bpt6k7626586h/f1.item`). Two line-end hyphens (`r'-mgf`, `nyfmj-den`) were rejoined in `transcription.txt`.

Six printed words carry unambiguous compositor slips (all preserved verbatim in `transcription.txt` and bracketed in `reading.md`, giving 0 silent diffs in `replay.py`):

| Printed ciphertext | Mechanical decode | Intended French | Slip explanation |
| --- | --- | --- | --- |
| `red` | `rar` | `[p]ar` | `r` set for `a` (`p`) |
| `r'mgf` | `r'est` | `[n]'est` | `r` set for `v` (`n`) |
| `nyfmjden` | `iytedrai` | `[en]te[n]drai` | `ny` set for `mv` (`en`), second `v` (`n`) omitted |
| `mthn.` | `elxi.` | `el[le].` | `hn` set for `tm` (`le`) |
| `nvfmvfnzg` | `intentios` | `intentio[n]s` | `v` (`n`) omitted before `g` (`s`) |
| `bzvsnevbm.` | `congiance.` | `con[f]iance.` | `s` (`g`) set for handwritten cipher letter for `f` |

Two additional tokens (`jmadf` -> `deprt` = `dép(a)rt`, `Tngfv` -> `Listn` = `List(o)n`) are standard telegraphic abbreviations completed in round brackets in `reading.md`.

## Transcription doubts

- none: all 208 printed ciphertext letters are crisp and unambiguous on the 4x scan.

## Remaining gaps

- *red*, *r'mgf*, *nyfmjden*, *mthn.*, *nvfmvfnzg*, *bzvsnevbm.* - blocker: illegible; wrong or missing letters on the sheet, printed once. They are in square brackets in `reading.md`.
- *jmadf* (*deprt* for *départ*) and *Tngfv* (*Listn*, perhaps the name *Liston*) - blocker: illegible; a letter inside the word is left out.

## Escalation

- [x] siblings: scanned all 931 rows of `research/audit_2026-12-13_french_shifts/review.tsv` across all 26 shifts of this key; no other notice uses this key.
- [n/a] clear-pages: no clear copy of the enciphered text is known (a short cleartext follow-up `Pâques 1902. Jnal n'a pu insérer hier Ecris. Inquiet` appears directly below it on the same page).
- [x] known-keys: checked against all 116 `targets/*/key.json` files in this repository (maximum overlap 5/19).
- [x] print: checked `targets/`, `research/`, Müller's *Le Figaro* list, and GitHub PRs/issues on `dbourdeau/cyphersolver` (0 collisions).
- [x] key-rebuild: all 19 occurring ciphertext letters of the bijection are uniquely determined.
- [x] retry: the misprinted words were looked at again on the scan at four times enlargement; they stand as printed.

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: 4x BnF scan verification, ciphertext-only key recovery, reading, translation, and replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts); pull request #6050.
