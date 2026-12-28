# OUN Security Service Reports on Terrains "Hory", "Step", and "Lis" (1946–1947)

- **Catalogue ID**: `#13071`
- **Shelfmark**: Sectoral State Archive of the Security Service of Ukraine (ГДА СБУ), Kyiv, f. 13, spr. 376, vol. 49, ff. 318 and 333–336
- **Online scans**: Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), records `6490`, `6494`, `6495`, `6496`, `6497`
- **Date**: October 1946 – November 1947
- **Authors / Signatories**: OUN Security Service (SB) officers signing **"Вівчар"** (ff. 318, 334, 335) and **"Чор-енко"** (ff. 333, 336)
- **Plaintext language**: Ukrainian (Northwestern Ukrainian Lands / PZUZ: Rivne, Volyn, and Polissia)

## Cipher System

Two coupled substitution systems are used across all five sheets:

1. **Period-5 Periodic Shift Cipher (Alphabetic Text)**:
   - **Alphabet** (32 letters, no `ґ`, soft sign `ь` placed at the end; typewriter `э` represents `є`):
     `а б в г д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь` (indices 0–31).
   - **Key**: Repeating 5-step additive shift **`0 - 1 - 9 - 4 - 8`** (`C = (P + K[i mod 5]) mod 32`).
   - Within multi-word enciphered phrases (e.g., `Осй. тщеслзтіг` → `Орг. осередків`, `Пижххеоцв ио пщж. нвтяч юеслся` → `Пояснення до орг. звіту терену`), the key advances continuously across word boundaries and punctuation, resetting to phase 0 at the start of each new cipher run.

2. **10-Letter Figure Substitution Table (Previously Unsolved)**:
   - All numerals in quotes across the narrative reports and every cell of the 25-column statistical table on f. 335 (`record 6496`) are enciphered using a 10-letter non-repeating mnemonic keyword formed from two major Ukrainian rivers, **Dnipro** and **Sluch**:
     **`Д Н І П Р О С Л У Ч`** = **`1 2 3 4 5 6 7 8 9 0`**
   - Cross-checked independently by:
     - The sequential numbered lists in `record 6494` (`"Д"`, `"н"`, `"і"`, `"п"`, `"р"`, `"о"`, `"с"` = `1..7`),
     - The enciphered date on `record 6497` (`"нд.дд.дупо"` = **`21.11.1946`**, ten days before the sheet's clear signature date `1.XII.1946`),
     - Internal consistency constraints in `record 6496` (covered raions ≤ total raions: `15/17`, `21/23`, `10/17`) and `record 6490` (members ≤ total underground personnel in every raion).

## Summary of Contents

- **f. 318 (`6490`)**: Organizational status of terrain **"Гори"** ("Mountains") as of October 1946, listing 9 raions in Rivne/Volyn (Ostroh, Mizoch, Zdolbuniv, Rivne, Oleksandriia, Hoshcha, Olyka/Klevan, Ostrozhets, Teremne), their leaders, personnel counts, and leadership assessments.
- **f. 333 (`6494`)**: Organizational status of terrain **"Степ"** ("Steppe") as of 15 October 1946, covering nadraions "Vaha", "Pole" (reported as fully controlled by "Dalekyi"), and "Zvir" (Sarny, Dubrovytsia, Rokytne, Volodymyrets, Davyd-Haradok, Stolin), with biographical sketches of commanders and a note on a rogue deserter group under Holub.
- **f. 334 (`6495`)**: Supplement to the summary of terrain **"Ліс"** ("Forest") (November 1947), detailing Okruhas I, II, and III, their 5 organizational units each, leaders, typewriters/duplicators, and 4 SB investigators.
- **ff. 335–336 (`6496` & `6497`)**: Complete 25-column statistical table of the underground network across Okruhas I–III of terrain "Lis" (f. 335) together with its fully enciphered 25-item column legend (f. 336).

## Verification

- **Statistical control** (`control.py`): Using an out-of-sample Ukrainian character bigram model trained strictly on the clear Ukrainian prose of the same five documents, the key `[0, 1, 9, 4, 8]` scores `-2.9827` vs. null mean `-4.3098 ± 0.0800` across 2,000 random period-5 keys (**Z = +16.60**, 0/2,000 exceedances, *p* = 0.0005). All 202/202 figure-cipher glyphs belong to `ДНІПРОСЛУЧ`.
- **Key replay** (`replay.py` / `replay.json`): 467 cipher words (2,110 cipher tokens) verified 1-to-1 via deterministic Cyrillic→Latin transliteration; **0.0% unmarked differences** (all scribal/typewriter slips explicitly bracketed in `reading.txt`).
