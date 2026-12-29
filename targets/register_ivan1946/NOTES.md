# Register of the Fallen Signed "Іван", 1945–1946 (Catalogue #13065)

**Status: in progress** (decoded, not read; key of six steps, 2 3 4 1 2 3, over the 33-letter Ukrainian alphabet `абвгґдеєжзиіїйклмнопрстуфхцчшщюяь`; pages 1–6: 70 of 135 cipher words exact, 51.9%; pages 7–21: 399 of 707 entries exact, 56.4%; a second look at the scan is needed for the rest).

## Document & Source
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-14-005`.
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [28346](https://avr.org.ua/viewDoc/28346) (21 typewritten pages, 952 numbered entries).
- **Date & author:** Covering 15 May 1945 to 15 July 1946 (`Реєстр впавших за час від 15.5.1945 р. — 15.7.1946 р.`), dated 1 August 1946 (`Постій 1.8.1946 р.`), signed `"Іван"` (VO-2 "Buh" / Lviv region).

## Prior Work
- D. Bourdeau noted this key on 22 December 2026 in `research/hunt_2026-12-22/ukraine_russia/held.json` (catalogue #13065). This folder is an independent re-solution and full write-up (`first_break: false`).

## Cipher System & Key
- **System:** Period-6 Gronsfeld (polyalphabetic Caesar) shift **`[2, 3, 4, 1, 2, 3]`** over the 33-letter Ukrainian alphabet including **`ґ`** at index 4 and **`ь`** at index 32 (`а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`), reset to position 0 at the start of every word.
- **Proof of `ґ` at index 4:** Confirmed independently by `а(0) + 4 = ґ(4)` in `Спас` (`Утґт`), `в(2) + 2 = ґ(4)` in `Ременів` (`Тзрєпйґ`), `Соколів` (`Усопнйґ`), `Артасів` (`Вуцбукґ`), `Звертів` (`Ідисфкґ`), `Вирів` (`Ґйфїґ`), `Куликів` (`Мцпімкґ`), `Кукизів` (`Мцоіікґ`), and `Воля` (`Ґєпь`).

- **Six steps, not eight (29 December 2026, Tarruck Wheeler, issue #4927).** Until then the key was given as eight steps, 2 3 4 1 2 3 2 3. The two are the same for the first eight letters of a word and differ from the ninth. Tested on both parts, against the place names as read: pages 7–21 have 24 letters in ninth place or later, six steps give 19 of them and eight steps 1 (`pages7_21.py`; the contributor counts 20 and 1). Pages 1–6 have 29: six steps give 22, eight steps 0. Блищиводи, Новосілки, Яструбичі, Нестаничі, Печихвости and Добротвора come out whole only with six steps.

## Coverage & Transcription Scope (Complete Pages 1–6)
- `transcription.txt` has every row of pages 1–6 (entries 001–172) with a cipher word in the birthplace column: 118 rows, 135 cipher words, 909 letters. Rows with a dash, a ditto sign or a place in clear (046 Любачівщина, 094 Башня Гор. Любачів., 115 Янівщина, 156 Сокальщина) are left out.
- Slips of the clerk stay in the transcription; the reading puts them in brackets (row 4 `Тхзбошй` -> `Р[у]да[нц]і`, row 14 `Езфєґоапф` -> `[Д]еревля[ни]`).

### Corrected after the PR review, 29 December 2026 (#4726)
The six pages were compared with the scan again (record 28346) and 62 rows changed:
- **Now exact:** 72, 75, 79, 85, 107 `Укпєшв` = Сілець (the file had `Укпєив`); 95 `Мцзсадшк` = Кудрявці; 153 `Єгпапйщ` = Дальнич (the file had `Сгпзпйщ`, read as Полоничі); 145, 150 `Мцпімкґ` = Куликів; 157 `Мцоіікґ` = Кукизів.
- **Better, still in brackets:** 52 `Мсуіщдров`, 84, 103, 171 `Єсдєрхґєфб` (probably Добротвір; 84 has `б` as third letter), 139 (as 153, one letter typed over), 111 `Ізпєпг` (second letter typed over), 123, 130, 164 `Пгєїтшй`, 159 `Гєпппйшке`, 161 `Уцщпткшб`, 167 `Дуґев`, 49, 99, 154 `Ґєйь`, 69 and 71 `Тсоєфй` (Рокети, not identified).
- **Less than before:** 114, 117, 138 have `Исеузршк`, with `з` for `в`; 81 begins with `Є` and ends in `м`.
- The row "Зелений" is no. 117; no. 118 (Думка) has a dash. The name in row 53 is Силань.
- Words that the key gives but that are not known places (Моникяни, Мкизів, Пьлдхів, Ссьнин, Бґлониціґ, Рокети, Нтп) are in brackets and do not count as read.
- Count at that time: 53 of 135 words exact = 39.3%. `с` and `є`, `ш` and `щ` are often hard to tell apart on this copy.

### Corrected after issue #4927, 29 December 2026
Tarruck Wheeler read some words of pages 1–6 differently. Each was looked at again on the scan in the review:
- **Now exact:** 62 `Осєінбпй` = Могиляни (in clear on page 6); 159 `Гсппийпке` = Боложинів; 103, 171 `Єсдсрхґсфб` = Добротвора (the clear columns have Добротвір).
- **Better, still in brackets:** 84 `Єсбсрхґсфб` (Добротвора with `б` for `д`); 120 `Уфґоїр` (Станин, one letter off); 78, 108, 166 `Онкнйд` (Якимів with a wrong first letter; row 28 has it right).
- Rows 72, 75, 79, 85, 107 `Гзс.` = Бен., as typed (Сілець-Беньків is likely); the older reading had Бел.
- 139 and 153 (Дальнич) had been corrected before (#4726).
- **Count: 70 of 135 words exact = 51.9%.** 17 more than before: 8 by the key of six steps (21, 23, 25, 35, 112, 122, 133, 155), 4 by new letters (62, 103, 159, 171; three of them also need the six steps), and 5 by Бен.

## Pages 7–21 (entries 173–952)
Copied and read by Tarruck Wheeler with Claude (Anthropic), issue #4927, CC BY 4.0: `pages7_21.tsv`, 236 different words with the entries in which they stand. There are 780 numbers with 4 left out and 2 used twice, so 778 entries: 48 without a place, 23 in clear, 707 in cipher or with a ditto mark under a cipher word.

| Fit | Entries |
|---|---:|
| exact | 399 (56.4%) |
| off only by signs that look alike on this typewriter (с/є, щ/ш, п/н, и/й, ї/і) | 123 |
| off by one other sign | 138 |
| loose | 22 |
| open | 25 |

By the contributor's own judgement 682 of 707 are read. The count of this repository takes only the exact ones. `pages7_21.py` decodes every word again (all 236 agree) and makes the count. The review compared the birthplace column of pages 9 and 16 with the list and found no clear difference, but с and є cannot be told apart there. The other pages were not compared. The list has no names of persons and no page numbers.

Places in clear: 180 Стриганка, 181 Тишиця, 236 східняк, 423 Завишня, 424 Милятинш, 469 Угнівщин, 482 Любачів, 518 Провала, 541 східняк, 542 східняк, 543 східняк, 591 Полтавщ., 595 Любачів, 608 Карів, 643 Львів, 650 Любачів., 652 Магерівщ, 661 стрийщина, 674 Львівщин, 675 Львівщин, 676 Львівщин, 677 Львівщин, 755 Гатовичі.

## Remaining gaps
- **Words that are not exact (65 of 135 on pages 1–6, 308 of 707 entries on pages 7–21)** - blocker: workable; look again at the scan, and check the names against a list of the villages around Жовква, Рава-Руська, Кам'янка, Радехів and Сокаль.
- **Entries 762–764, under a dark stain** - blocker: illegible.
- **Page 21 entries 933–936:** Physically torn/missing paper on the left margin obscures the birthplace column (`illegible`).

## Escalation
- Next: a table row by row for pages 7–21, with the name of the person, and a second look at every word that is not exact.

## Verification
- **Replay:** `docs/_replay.py register_ivan1946 --check` gives 0.0% unmarked differences.
- **Statistical control:** `control.py` tries the six steps on pages 1–6 with a separate Ukrainian bigram model against 5,000 random keys of six steps from 0 to 9 (z = 11.65) and 5,000 from 0 to 32 (z = 14.29); none as high.
- **Test on pages 7–21 (contributor, not repeated here):** 62 of 236 cipher words give a village that stands in clear on these pages; the best of 20,000 random keys gives 4. The key was known before these pages were read.

## Who
Daniel Bourdeau noted the key first (22 December 2026). Feng-Yi (Hamilton) Wang (agp1p7) with Gemini solved it again and copied pages 1–6 (PR #4726). Tarruck Wheeler with Claude (Anthropic) shortened the key and copied and read pages 7–21 (issue #4927). No person has checked the readings.
