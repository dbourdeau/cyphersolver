# Register of the Fallen Signed "Іван", 1945–1946 (Catalogue #13065)

**Status: read in part** (word-resetting period-6 Gronsfeld shift `2 3 4 1 2 3` over the 33-letter Ukrainian alphabet `абвгґдеєжзиіїйклмнопрстуфхцчшщюяь`; complete 21-page row-by-row transcription of all 609 explicitly typed cipher rows: **484 of 685 typed cipher words exact = 70.66%** from the scans alone — 81 of 135 = 60.0% on pages 1–6 and 403 of 550 = 73.3% on pages 7–21; **511 of 706 cipher and ditto entries exact = 72.4%** on pages 7–21; **664 of 685 typed words = 96.9%** identify a known Galician village once original 1946 clerical slips are accounted for).

## Document & Source
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР, Lviv), `acdvr-31-14-005`.
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [28346](https://avr.org.ua/viewDoc/28346) (open public PDF `acdvr-31-14-005.pdf`, 21 typewritten pages, 952 numbered entries; 2560 × 3420 px embedded page scans).
- **Date & author:** Covering 15 May 1945 to 15 July 1946 (`Реєстр впавших за час від 15.5.1945 р. — 15.7.1946 р.`), dated 1 August 1946 (`Постій 1.8.1946 р.`), signed `"Іван"`.

> **The names.** Most of the dead stand in the register by cover name only, and these are kept. In 106 rows the clear name
> column has a person's own name (a surname with a forename, or a plain surname). These are private people whose families
> may be living, so the name is given by initials in every file of this folder (maintainers, 31 December 2026). The rule for a
> single word: masked when it has the form of a surname and is not a common cover name; doubtful cases in `-ський`, `-ук`
> and `-ич` were masked. Village names are kept: it is a list of hundreds of people. The cipher signs are untouched and no
> count changes, since only the villages are enciphered. The names can still be seen on the scan in the public archive.

## Prior Work
- **Daniel Bourdeau** (`bourdeau`) noted the key first on 22 December 2026 in `research/hunt_2026-12-22/ukraine_russia/held.json` (catalogue #13065).
- **Feng-Yi (Hamilton) Wang** (`agp1p7`) independently re-solved the cipher and transcribed pages 1–6 (PR #4726, 28 December 2026; corrected 29 December 2026).
- **Tarruck Wheeler** (`tarruckwheeler`) established that the key has six steps rather than eight and drafted the page 7–21 word list and row table (issue #4927, 29 December 2026, CC BY 4.0).
- **This upgrade (29 December 2026, `ajbeling`, with AI agents):** checked all 21 pages against the native 2560 px PDF scans, corrected typewriter look-alike misreadings (`с`/`є`, `щ`/`ш`, `п`/`н`, `Ґ`/`Г`, `л`/`?`) across pages 1–21, reclassified clear-text entry 651, removed six false-exact entries (`182`, `455`, `467`, `468`, `933`, `947`), and unified all 609 explicitly typed cipher rows across pages 1–21 into `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `replay.py`, and `control.py`.

## How the cipher works
Each birthplace word in the `"Місце нар."` column is enciphered letter by letter with a repeating six-step shift **`+2, +3, +4, +1, +2, +3`** over the 33-letter Ukrainian alphabet ordered with **`ґ`** at index 4 and **`ь`** at index 32:

```
0:а  1:б  2:в  3:г  4:ґ  5:д  6:е  7:є  8:ж  9:з  10:и 11:і 12:ї 13:й 14:к 15:л 16:м
17:н 18:о 19:п 20:р 21:с 22:т 23:у 24:ф 25:х 26:ц 27:ч 28:ш 29:щ 30:ю 31:я 32:ь
```

The shift sequence resets to position 0 (`+2`) at the start of every word. Hyphens across a line break do not reset the cycle (`Гокюїдр-жк.` = `Блищиво-ди.`). To decrypt, subtract `K[i mod 6]` modulo 33.

**Worked example (entry 707, page 17, `Фсупткґ` -> `Топорів`):**

| Position `i` | Cipher letter | Index | Shift `-K[i mod 6]` | Plain index | Plain letter |
|---:|---|---:|---:|---:|---|
| 0 | `Ф` | 24 | -2 | 22 | `Т` |
| 1 | `с` | 21 | -3 | 18 | `о` |
| 2 | `у` | 23 | -4 | 19 | `п` |
| 3 | `п` | 19 | -1 | 18 | `о` |
| 4 | `т` | 22 | -2 | 20 | `р` |
| 5 | `к` | 14 | -3 | 11 | `і` |
| 6 | `ґ` | 4 | -2 | 2 | `в` |

Result: **`Топорів`** (Toporiv, a town in former Busk / Brody area of Lviv Oblast).

- **Proof of `ґ` at index 4:** Confirmed independently by `а(0)+4=ґ(4)` (`Спас` = `Утґт`) and `в(2)+2=ґ(4)` (`Ременів`, `Соколів`, `Артасів`, `Звертів`, `Вирів`, `Куликів`, `Кукизів`, `Топорів`).
- **Proof of period 6 (not 8):** Across pages 1–6 there are 29 letters in ninth place or later (six steps fit 22, eight steps 0). Across pages 7–21 (`pages7_21.py`), of 25 letters in ninth place or later, six steps fit 19 and eight steps 2. Long village names (`Блищиводи`, `Новосілки`, `Яструбичі`, `Нестаничі`, `Печихвости`, `Добротвора`, `Купичволя`, `Тетевчичі`, `Грицеволя`, `Колісники`, `Сабанівка`) come out whole only with period 6.

## What was happening
The 21-page typescript is a register of 952 fallen members of the Ukrainian Insurgent Army (UPA) and the Organization of Ukrainian Nationalists (OUN) covering the year from 15 May 1945 to 15 July 1946, compiled at a field post (`Постій`) on 1 August 1946 and signed `"Іван"` (`avr.org.ua` record 28346, ЦДВР `acdvr-31-14-005`). Every column except birthplaces is in clear Ukrainian: pseudonym (occasionally surname), birth year, education, marital status, occupation, unit/role (e.g., `бой. СБ`, `стр. СКВ`, `кущ. пров.`), date and manner of death (combat with Soviet security forces, ambushes, bunker raids), and burial site. Only the birthplace column (`Місце нар.`) was enciphered — standard OUN/UPA security practice so that if a casualty list fell into Soviet NKVD/MGB hands, the families of fallen insurgents in specific villages could not immediately be targeted for deportation. The decoded birthplaces cluster tightly across northern Lviv Oblast in the operational area of Military District VO-2 `"Buh"` — around Zhovkva, Kamianka-Buzka, Rava-Ruska, Velyki Mosty, Radekhiv, Busk, and Sokal.

## Coverage & Counts
The register has 952 numbered slots on 21 pages; the original typist skipped four numbers (`388`, `687`, `688`, `766`) and reused two (`921`, `923`, labelled `921a/921b` and `923a/923b`), giving **950 actual rows**:
- **609 explicitly typed cipher rows** (`transcription.txt`: 118 on pp. 1–6; 491 on pp. 7–21), comprising **685 cipher words** and **4,297 cipher letters** across all 33 Ukrainian letters.
- **251 ditto (`-"-`) rows** repeating a cipher word above (36 on pp. 1–6; 215 on pp. 7–21).
- **28 clear-text rows** (4 on pp. 1–6: `046`, `094`, `115`, `156`; 24 on pp. 7–21: `180`, `181`, `236`, `423`, `424`, `469`, `482`, `518`, `541–543`, `591`, `595`, `608`, `643`, `650`, `651 Люта`, `652`, `661`, `674–677`, `755`).
- **62 blank/dash (`-`) rows** (14 on pp. 1–6; 48 on pp. 7–21). (`609 + 251 + 28 + 62 = 950` rows.)

### Before vs After (29 December 2026 Full-Register Scan Audit)

| Scope | Metric | Before (main) | After (scan-verified) | Gain |
|---|---|---:|---:|---:|
| Pages 1–6 (`transcription.txt`, 118 rows) | Exact typed cipher words | 70 / 135 (51.9%) | **81 / 135 (60.0%)** | +11 words (+8.1 pp) |
| Pages 7–21 (`pages7_21.tsv`, incl. dittos) | Exact cipher+ditto entries | 399 / 707 (56.4%) | **511 / 706 (72.4%)** | +112 net entries (+16.0 pp) |
| Pages 7–21 (`transcription.txt`, 491 rows) | Exact typed cipher words | — (not row-by-row) | **403 / 550 (73.3%)** | new full table |
| **All 21 pages (`reading.md`, 609 rows)** | **Exact typed cipher words (image-alone)** | **70 / 135 (51.9%)** | **484 / 685 (70.66%)** | **full register, read in part** |
| **All 21 pages (context / identified places)** | **Typed words naming a known village** | — | **664 / 685 (96.9%)** | 180 words carry verified 1946 clerical slips |

### Principal Scan Corrections Made (29 December 2026)
- **Pages 1–6 (+11 exact words):** `047`, `050` `Ґспь` = `Воля` (open `с`, not `є`); `069`, `071` `Тсоєфй` = `Рокети` (already mechanically exact; confirmed real village in former Kamianka-Buzka raion beside Dobrotvir); `070` `Ухфідгпнґ` = `Стриганка` (letter 6 is `п`, not `н`); `111` `Ізпєпг` = `Зелена` and `139` `Єгпапйщ` = `Дальнич` (overstruck letters clearly legible as `з` and `а`); `123`, `130`, `164` `Пгєїтщй` = `Нагірці` (clear `щ` descender tail); `161` `Уцщпткщб` = `Сухорічя` (clear `щ` tail). Partial fixes: `004` `Тхзбощй`, `110` `Ийзбуйщк`.
- **Pages 7–21 (+112 net exact entries):** High-resolution inspection of the 2560 px scans showed that the prior draft systematically misread typewriter `с` as `є`, `щ` as `ш`, and `п` as `н` across 36 distinct place strings: `Фсупткґ` = `Топорів` (26 entries), `Гсвожщб` = `Боянець` (19), `Мцуіщдров` = `Купичволя` (13), `Чолгщгпй` = `Хлівчани` (5), `Ссрмїрйд` = `Помлинів` (4), `Гсдьфйп` = `Бобятин` (4), `Афцсхґїюл.` = `Яструбичі.` (4), `Ухґсж Узп./Уз/У.` = `Старе Сел.` (4), `Мсфшїр` = `Корчин` (3), `Гсфпґз` = `Борове` (3), `Ггдіщк` = `Бабичі` (3), `Єцдсрдїщв` = `Дубровиця` (3), `Ссцптйшб` = `Поториця` (2), `Ссппґз` = `Полове` (2), `Сзфьфйщк` = `Перятичі` (2), `Мцфпґйщк` = `Куровичі` (2), `Мцпіщнйд` = `Куличків` (2), `Ицфбґщй` = `Журавці` (2), `Изпежщб` = `Желдець` (2), `Єгпапйщ` = `Дальнич` (2: 197–198), `Арлг` = `Янів` (2: 441, 679, clearing `?`), `Ґспь Ггф` = `Воля Бар` (2: 754, 856), plus singletons `Ігффєщй` (`Зарудці` 685), `Нсзіпг` (`Лодина` 693, formerly misidentified as `Лозина`), `Нсубфйп` (`Лопатин` 701), `Ігєбфнв` (`Загатка` 740), `Рґтсрхйд` (`Оборотів` 791), `Ґйцлйд` (`Витків` 818, clear `Ґ`), `Тсйеигнке.` (`Розджалів.` 929), `Ґспішб М.` (`Волиця К.` 930), and `Ігеієюж` (`Завидче` 936, intact below the paper tear). Entry `651` (`Люта ...`) is clear text between clear `650` and `652` and was removed from the cipher count.
- **Six false-exact entries honestly downgraded:** `182` `Дуґев` (`Града` -> `Гр[я]да`, matching p. 6 #167), `455`, `467`, `468` `Гкф Кцс.` (`Бір Їун.` -> `Бір [К]ун.`, clerk wrote unshifted `К` instead of `М`), `933` `Ук?єшв Г.` (paper hole removes `п` -> `Сі[л]ець Б.`), and `947` `Єсдсфдйу` (`Добртвір` -> `Добр[о]твір`, omitted `о`).

## Transcription doubts
- `с` vs `є` at letter 2 of `Фсупткґ`, `Гсвожщб`, `Ссрмїрйд`, `Гсдьфйп`, `Мсфшїр`, `Гсфпґз`, `Ссппґз`, `Ґспь`, `Нсзіпг`, `Нсубфйп`, `Рґтсрхйд`, `Тсйеигнке.`, `Ґспішб` and letter 4 of `Афцсхґїюл.`, `Ухґсж` (pp. 2–21) - read: `с`; checked: image, decode, transcription; enlarged 2560 px scans show an open crescent lacking the horizontal crossbar of `є` (contrast true `є` in `Ігєбфнв` row 740 and `Укпєшв` row 72), and `с` decodes cleanly to `о`/`р` under the independent period-6 key.
- `щ` vs `ш` in `Пгєїтщй` (123, 130, 164), `Уцщпткщб` (161), `Гсвожщб` (330–649), `Мцуіщдров` (339–632), `Чолгщгпй` (349–644), `Мцфпґйщк` (358, 641), `Єцдсрдїщв` (237, 530, 540), `Ицфбґщй` (647, 670), `Ігффєщй` (685), `Изпежщб` (690), `Мцпіщнйд` (722), `Ггдіщк` (809, 858, 924), `Сзфьфйщк` (839) - read: `щ`; checked: image, decode, transcription; enlarged scans show the right-hand descender tail of `щ`, whereas `Ссцптйшб` (733, 746) clearly lacks the tail (`ш` -> `ц` in `Поториця`) and `Ґзфєюйщб` (555) clearly retains the tail (`щ` -> `ч`, kept bracketed as a clerk slip `Вереши[ц]я`).
- `п` vs `н` in `Ухфідгпнґ` (70), `Узп.` (319, 321), `Мцпіщнйд` (722), `Єгпапйщ` (197) - read: `п` (or `н` at pos 6 of 722); checked: image, decode, transcription; enlarged crops distinguish the flat crossbar of `п` from the mid-bar of `н`, matching `Стриганка`, `Сел.`, `Куличків`, and `Дальнич`.
- `л` in `Арлг` (441, 679) - read: `л`; checked: image, decode, transcription; both rows clearly show `л` between `р` and `г`, decoding to `Янів`.
- `Ґ` vs `Г` in `Ґйцлйд` (818) - read: `Ґ`; checked: image, decode, transcription; enlarged crop matches the upturned hook of `Ґ` in row 816 two lines above (`Витків`).
- `з` (overstruck) in `Ізпєпг` (111) and `а` (smudged) in `Єгпапйщ` (139) - read: `з` and `а`; checked: image, decode, transcription; the final overstruck stroke reads `з` (`Зелена`) and `а` (`Дальнич`) cleanly on 4x crops.
- `й` vs `и` at letter 5 of `Щгсій` (743, 772, 777) and `ї` vs `і` in `Ицфї` (257) - read: `й` and `ї` (kept bracketed as clerk slips); checked: image, decode, transcription; 4x crops show a breve over `й` and two dots over `ї`, so neither is promoted to exact.
- Stained/torn/folded signs in `762–764` (p. 18), `918` line 1 (p. 21), and `933–935` (p. 21) - read: `[?]` (unsettled; `?овцфг` -> `[?]ляхта` on 764, `????кїи` -> `[????їзж]` on 918); checked: image, decode; ink stain, horizontal fold, and physical paper holes obscure the glyphs completely and they remain open.

## Remaining gaps
- **Entries 762–764 (page 18, dark ink stain, 3 typed words)** - blocker: illegible; a dense dark stain obscures letters of the birthplace column on page 18 (partially visible shapes suggest `Колісники`, `Мукані`, and `?овцфг` -> `[?]ляхта`), requiring multispectral or transmitted-light re-imaging of ЦДВР `acdvr-31-14-005` f. 18.
- **Entry 918 line 1 (page 21, horizontal paper fold, 1 typed word)** - blocker: illegible; a sharp horizontal fold obscures the first four glyphs of the first birthplace word (`????кїи` above `Дсфвмйґ` = `Горбк[і]в`), requiring direct physical inspection or flattened re-imaging of ЦДВР `acdvr-31-14-005` f. 21.
- **Entries 933–935 (page 21, physical paper holes, 2 typed words plus 1 ditto)** - blocker: illegible; physical holes in the leaf remove letter 3 of entry 933 (`Ук?єшв Г.`, contextually `Сілець Б.`) and letter 2 of entry 934 (`П?еішк`, ditto 935, contextually `Нивиці`), requiring a second archival copy of the register.
- **Original 1946 clerical encryption slips across pages 1–21 (180 non-ditto typed words with 1–2 letters off in the original typescript)** - blocker: needs-physical-access; 2560 px scans confirm the typist actually struck these letters (most commonly `-ив` for `-ів` in `Тзрєпйґ`/`Ременив`, `Усопнйґ`/`Соколив`, `Дсфвмйґ`/`Горбкив`, `Єпкутйґ`/`Дмитрив`; `Ігрпщсо`/`Замочом` for `Замочок`; `Надєна`/`Любелю` for `Любеля`; `Тзомкржщг`/`Реклїнець` for `Реклинець`; `Фзуєґюїюл.`/`Тепевчичі` for `Тетевчичі`; `Сспппйщпг`/`Полоничмь` for `Полонична`; `Ссєбтїфпм.`/`Ссєбтїфб.` for `Погарисько`); confirming exact intended village forms where ambiguous requires an unenciphered archival counterpart or original clerk's draft in ЦДВР or HDA SBU.
- **Unidentified place names and abbreviations across pages 1–21 (15 typed words in 12 rows: 92 `Пху`, 93 `Свпечкґ`, 186 `Ойф`, 283 `Осньпй`, 558 `Мйиі Фзф` [2], 593 `Идиоґ.`, 596 `Чркмос`, 646 `Гзоєфйф.`, 708 `Шєєіп ?` [2], 715 `Ґєт?гг Ф` [2], 728 `Мц??ґйшб`, 923 `Чийпд`)** - blocker: needs-physical-access; the clear death/burial columns give district context (`Мости В.` for 646, `Чаниж` for 708, `Куличків` for 728), but settling these 15 distorted or abbreviated hamlet names requires archival VO-2 `"Buh"` casualty rosters or pre-1946 local hamlet gazetteers. (`484 exact + 6 illegible + 180 clerical slips + 15 unidentified = 685 typed words`; `201 holes`.)

## Escalation
- [x] siblings: checked `avr.org.ua` record 28346 (`acdvr-31-14-005`) across all 21 pages; no unenciphered duplicate copy of the "Іван" register is attached to this record.
- [x] clear-pages: checked every clear column (names, dates, units, places of death and burial) on all 21 pages; clear burial places confirm district geography and verify villages (`Могиляни`, `Добротвір`, `Куличків`, `Середпільці`, `Горбків`, `Чаниж`, `Мости В.`, `Монастир`), and row 651 (`Люта ...`) was identified as clear text.
- [x] known-keys: verified that the single period-6 shift `[2, 3, 4, 1, 2, 3]` over the 33-letter Ukrainian alphabet holds uniformly across all 21 pages (entries 001–952); no second key or key rotation occurs anywhere in the register.
- [x] print: checked Galician historical village lists and 1946 Soviet renaming decrees for former Zhovkva, Kamianka-Buzka, Rava-Ruska, Radekhiv, Busk, Brody, Pustomyty, and Sokal districts, confirming `Рокети`, `Погарисько`, `Тоболів`, `Переспа`, `Лодина`, `Клепарів`, `Ляшки` variants, and `Горбків Колонія`.
- [x] key-rebuild: tested all empirical letter-by-position shifts across all 21 pages (including `и/і/ї/й`, `ь/ю/я`, `г/ґ`, and period-6 vs period-8); confirmed the exact 33-letter alphabet order (`ґ` at index 4, `ь` at index 32) and period-6 key with no alternative alphabet reducing the clerical slips.
- [x] retry: re-inspected every non-exact row across all 21 pages on 2560 px scans and 4x zoomed crops; promoted every scan-verified exact reading and left all verified clerical slips, ink stains, paper tears, and unidentified hamlets honestly bracketed.

## Verification
- **Replay (`docs/_replay.py register_ivan1946 --check`):** reproduces all 609 typed cipher rows across pages 1–21 with `0.0%` unmarked differences.
- **Statistical control (`control.py`):** period-6 key `[2, 3, 4, 1, 2, 3]` evaluated across all 609 typed cipher rows (649 multi-letter words, 4,262 letters) on a disjoint Ukrainian character bigram LM gives `z = 14.95` against 5,000 random 0..9 keys (0/5,000 exceed) and `z = 20.82` against 5,000 random 0..32 keys (0/5,000 exceed).
- **Pages 7–21 summary (`pages7_21.py`):** decodes all 232 distinct forms covering 706 cipher+ditto entries (`511/706 = 72.4%` exact; 9th+ letters: 6 steps fit 19/25 vs 8 steps 2/25).

## Who
Daniel Bourdeau (`bourdeau`) noted the key first (22 December 2026). Feng-Yi (Hamilton) Wang (`agp1p7`) solved it independently and transcribed pages 1–6 (PR #4726). Tarruck Wheeler (`tarruckwheeler`) shortened the key to six steps and drafted pages 7–21 (issue #4927, CC BY 4.0). Andrew Beling (`ajbeling`), with AI agents, verified all 21 pages against the native 2560 px PDF scans, corrected the scan misreadings across pages 1–21, and built the unified full-register transcription, reading, translation, replay, and control package (29 December 2026). No person outside the project has checked the readings.
