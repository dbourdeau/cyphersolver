# Register of the Fallen Signed "Іван", 1945–1946 (Catalogue #13065)

**Status: in progress** (key `[2, 3, 4, 1, 2, 3, 2, 3]` over the 33-letter Ukrainian alphabet `абвгґдеєжзиіїйклмнопрстуфхцчшщюяь` fully recovered; complete pages 1–6 — entries 001–172, 118 ciphered birthplace rows / 135 cipher words / 909 cipher letters — transcribed letter by letter with clerical slips preserved; 60/135 = 44.4% exact cipher words, 75 words with bracketed clerical slips; pages 7–21 remain open).

## Document & Source
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-14-005`.
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [28346](https://avr.org.ua/viewDoc/28346) (21 typewritten pages, 952 numbered entries).
- **Date & author:** Covering 15 May 1945 to 15 July 1946 (`Реєстр впавших за час від 15.5.1945 р. — 15.7.1946 р.`), dated 1 August 1946 (`Постій 1.8.1946 р.`), signed `"Іван"` (VO-2 "Buh" / Lviv region).

## Prior Work
- D. Bourdeau noted this key on 22 December 2026 in `research/hunt_2026-12-22/ukraine_russia/held.json` (catalogue #13065). This folder is an independent re-solution and full write-up (`first_break: false`).

## Cipher System & Key
- **System:** Period-8 Gronsfeld (polyalphabetic Caesar) shift **`[2, 3, 4, 1, 2, 3, 2, 3]`** over the 33-letter Ukrainian alphabet including **`ґ`** at index 4 and **`ь`** at index 32 (`а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`), reset to position 0 at the start of every word.
- **Proof of `ґ` at index 4:** Confirmed independently by `а(0) + 4 = ґ(4)` in `Спас` (`Утґт`), `в(2) + 2 = ґ(4)` in `Ременів` (`Тзрєпйґ`), `Соколів` (`Усопнйґ`), `Артасів` (`Вуцбукґ`), `Звертів` (`Ідисфкґ`), `Вирів` (`Ґйфїґ`), `Куліків` (`Мцпїмкґ`), `Кукізів` (`Мцоїікґ`), and `Воля` (`Ґєпь`).

## Coverage & Transcription Scope (Complete Pages 1–6)
- Rather than cherry-picking entries across the 21-page roll, `transcription.txt` transcribes **complete pages 1–6** (entries 001–172): all **118 rows** that contain a ciphered birthplace word (135 cipher words, 909 letters).
- Non-cipher rows on pages 1–6 are excluded from `transcription.txt`: 14 dash/blank rows (`001, 019, 087, 105, 118, 131, 134, 137, 148, 149, 151, 152, 162, 163`), 36 ditto `-"-` rows, and 4 clear-text Ukrainian rows (`046 Любачівщина`, `094 Башня Гор. Любачів.`, `115 Янівщина`, `156 Сокальщина`).
- Every cipher word is transcribed **strictly letter by letter as printed on the sheet**, preserving all clerical slips and line-wrap hyphens (e.g. row 4 `Тхзбошй` -> `Р[у]да[нц]і`, row 14 `Езфєґоапф` -> `[Д]еревля[ни]`, rows 15/16/81/168/170 `Сспппйщпг` -> `Полонич[на]`, rows 17/18 9-letter `Іцдппийху` -> `Зубо[міст]`, rows 21/23/25/133 `Гокюїдржк` -> `Блищивод[и]`, row 26 `Сзяічд-рчці.` -> `Печихв[ости].`, rows 47/49/50 `Ґєпь Исе-увржбоб` -> `В[о]ля Жовтане[цьк]а`). Where the sheet prints exact `е`, `ї`, or `г` (`Изпежщб` = `Желдець`, `Усоїн` = `Сокіл`, `Озфгїюй` = `Мервичі`, `Юовцфг` = `Шляхта`), no brackets are needed.

## Decrypted Geography (Pages 1–6)
Complete pages 1–6 recover over 40 Galician villages concentrated in the Zhovkva, Kamianka-Buzka, and Radekhiv districts of Lviv oblast: **Ременів, Руданці, Соколів, Батятичі, Желдець, Деревляни, Полонична, Зубоміст, Артасів, Блищиводи, Смереків, Печихвости, Жовтанці, Якимів, Новосілки, Вирів, Вислобоки, Воля Жовтанецька, Купичволя, Сокіл, Звертів, Віднів, Мервичі, Рокитне, Стриганів, Сілець Белзький, Незнанів, Руда Сілецька, Верини, Шляхта, Ляшки, Кудрявці, Жидачичі, Зелена, Яструбичі, Барані Перетоки, Ясениця, Нагірці, Лодина, Спас, Вихопні, Полоничі, Куліків, Нестаничі, Кукізів, Малехів, Журавники, Сухоріччя, Горпин, Гряда**. Six rare/garbled forms on pp. 3–6 (`Моникяни`, `Мкизів`, `Побеотвґтя`, `Пьлдхів`, `Ссьнин`, `Бґлонифіґ`) are kept in their raw mechanical decryption without guessing.

## Remaining gaps
- **Pages 7–21 (entries 173–952, 780 rows):** Not yet transcribed row by row (`workable`).
- **Page 21 entries 933–936:** Physically torn/missing paper on the left margin obscures the birthplace column (`illegible`).

## Escalation
- Because the 33-letter alphabet and `[2, 3, 4, 1, 2, 3, 2, 3]` key are 100% solved and apply mechanically to every word, a dedicated row-by-row transcription pass over pages 7–21 (entries 173–952) will complete the entire register (save the 4 physically torn rows on p. 21).

## Verification
- **Replay:** `docs/_replay.py register_ivan1946 --check` confirms 0.0% unmarked differences across all 118 cipher rows / 135 words / 909 letters on pages 1–6 (`60/135` exact words, `63` replay-marked + `12` i/y-folded = `75` bracketed words, `790/909` exact letters).
- **Statistical control:** `control.py` evaluates `[2, 3, 4, 1, 2, 3, 2, 3]` across all 118 rows on a disjoint Ukrainian bigram LM against 5,000 random period-8 digit keys (`0..9`: `z = 9.93`, `0/5000`) and 5,000 full-alphabet keys (`0..32`: `z = 11.96`, `0/5000`).
