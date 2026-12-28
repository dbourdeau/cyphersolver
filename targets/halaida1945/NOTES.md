# UPA Unit Halaida II Strength Report, 21–22 November 1945 (Catalogue #13070)

**Status:** read (19 column headings + 2 remarks; 254 legible fraction tokens across 48 cipher words; 46/48 cipher words exact = 95.8%, 253/254 legible fractions exact = 99.6%; only 2 fractions lost to a physical paper tear in Col 11 `обор[он]ні` and 1 numeral slip `2/4` for `12/4` in Col 10 `амуні[ц]ія`).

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
- `амуні[ц]ія` (C10): 2x rotated crop shows `2/4` (`у`) instead of `12/4` (`ц`), a clear scribal omission of the leading `1` (C08 and C09 both write `12/4`). Checked: image, decode.
- `обор[он]ні` (C11): physical tear on the paper fold removes two fractions between `2/1` (`р`) and `1/7 3/2` (`ні`). Checked: image, decode.
- Column 4 raw figure (`1[?]9`): a dark brown stain obscures the middle digit(s) of the German rifles count. Checked: image.

## Verification
- **Replay:** `docs/_replay.py halaida1945 --check` confirms 0.0% unmarked differences (253/254 legible tokens exact = 99.6%).
- **Statistical control:** `control.py` evaluates the 28-fraction key against 5,000 random bijections using a disjoint Ukrainian character bigram LM (`z >> 5`, `0/5000` exceedances).
