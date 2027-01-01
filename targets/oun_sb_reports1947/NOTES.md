# OUN Security Service Reports on Terrains "Hory", "Step", and "Lis" (1946–1947)

- **Status**: in progress
- **Catalogue ID**: `#13071`
- **Shelfmark**: Sectoral State Archive of the Security Service of Ukraine (ГДА СБУ), Kyiv, f. 13, spr. 376, vol. 49, ff. 318 and 333–336
- **Online scans**: Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), records `6490`, `6494`, `6495`, `6496`, `6497`
- **Date**: October 1946 – November 1947
- **Authors / Signatories**: OUN Security Service (SB) officers signing **"Вівчар"** (ff. 318, 334, 335) and **"Чор-енко"** (ff. 333, 336)
- **Plaintext language**: Ukrainian (Northwestern Ukrainian Lands / PZUZ: Rivne, Volyn, and Polissia)

> **The names.** The people in this file stand under cover names, which are kept, and no private person is named, so nothing was masked here (looked through by the maintainers, 31 December 2026).

## Prior Work

`catalogue.json` `#13071` (`vetting.key_held`) records that **Daniel Bourdeau** (with Claude Opus 5.6) recovered the period-5 shift key (`0-1-9-4-8`) on **23 December 2026** and held an unpublished draft reading of sample words ("опанованих сіл", "юнаків", "симпатиків", "робітників", "надрайон"; full texts were not written out and the values of the figure table were not worked out). The present folder is an **independent re-solution and full write-up** of all five sheets, adding the recovery of the 10-letter figure substitution table (`ДНІПРОСЛУЧ = 1234567890`); it is not a first break of the alphabetic cipher.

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
- **f. 333 (`6494`)**: Organizational status of terrain **"Степ"** ("Steppe") as of 15 October 1946, covering nadraions "Vaha", "Pole" (reported as fully controlled by "Dalekyi"), and "Zvir" (Sarny, Dubrovytsia, Rokytne, Volodymyrets, Davyd-Haradok), with biographical sketches of commanders and a note on a rogue deserter group under Holub.
- **f. 334 (`6495`)**: Supplement to the summary of terrain **"Ліс"** ("Forest") (November 1947), detailing Okruhas I, II, and III, their 5 organizational units each, leaders, typewriters/duplicators, and 4 SB investigators.
- **ff. 335–336 (`6496` & `6497`)**: Complete 25-column statistical table of the underground network across Okruhas I–III of terrain "Lis" (f. 335) together with its fully enciphered 25-item column legend (f. 336).

## Verification

- **Statistical control** (`control.py`): Using an out-of-sample Ukrainian character bigram model trained strictly on the clear Ukrainian prose of the same five documents, the key `[0, 1, 9, 4, 8]` scores `-2.9827` vs. null mean `-4.3098 ± 0.0800` across 2,000 random period-5 keys (**Z = +16.60**, 0/2,000 exceedances, *p* = 0.0005). All 202/202 figure-cipher glyphs belong to `ДНІПРОСЛУЧ`.
- **Key replay** (`replay.py` / `replay.json`): `349` of `467` cipher words (`74.7%`) match the key output exactly, with `118` holes: `84` bracket-marked words and `34` unread ones (`[…]`, and 5 marked words beside them that the aligner takes with them) and **0.0% unmarked differences**. Because the exact word share (`74.7%`) is below the 80% open-avenues threshold and the 95% read bar with workable gaps, this target is filed as **in progress** (`outcome.class: "not read"`).

## Remaining gaps

- **118 cipher words that are not exact (`84` bracket-marked, `34` unread `[…]`) across ff. 318 and 333–336** (`blocker: workable`): Under README Conventions (19 Nov 2026), every word containing a bracket-corrected or supplied letter counts as a hole (`118` of `467` cipher words, leaving `349/467 = 74.7%` exact). Most of these arise from faint typewriter ink on carbon copies (`6495`, `6497`), Cyrillic glyph confusions (`и`/`й`, `о`/`с`, `п`/`н`, `ц`/`щ`), or local key-phase slips in multi-word cipher runs. Re-checking those 118 words against high-resolution crops of the five archival scans is workable and can separate scan-transcription slips from genuine archival typist errors.

Maintainer note, 28 December 2026: a name of a person (cover names included) stands in `reading.txt` and `translation.txt` only when the key gives every letter. The others, and the two place or unit names with one letter or none from the key (`С[толін]`, `[Земляусек]`), are now `[…]`. `decryption.txt` keeps what the key gives for each.

The upper half of record `6490` and the whole of record `6497` were compared with the scans; `6494`, `6495` and `6496` were not. Most marked words in the compared parts come from the transcription, not from the sheet. Read from the scan and decrypted with the same key:

| Record | On the scan | Gives | In `transcription.txt` |
|---|---|---|---|
| 6490, title | `Осйдх` | орган | `Осйцх` |
| 6490, 1 | `Отяфпг` | остріг | `Отяфюг` |
| 6490, 2 | `Вїуццр` | віктор | `Вїущр` |
| 6490, 3 | `Кпюдш` | косар | `Кпюш` |
| 6490, 5 | `Рфюфй` | русрд (not a name yet) | `Рюфй` |
| 6490, 8 | `Отяфцжэвг` | острожець | `Отяфцжєфг` |
| 6497 | `іоккііеьдуьоч` | індивідуально | `іоккіієьдуьоч` |
| 6497 | `рщтіеелсц` | проведено | `рцтієзлец` |
| 6497 | `бпттіиц` | бойових | `биттіиц` |
| 6497 | `сцчзон` | сходин | `оцчзон` |

These corrections are not yet in `transcription.txt`.

## Escalation

1. Re-examine high-resolution crops for all 118 cipher words that are not exact on ff. 318 and 333–336 (`avr.org.ua` records `6490`, `6494`, `6495`, `6496`, `6497`) to correct any transcription misreadings.
2. Separate confirmed archival typist errors (verifiable on the scan) from remaining doubtful letters, and document every irreducible archival slip in a `## Transcription doubts` table.
3. Re-run `replay.py`, `docs/_replay.py`, and `control.py` after the scan audit to determine whether exact word share reaches the 80% open-avenues tier or the 95% read bar.
