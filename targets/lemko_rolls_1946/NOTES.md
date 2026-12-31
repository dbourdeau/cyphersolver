# UPA Platoon Rolls from the Lemko Region (c. 1946)

- **Catalogue ID:** #13068
- **Archive / Shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-9-27-067`
- **Scan:** `https://avr.org.ua/viewDoc/10988` (45 PDF pages; 13 ciphered surname sheets on PDF pp. 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35, 38, 41)
- **Language:** Ukrainian (isolated proper surnames; not prose)
- **Status:** in progress (`read in part`: 30 core homophonic fraction signs recovered across the 5 sharpest sheets [101 surnames, 662 tokens; 414/662 = 62.5% tokens valued, 10 full surnames confirmed]; 68 low-frequency/ambiguous signs and 8 fainter sheets remain open)
- **Not a first break:** Daniel Bourdeau (22 December 2026) recovered this key and noted a draft reading in `research/hunt_2026-12-22/avr2/held.json` (part of the key), with a transcription of all thirteen sheets in `research/hunt_2026-12-22/avr2/readings/rolls.txt`. The key here differs from it in 15 signs and gives better names. The work in this folder was done without it.

> **The names.** Everything enciphered here is the surname of a private person, whose family may be living. In every file of
> this folder a surname is given by its initial (where the first sign has a value) and the number of its signs that have a
> value (maintainers, 31 December 2026). Cover names at the head of the sheets are kept. The cipher signs and the key are
> kept as they were, and `replay.py` still applies the one to the other, so the counts are the same as before; for the same
> reason a determined reader could still work the names out.

## Cipher System

Homophonic book/key-text fraction substitution (`line/letter`) over an unidentified 13-line Ukrainian key text (`1/1`..`13/10`, up to ~20 characters per line). All 13 platoon roll sheets share the same key text, confirmed by the identical `-ський` (`-skyi`) surname endings (`1/6 1/7 1/4 2/3`, `1/10 1/7 1/4 2/3`, `1/6 1/7 1/4 7/19`, `1/10 1/7 1/4 7/19`) appearing across multiple sheets.

Partially reconstructed key-text fragments from the 30 confirmed core signs:
- Line 1: `. а . и . ь к . . ь ...`
- Line 2: `г о й . . . . л ...` (suggesting a Lemko/Carpathian folk song or poem beginning line 2 with *«Гой...»*)
- Line 4: `. і н . и . . . с ...`
- Line 7: `б о ... й й`

## Complete 13-Sheet Inventory (`avr.org.ua/viewDoc/10988`)

| Sheet (PDF p.) | Head Pseudonym | Scan Quality | Status in This Stage |
|---|---|---|---|
| `p05` | `Урін`, `Лебенький` | Poor (severely faded carbon) | Not transcribed (gap) |
| `p08` | `Морозенко` | Fair (partially faded) | Not transcribed (gap) |
| `p11` | `Ярослав` | Good | Transcribed & partially decoded (22 entries) |
| `p14` | `Мріє` | Good | Transcribed & partially decoded (23 entries) |
| `p17` | `Черес` | Good | Transcribed & partially decoded (9 entries) |
| `p20` | `Ігумен` | Good | Transcribed & partially decoded (27 entries) |
| `p23` | *(faint)* | Fair | Not transcribed (gap) |
| `p26` | `Бірка` | Fair | Not transcribed (gap) |
| `p29` | `Оріх` | Fair | Not transcribed (gap) |
| `p32` | `Дуна` | Fair (damaged digits) | Not transcribed (gap) |
| `p35` | `Ведь` | Fair (+ handwritten pencil names) | Not transcribed (gap) |
| `p38` | `Воробець` | Fair (dense carbon) | Not transcribed (gap) |
| `p41` | `Грушка` | Good | Transcribed & partially decoded (20 entries) |

## Transcription Doubts

- `7/18` vs `7/19` (`p14 #4` vs `p41 #59, #64, #67, #73, #74`) - read: `7/18` on `p14 #4`, `7/19` on `p41`; checked: high-res scans, decode; both terminate `-ський` (`й`), so `7/18` on `p14 #4` may be a blurred `7/19` or an adjacent `й`.
- `p14 #6` - severely faded carbon line omitted from `transcription.txt` (recorded as a gap rather than guessed).
- `p05, p08, p23, p26, p29, p32, p35, p38` - numerous faded/overstruck digits (`3/8/5/6` and `1/7/4` ambiguities) require higher-contrast archival scans or the underlying key text to disambiguate.

## Remaining gaps

- **68 open fraction signs on the 5 sharpest sheets (`p11, p14, p17, p20, p41`):** Most occur only 1–4 times inside isolated 5–8 letter surnames with no running prose context, making them mathematically underdetermined without the underlying 13-line Ukrainian key text.
- **8 remaining sheets (`p05, p08, p23, p26, p29, p32, p35, p38`):** not transcribed here (workable). A transcription of all thirteen sheets (240 names, 1,565 signs), made on 22 December 2026, is in `research/hunt_2026-12-22/avr2/readings/rolls.txt`; 87 of the 101 names here have the same signs there. With the key of this folder its other rows give more surnames that read as such.

## Escalation

- **Primary path to 100% completion:** Identify the 13-line Ukrainian key text (likely a Lemko/Carpathian folk song, UPA marching song, or poem whose line 2 begins `Гой...` and line 7 begins `Бо...`) in Ukrainian folklore/UPA songbooks or *Litopys UPA*. Once the 13-line key text is identified, all ~120+ fraction signs across all 13 sheets resolve deterministically without surname-level guesswork.
- **Secondary path:** Cross-reference the clear pseudonyms (`Ярослав`, `Мріє`, `Черес`, `Ігумен`, `Грушка`, `Морозенко`, `Бірка`, `Оріх`, `Дуна`, `Ведь`, `Воробець`) and birth/village metadata on the adjacent clear roll pages (`p06–p07`, `p09–p10`, `p12–p13`, etc.) against published *Litopys UPA* Lemko-region personnel lists to supply additional known-surname cribs.

## Verification

- `python control.py`: 5,000 random permutations of the 30 confirmed core signs over all 101 surnames (414 valued tokens); passes with `z > 4.0`, `p = 0.0002` (0/5,000 nulls reach the true score).
- `python docs/_replay.py lemko_rolls_1946 --check`: exits 0; 414/414 valued units exact (100.0%), 248 open-code units marked `[..]`, 0 silent, 0 dropped.
