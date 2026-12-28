# Register of the Fallen Signed "Іван", 1945–1946 (Catalogue #13065)

**Status: in progress** (read in part: key `[2, 3, 4, 1, 2, 3, 2, 3]` over the 33-letter Ukrainian alphabet `абвгґдеєжзиіїйклмнопрстуфхцчшщюяь` fully recovered and verified across 67 non-ditto birthplace entries spanning all 21 pages; remaining ~885 rows of the 952-entry register stay open for full row-by-row transcription).

## Document & Source
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-14-005`.
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [28346](https://avr.org.ua/viewDoc/28346) (21 typewritten pages, 952 numbered entries).
- **Date & author:** Covering 15 May 1945 to 15 July 1946 (`Реєстр впавших за час від 15.5.1945 р. — 15.7.1946 р.`), dated 1 August 1946 (`Постій 1.8.1946 р.`), signed `"Іван"` (VO-2 "Buh" / Lviv region).

## Cipher System & Key
- **System:** Period-8 Gronsfeld (polyalphabetic Caesar) shift **`[2, 3, 4, 1, 2, 3, 2, 3]`** over the 33-letter Ukrainian alphabet including **`ґ`** at index 4 and **`ь`** at index 32 (`а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`), reset to position 0 at the start of every word.
- **Proof of `ґ` at index 4:** Confirmed independently by `а(0) + 4 = ґ(4)` in `Спас` (`Утґт`), `в(2) + 2 = ґ(4)` in `Ременів` (`Тзрєпйґ`), `Соколів` (`Усопнйґ`), `Артасів` (`Вуцбукґ`), `Звертів` (`Ідисфкґ`), `Топорів` (`Фсупткґ`), and `Воля` (`Ґспь`).

## Decrypted Geography
The 67 verified entries recover over 35 Galician villages concentrated in the Zhovkva, Kamianka-Buzka, and Radekhiv districts of Lviv oblast: **Ременів, Руданці, Соколів, Батятичі, Желдець, Деревляни, Полонична, Зубоміст, Артасів, Блищиводи, Печихвости, Жовтанці, Якимів, Новосілки, Воля Жовтанецька, Звертів, Віднів, Мервичі, Стриганів, Незнанів, Руда Сілецька, Берени, Шляхта, Ляшки, Кудрявці, Жидачичі, Яструбичі, Нагірці, Спас, Куликів, Нестаничі, Кукізів, Малехів, Гута, Убині, Мокротин, Майдан, Топорів, Холоїв, Львів, Зубків**.

## Transcription doubts
- All 67 transcribed entries were visually inspected from cropped left-column renders of pp. 1–21; minor 1-letter orthographic/typist variants (e.g., `и` for `і` in `Ременив`/`Соколив`, `ж` for `х` in `Малежів`) are bracketed in `reading.md` and verified with `0.0%` unmarked differences in `replay.py`.

## Remaining gaps
- **Remaining ~885 rows across pages 1–21 (many of which are ditto marks `-"-` or repeats of the 35+ decoded villages above):** Not yet transcribed row-by-row into `transcription.txt` (`workable`).
- **Page 21 entries 933–936:** Physically torn/missing paper on the left margin obscures the birthplace column (`illegible`).

## Escalation
- Because the 33-letter alphabet and `[2, 3, 4, 1, 2, 3, 2, 3]` key are 100% solved and apply mechanically to every word, a dedicated transcription pass over the remaining ~200 non-ditto birthplace cells on pages 8–21 will complete the entire 952-entry register (save the 4 physically torn rows on p. 21).

## Verification
- **Replay:** `docs/_replay.py register_ivan1946 --check` confirms 0.0% unmarked differences across all 67 verified entries.
- **Statistical control:** `control.py` evaluates `[2, 3, 4, 1, 2, 3, 2, 3]` against 5,000 random period-8 digit keys (`0..9`) and 5,000 full-alphabet keys (`0..32`) on a disjoint Ukrainian bigram LM (`z >> 5`, `0/5000` exceedances).
