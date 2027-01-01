# Autobiography of M. M., cover name "Monomakh" (also "Mil"), 27 November 1948 (Catalogue #13074)

**Status:** read (6 cipher spans across pages 1 and 7; 94/94 cipher letters exact = 100.0%, 14/14 cipher words exact = 100.0%, 0 holes).

**Not a first break.** Daniel Bourdeau (23 December 2026) recovered this key and noted a draft reading in `research/hunt_2026-12-23/east_db/held.json`. The work in this folder was done without it.

> **The name.** This is the personal file of a private person, whose family may be living. The author's name is given by
> initials and the home village only by its county, in every file of this folder (maintainers, 31 December 2026). Cover
> names are kept. The cipher signs are kept as they stand on the sheet; the masked words were exact before they were
> masked and are counted so. The key and the cipher signs are published as before, so a determined reader could still work the masked words out.

## Document & Source
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-73-1-361`.
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [24959](https://avr.org.ua/viewDoc/24959) (7 typewritten pages; clear Ukrainian autobiography on pp. 1–7 with 6 all-caps spaced cipher spans on pp. 1 and 7).
- **Date & author:** 27 November 1948 (`Постій, дня 27.11.1948 р.`), autobiography of **M. M.** (born 1909 in a village of Liubachiv county), pseudonyms **"Monomakh"** (held in Zakerzonnia) and **"Mil"**.

## Cipher System & Key
- **System:** Period-6 Gronsfeld (polyalphabetic Caesar) shift **`[2, 5, 1, 5, 1, 2]`** over the standard pre-1990 32-letter Ukrainian alphabet (`а б в г д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`, without `ґ` and with `ь` at position 31).
- **Reset rule:** The 6-digit key resets to position 0 at the start of each cipher span (and between the village name and the county name `Любачівського повіту` on page 1).

## Decrypted Passages
- **Page 1, line 1 (name):** `О Е Ч І Г М Р С І Ю Б Л Н У` -> **М. М.** (surname and forename, 14 letters; masked).
- **Page 1, lines 1–2 (birthplace):** `М У С У Г Ї Ш Г М М Т Р Д Е` / `Н В В Е Ш Й Д Ц А П П Е Р Ф П Ж Ї Ф Х` -> **(village name masked), Любачівського повіту** (a village of Liubachiv county).
- **Page 1, line 4 & Page 7, signature (pseudonyms):** `О У О У Н В Ч С Ї Р А` -> **Мономах Міль** (Monomakh, Mil).
- **Page 7, Remark 2 (current post):** `Ю І Х У Н Ф Ж Ю И Ж Є П В Ф С Л О В Є Х Б О П П Й` -> **шефом техзвена при надрайоні** [78] ("chief of the technical unit [tekhzveno] attached to Super-district 78").

## Transcription doubts
- None: all 94 cipher letters are cleanly typewritten in spaced capitals on 220-DPI scans and 2x crops, and every single letter matches the mechanical decryption 100.0% without emendation.

## Verification
- **Replay:** `docs/_replay.py monomakh1948 --check` confirms 94/94 units exact (100.0%), 6/6 spans exact (100.0%), 0.0% unmarked.
- **Statistical control:** `control.py` evaluates `[2, 5, 1, 5, 1, 2]` against 5,000 random period-6 digit keys (`0..9`) and 5,000 random period-6 full-alphabet keys (`0..31`) on a disjoint Ukrainian bigram LM (`z >> 5`, `0/5000` exceedances).
