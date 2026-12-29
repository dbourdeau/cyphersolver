# UPA Company "Pereyaslavy I" Operational and Casualty Reports (Nov 1945 – Apr 1946)

- **Status:** read in part (32 of 52 cipher tokens exact = 61.5%, including 3 visually doubtful Cyrillic glyphs settled by the independent key and context; **image-alone exact count: 29 of 52 = 55.8%**; 7 additional place names read with one bracket-marked slip = 75.0%; 13 unread `[...]` tokens; 0.0% unmarked differences; genuine first ciphertext-only break)
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-10-004`, `-008`, `-009`, `-015`, `-023`, `-030`, `-034`, `-043`
- **Online scans:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), records `28243`, `28247`, `28248`, `28254`, `28262`, `28269`, `28273`, and `28282` (eight 1-page handwritten manuscripts; checksums in `sources.tsv`)
- **Date:** 25 November 1945 – 11 April 1946
- **Plaintext language:** Ukrainian (Yavoriv / Roztochchia area, Lviv Oblast)

## Prior work

No prior decipherment or catalogue entry was found in this repository, in open pull requests, or in published Ukrainian Liberation Movement historiography (*Litopys UPA* Vol. 31 covers Tactical Sector TV-13 "Roztochchia" and Company "Pereyaslavy I" in general historical terms, without decoding these reports). This folder is a first ciphertext-only break (`first_break: true`).

## How the cipher works

The eight reports are written in clear handwritten Ukrainian with sensitive personal names, village names, one tactical noun (`мостів`, "bridges"), and four sabotage figures enciphered in-line:

1. **Letter cipher — Period-7 date-key Gronsfeld shift (`12.8.1945`):**
   Every enciphered letter is shifted forward in the Ukrainian alphabet by the repeating 7-digit sequence **`[1, 2, 8, 1, 9, 4, 5]`** (derived from the date **12 August 1945**, `12.8.1945`). Decryption subtracts the same repeating sequence modulo the alphabet length:
   $$P_i = \text{ALPH}\big((\text{index}(C_i) - K_{(i + \text{offset}) \bmod 7}) \bmod N\big).$$

   - **Worked example (`Шжшшпо` → `Черчик`, appearing 9 times across five reports):**
     Using the 33-letter alphabet `а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь` (`а=0 ... ь=32`):
     - `Ш` (28) − 1 = `Ч` (27)
     - `ж` (8) − 2 = `е` (6)
     - `ш` (28) − 8 = `р` (20)
     - `ш` (28) − 1 = `ч` (27)
     - `п` (19) − 9 = `и` (10)
     - `о` (18) − 4 = `к` (14)
     Result: **`Черчик`** (village of Cherchyk, Yavoriv district).

   - **Chronological alphabet shift (33 letters with `ґ` vs 32 letters without `ґ`):**
     - **Nov 1945 – Feb 1946 (`28243`, `28247`, `28248`, `28254`, `28262`, `28269`):** Early reports `28243` and `28247` are written in a thicker hand and signed `Бунч. Певний`; `28248`, `28254`, `28262`, and `28269` are written in a finer hand signed by `Дзвін` (`В заст. бунчуж. віст. Дзвін`, then `Бунчуж. Дзвін`). All six use the 33-letter Galician Ukrainian alphabet with **`ґ`** at index 4 and **`ь`** at index 32 (`а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`). This is independently proved by exact outputs across multiple documents: `а+5=д` (`Залеска`, `28243`), `в+4=е` (`мостів`, `28248`), `г+8=і` (`Рогізно`, `28254` and `28269`), and `б+8=з` (`Любині`, `28254`). Each cipher word resets the key to position 0.
     - **Mar – Apr 1946 (`28273`, `28282`):** Still signed by `Дзвін` (`Бунч. Дзвін`), following the death of company sergeant-major *Pevnyi* on 7 March 1946 (recorded in `28273`), the clerk drops **`ґ`** and switches chronologically to the 32-letter alphabet (`а б в г д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`, `ь=31`), running the key continuously across surname and given name: `Іваницький` (10 letters, offsets 0..2) + `Іван` (offsets 3..6), `Винар` (5) + `Іван` (offsets 5..1), `Вус` (3) + `Антін` (offsets 3..0), and `[6-letter surname]` + `Степан` (offsets 6..4). Every one of these name pairs is 100% exact in the 32-letter alphabet (`в+2=д`, `а+8=з`, `ь+5=д`, `а+4=д`, `в+5=ж`, `і+4=л`).

2. **Numeric disguise in `28248` (26 December 1945):**
   Four sabotage counts in the Yavoriv raid paragraph carry **two leading dummy digits and three trailing dummy digits** (`true_value = raw[2:-3]`):
   - **`28|5|369`** → **`5`** bridges (`мостів на головних дорогах`)
   - **`23|15|267`** → **`15`** electric power-line poles (`стовпів електричної лінії`)
   - **`67|120|943`** → over **`120`** telephone poles (`понад 120 телефонічної`)
   - **`13|6|274`** → **`6`** communications lines (`на 6 лініях`)

## What was happening

The eight reports come from UPA Company **"Pereyaslavy I"** (`підвідділ «Переяслави І»`, abbreviated `П. 1.`), part of Tactical Sector **TV-13 "Roztochchia"** in Military District **VO-2 "Buh"** (UPA-West), commanded by Yaroslav Hamela (**`"Бриль"`**) and operating across the Yavoriv, Krakovets, and Nemyriv districts of Lviv Oblast (documented historically in *Litopys UPA*, Vol. 31, on TV-13 "Roztochchia").

- **Operational reports (`28248`, `28254`, Dec 1945 – Jan 1946):** Record counter-informer executions in `Черчик` (Cherchyk), a coordinated 22 December 1945 sabotage raid around `Я[в]орів` (Yavoriv) destroying 5 road bridges, 15 electric poles, over 120 telephone poles, and 6 lines, a 25 December 1945 attack on the Soviet destroyer-battalion (*istrebiteli*) post, village council, post office, club, cooperative, and dairy in `Завад[і]в` (Zavadiv), a 5 January 1946 raid disarming the *istrebiteli* post in `Дацки` (Datsky, capturing 10 Mausers and 150 rounds), an evasion of Soviet ambushes near `Шуров[а]` (Shurova/Shutova) via `Черчик` to `Рогізно` (Rohizno), and the 29 December 1945 capture of sick rifleman Lishchuk in `Любині` (Liubyni) after his grenade failed to detonate.
- **Casualty reports No. IV-b (`28243`, `28247`, `28262`, `28269`, `28273`, `28282`, Nov 1945 – Apr 1946):** Record nine fallen fighters of `"Переяслави І"`:
  - *Malyna* (b. 1921, `Мел[ь]ники`, killed 17.11.1945, buried `Залеска-Воля`),
  - *Verhun* — **`Володимир Дуда`** (b. 1923, `Черчик`, accidental death 30.11.1945 at `Мел[ь]ники`, buried `Наконечне`),
  - *Kat* — `[...] Остап` (b. 1922, `Черчик`, killed 16.01.1946 in `Черчик`, finished himself off),
  - *Medvedko* — `[...] Михайло` (b. 1921, `Рогізно`, killed 19.02.1946 in clear text *"на полях с. Рогізна"* — directly confirming `Сріїосу = Рогізно` on the same leaf!),
  - *Pevnyi* (company sergeant-major, b. 1907, `Яворі[в]`, killed 07.03.1946) and *Kruk* — **`Іваницький Іван`** (squad leader, b. 1919, `Яворі[в]`, killed 07.03.1946; independently attested in *Litopys UPA* Vol. 31),
  - *Tyhr* — **`Винар Іван`** (b. 1918, `Черчик`), *Soroka* — **`Вус Антін`** (b. 1923, `Черчик`; the Vus family of Cherchyk is historically attested), and *Lisovyk* — `[...] Степан` (b. 1906, `Черчик`), all three caught in a bunker on 27.03.1946 and buried in Prylbychi.

## Verification

- **Ciphertext-only key derivation (`derive_key.py --check`):** Using a Ukrainian character bigram model (with word boundaries) trained strictly on the disjoint clear-text prose of `reading.md` (3,454 letters), an exhaustive scan of all 7-digit calendar dates in 1944–1946 and unconstrained 0..9 period-7 coordinate ascent both uniquely recover **`[1, 2, 8, 1, 9, 4, 5]`** (`12.8.1945`) as #1 (`-3.4046` vs #2 `-3.4844`).
- **Statistical null controls (`control.py`):** Scored across all 48 enciphered letter words (291 cipher letters) against 5,000 random period-7 keys on the disjoint clear-text bigram LM:
  - Two-era model (`A33`/`A32`): score `-3.2615`; 5,000 random `0..9` keys mean `-4.2096`, sd `0.1323`, **`z = 7.17`**, `0/5000` exceedances; 5,000 random `0..32` keys mean `-4.2560`, sd `0.1077`, **`z = 9.24`**, `0/5000` exceedances.
  - Sensitivity check — single alphabet `A33` across all 8 documents (no alphabet switch): `0..9` **`z = 6.68`**, `0..32` **`z = 8.01`**, `0/5000` exceedances.
  - Sensitivity check — single alphabet `A32` across all 8 documents (no alphabet switch): `0..9` **`z = 6.42`**, `0..31` **`z = 7.72`**, `0/5000` exceedances.
- **Key replay (`docs/_replay.py pereyaslavy1945 --check`):** **32 of 52 cipher tokens exact (61.5%)**, 7 bracket-marked place names, 13 unread `[...]` tokens (**20 holes total** under strict exact counting), **0 unmarked differences (0.0%)**; **211 of 295 cipher units exact (71.5%)**, 7 marked, 77 unread, 0 unmarked.
- **Scan check:** Every cipher word was re-inspected on high-resolution crops rendered directly from the eight archival PDFs (`decode.py --check` reproduces `decryption.txt` verbatim). Personal names with any supplied letter are kept as `[...]`.

- **Doubtful Cyrillic signs (image-alone vs context-settled count):** Three of the 32 exact tokens contain a handwritten Cyrillic sign that is visually ambiguous on the scan alone and settled by the independently established `12.8.1945` key plus sentence/geographic context:
  - `S16` (`28248:L13w`, `Нрщуре` → `мостів`): pos 3 shows a very faint `щ` tick (`{ш, щ}`, giving `{мортів, мостів}` in *"знищили 5 ... на головних дорогах"*).
  - `S29` (`28254:L23`, `Мьзіцл` → `Любині`): cramped margin letter at pos 6 (`{л, и, м}`).
  - `S42` (`28273:r2_c2_w2`, `Їїдт` → `Іван`): pos 2 shows only one visible dot (`{і, ї}`, giving `{ібан, іван}` after `Іваницький`).
  Counting only tokens unambiguous from the image alone gives **29 of 52 (55.8%)**; with these three key-and-context-settled signs included, **32 of 52 (61.5%)** (+ 7 bracket-marked place names = 39 of 52 = 75.0%).

## Remaining gaps

- **13 unread cipher tokens (`[...]`) across six documents (`blocker: unknown_variant_or_scribe_slip`):**
  1. `28243` S01 `Бточфик` (mech. `арицлез`), S02 `Щаюлд` (mech. `шяткщ`), S04 `Пїхрчеі` (mech. `оинпове`) — Malyna's real name and death place.
  2. `28248` S12 `Вессі` (mech. `бґйрв`), S20–S21 `вийг-вриїн` (mech. `бждв-бовіж`), S23 `Зрупітт` (mech. `жоловон`) — three locations in the Dec 1945 operational report.
  3. `28254` S24 `Бештікцир` (mech. `аґрсвисзо`) — meeting village in the Jan 1946 operational report.
  4. `28262` S30 `Гїпбщ` (mech. `виіар`) — Kat's surname; one clerk slip (`п` for `х` at pos 2, matching `Винар` from Cherchyk on `28282`), left as `[...]` because personal names are not emended.
  5. `28269` S35 `Єтиксрвй` (mech. `ервйїмюї`) — Medvedko's surname.
  6. `28273` S38 `Нбшду` (mech. `мьргк`) and S39 `Гпіє` (mech. `ькид`; pos 2 visually `{ц, п}`) — Pevnyi's surname and given name (cursive capital on S39 could also be read as 3-letter `Піг` → `Лев`, but because the stem is ambiguous and S38 has non-exact letters, both remain `[...]`).
  7. `28282` S50 `Фртпид` (mech. `уокоаа`) — Lisovyk's 6-letter surname; crucially, the immediately following given name `цужчбц` (`Степан`, S51) starts at key offset 6 and decodes 6/6 exact, proving S50 was enciphered under the same `1-2-8-1-9-4-5` key at offset 0 despite the garbled letters.

  *What was tried on these 13 tokens:* All 7 key offsets (0..6), both 32- and 33-letter alphabets (plus mid-`ь`, Russian 32, and reversed-4-block UPA alphabets), `+K`, `-2K`, Beaufort, Atbash, reversed key, all 448 misaligned-strip shifts (`c ± K - s`), all 2,190 calendar date keys in 1944–1946, 76 Ukrainian/UPA keywords, unconstrained periodic shift searches (`p=3..9` over `0..9` and `0..31`), sibling VO-2/TV-13 keys (`1-0-2-1-9-4-6`, `2-3-4-1-2-3`, `1-2-7-1-7-8-9`), single-digit omissions/duplications, leading nulls, and a male-name crib scan on S02. None resolves the 11 garbled words cleanly; they require either archival cross-referencing (clear duplicate copies or regional UPA casualty registers) or higher-resolution manuscript photography to check cursive letter segmentation.

- **7 bracket-marked place names (`blocker: clerk_slip_or_glyph_variant`):** `Мел[ь]ники` (S03, S10: `п` written for `ь`+1 in both reports), `Я[в]орів` (S14: handwritten `г` for `ґ` = `в`+2 in A33), `Завад[і]в` (S22: `я` at pos 6 where `л` gives `і`; pos 7 `є` gives exact `в`), `Шуров[а]` (S26: `б` written for `ґ` = `а`+4 in A33), and `Яворі[в]` (S40, S43: `е` written for `є` = `в`+4 in A32).

## Escalation

1. Compare the six casualty entries (`Malyna`, `Kat`, `Medvedko`, `Pevnyi`, `Lisovyk`) against published *Litopys UPA* Vol. 31 / regional Lviv Oblast rehabilitation lists (*Reabilitovani istoriieiu*) to test whether the garbled cipherwords represent clerk encryption errors on attested names or an auxiliary substitution table for specific names/villages.
2. Check archival duplicate copies (if any survive in ЦДВР or ГДА СБУ) of the December 1945 – January 1946 operational reports (`28248`, `28254`) to identify the four unread village names (`Вессі`, `вийг-вриїн`, `Зрупітт`, `Бештікцир`).
