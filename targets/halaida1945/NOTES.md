# UPA Unit Halaida II Strength Report, 21–22 November 1945 (Catalogue #13070)

**Status:** read in part (19 column headings + 2 remarks; 45 of 48 cipher words exact = 93.8%; 3 words with supplied letters: a slip `2/4` for `12/4` in Col 10, two signs torn away in Col 11, one stained sign in Col 14; 252 of 253 legible fractions exact).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break.** Daniel Bourdeau (22 December 2026) recovered this key and noted a draft reading in `research/hunt_2026-12-22/ukraine_russia/held.json`. The work in this folder was done without it.

## Document & Source
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-12-031`.
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [28237](https://avr.org.ua/viewDoc/28237) (1 handwritten squared-paper sheet).
- **Date & unit:** Status as of 21 November 1945 (`Стан з дня 21.11.1945`), billet 22 November 1945 (`Постій 22.11.1945`), UPA sub-unit **"Halaida II"** (`Галайда — ІІ`, Military District VO-2 "Buh", UPA-West).

## Cipher System & Key
- **System:** Two-part concealment:
  1. **Text cipher:** Monoalphabetic fraction substitution (`line/letter` coordinates drawn from a single Ukrainian key text, 28 distinct fractions mapping 1-to-1 to 28 Ukrainian letters; `key.tsv`).
  2. **Numeric concealment:** Every strength/ammunition total in the table has one dummy digit prepended and one dummy digit appended, as explicitly instructed by Remark 1 (`В усіх цифрах відтяти одну першу цифру і одну останню — решта вважати за дійсний стан`).

## Historical Summary
A weapons and ammunition return for UPA sub-unit **Halaida II** as of 21 November 1945 (billet 22 November 1945). Stripping the first and last dummy digits from the 19 columns yields the unit's real armament: 5 Russian light machine guns, 1 German machine gun, 13 Russian rifles, `[?]` German rifles (stained middle digit), 10 PPSh and 2 PPD submachine guns, 6 pistols, 2,850 rounds of Russian ammunition, 2,190 rounds of German ammunition, 1,920 rounds of submachine-gun (Schmeisser) ammunition, 11 defensive and 17 offensive grenades, 1 ten-round semi-automatic rifle (SVT), 1 flare pistol, 8 flares, 12 entrenching shovels, 1 bayonet, 5 compasses, and 1 pair of binoculars.

## Transcription doubts
- `амуні[ц]ія` (C10) - read: `2/4` (`у`) where `12/4` (`ц`) is wanted; checked: image (2x rotated crop), decode; a slip of the writer, who left out the leading `1` (C08 and C09 both write `12/4`).
- `обор[он]ні` (C11) - read: two fractions lost in a tear on the fold between `2/1` (`р`) and `1/7 3/2` (`ні`); checked: image, decode.
- Column 4 raw figure (`1[?]9`) - read: the middle digit(s) of the German rifles count lie under a dark brown stain; checked: image, decode (a plain figure, the key does not help).

## Remaining gaps

- `амуні[ц]ія` (C10): `2/4` for `12/4`, a slip of the writer - blocker: no-key-material
- `обор[он]ні` (C11): two signs torn away - blocker: illegible
- `ракетни[ц]и` (C14): one sign under a stain; its first figure is 2, no 1 before it can be seen - blocker: illegible

## Escalation

- [x] siblings: no other report with this key is known; `sambir_prop_1948` and `lemko_rolls_1946` have other key texts
- [x] clear-pages: one sheet only
- [x] known-keys: the values of the two other fraction ciphers do not fit
- [x] print: no reading found
- [x] key-rebuild: all 28 signs valued
- [x] retry: the three places looked at again, enlarged

## Verification
- **Replay:** `docs/_replay.py halaida1945 --check` confirms 0.0% unmarked differences (253/254 legible tokens exact = 99.6%).
- **Statistical control:** `control.py` evaluates the 28-fraction key against 5,000 random bijections using a disjoint Ukrainian character bigram LM (`z >> 5`, `0/5000` exceedances).
