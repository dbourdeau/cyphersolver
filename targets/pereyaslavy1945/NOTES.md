# UPA Company "Pereyaslavy I" Operational and Casualty Reports (Nov 1945 – Apr 1946)

- **Status:** read in part (**25 of 48 enciphered letter words exact = 52.1%** across all eight reports, with S16, S29, and S42 counted as holes; 28 of 48 = 58.3% if those three doubtful glyphs were counted; **18 of 22 cipher words = 81.8%** across the four reports at or above 60%: `28247`, `28262`, `28269`, `28282`, while `28243`, `28248`, `28254`, and `28273` are under 60% and marked `decoded, not read`; 11 bracket-marked letter words, 12 unread `[...]` letter words, 0.0% unmarked differences; 4 disguised figures in `28248` carry a proposed digit-stripping reading and are counted as holes: 25 of 52 = 48.1% overall, or 29 of 52 = 55.8% if accepted; key recovered from ciphertext alone)
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-10-004`, `-008`, `-009`, `-015`, `-023`, `-030`, `-034`, `-043`
- **Online scans:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), records `28243`, `28247`, `28248`, `28254`, `28262`, `28269`, `28273`, and `28282` (eight 1-page handwritten manuscripts; checksums in `sources.tsv`)
- **Date:** 25 November 1945 – 11 April 1946
- **Plaintext language:** Ukrainian (Yavoriv / Roztochchia area, Lviv Oblast)

30 December 2026: report 28282 (11 April 1946, 8 of 9 words) set to read by the short-text floor of README Conventions (at most two holes in a text of under 40 cipher words). 28247, 28262 and 28269 stay read in part, the other four decoded, not read. The counts do not change.

> **The names.** Six of these reports are casualty lists of private people, whose families may be living. The surnames and
> forenames of the fallen are given by initials in every file of this folder (maintainers, 31 December 2026). Cover names,
> years of birth and villages are kept, as is the name of the company commander, who is written about in the printed
> *Litopys UPA*. The cipher signs are kept as they stand on the sheets; the masked words were compared with the key before
> they were masked and are counted as before (exact, except the slips in S42 and S50, still marked). The key and the cipher signs are published as before, so a determined reader could still work the masked words out.

## Prior work

No prior decipherment or catalogue entry was found in this repository, in open pull requests, or in published Ukrainian Liberation Movement editions. Contemporary Warsaw duplicates of the two operational reports (`28248` and `28254`), preserved from Commander Myroslav Onyshkevych's archive, were printed in *Litopys UPA*, Vol. 31 (*УПА на Львівщині і Ярославщині. Спогади і документи вояків УПА ТВ «Розточчя», 1943–1947*, ed. Ivan Lyko, Toronto–Lviv, 2000, pp. 229–232; English summary p. 239; online at `diasporiana.org.ua/?p=12830`), where every enciphered place name, tactical noun, and numeric figure was left undeciphered with footnotes (`Зашифрована назва села`, etc., footnotes 30–45). The six casualty sheets (`28243`, `28247`, `28262`, `28269`, `28273`, `28282`) are not printed there.

## How the cipher works

The eight reports are written in clear handwritten Ukrainian with sensitive personal names, village names, one tactical noun (`мо[с]тів`, "bridges"), and four sabotage figures enciphered in-line:

1. **Letter cipher: period-7 date-key Gronsfeld shift (`12.8.1945`):**
   Every enciphered letter is shifted forward in the Ukrainian alphabet by the repeating 7-digit sequence **`[1, 2, 8, 1, 9, 4, 5]`** (derived from the date **12 August 1945**, `12.8.1945`). Decryption subtracts the same repeating sequence modulo the alphabet length:
   $$P_i = \text{ALPH}\big((\text{index}(C_i) - K_{(i + \text{offset}) \bmod 7}) \bmod N\big).$$

   - **Worked example (`Шжшшпо` -> `Черчик`, appearing 9 times across five reports):**
     Using the 33-letter alphabet `а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь` (`а=0 ... ь=32`):
     - `Ш` (28) − 1 = `Ч` (27)
     - `ж` (8) − 2 = `е` (6)
     - `ш` (28) − 8 = `р` (20)
     - `ш` (28) − 1 = `ч` (27)
     - `п` (19) − 9 = `и` (10)
     - `о` (18) − 4 = `к` (14)
     Result: **`Черчик`** (village of Cherchyk, Yavoriv district).

   - **Chronological alphabet shift (33 letters with `ґ` vs 32 letters without `ґ`):**
     - **Nov 1945 – Feb 1946 (`28243`, `28247`, `28248`, `28254`, `28262`, `28269`):** Early reports `28243` and `28247` are written in a thicker hand and signed `Бунч. Певний`; `28248`, `28254`, `28262`, and `28269` are written in a finer hand signed by `Дзвін` (`В заст. бунчуж. віс./віст. Дзвін`, then `Бунчуж. Дзвін`). All six use the 33-letter Galician Ukrainian alphabet with **`ґ`** at index 4 and **`ь`** at index 32 (`а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`). This is confirmed by exact outputs across multiple documents: `а+5=д` (`Залеска`, `28243`), `г+8=і` (`Рогізно`, `28254` and `28269`), and `б+8=з` (`Любин[і]`, `28254`). Each cipher word resets the key to position 0.
     - **Mar – Apr 1946 (`28273`, `28282`):** Signed by `Бунч. Дзвін` after the death of company sergeant-major *Pevnyi* in early March 1946 (recorded in `28273`), the clerk drops **`ґ`** and switches to the 32-letter alphabet (`а б в г д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`, `ь=31`), running the key continuously across surname and given name: S41 (10 letters, ending at offset 2) + S42 (offsets 3..6), S44 (5) + S45 (offsets 5..1), S47 (3) + S48 (offsets 3..0), and S50 (6) + S51 (offsets 6..4). All exact letters of these name pairs fit the 32-letter alphabet (`в+2=д`, `а+8=з`, `ь+5=д`, `а+4=д`, `в+5=ж`, `і+4=л`).

2. **Proposed numeric disguise in `28248` (26 December 1945):**
   Four sabotage counts in the Yavoriv raid paragraph (`285369`, `2315267`, `67120943`, `136274`) have lengths 6, 7, 8, and 6 digits. Dropping **two leading digits and three trailing digits** (`raw[2:-3]`) yields plausible figures for a single-company night raid: **`[5]`** bridges (`мо[с]тів на головних дорогах`), **`[15]`** electric poles (`стовпів електричної лінії`), over **`[120]`** telephone poles (`понад [120] телефонічної`), and **`[6]`** communications lines (`на [6] лініях`). Because no external key sheet or clear parallel figure list confirms this rule, it is presented strictly as a **proposal**, shown in brackets in `reading.md`, emitted as `no-value` in `replay.py`, and counted as holes in `profile.json`.

## What was happening

The eight reports come from UPA Company **"Pereyaslavy I"** (`підвідділ «Переяслави І»`, abbreviated `П. 1.`), part of Tactical Sector **TV-13 "Roztochchia"** in Military District **VO-2 "Buh"** (UPA-West), commanded by **Yaroslav Hamela ("Bryl")** (b. 1917 in Yavoriv, killed 1947 near Tsytulia; documented in *Litopys UPA*, Vol. 31, pp. 15, 96, 104, 228–237, 285, and *Litopys UPA. Biblioteka*, Vol. 5, Toronto–Lviv, 2003, pp. 81, 98, 149, 212, 220, 243).

- **Operational reports (`28248`, `28254`, Dec 1945 – Jan 1946):** Parallel to the Warsaw copies printed in *Litopys UPA*, Vol. 31, pp. 229–232, these record counter-informer actions (including the liquidation of a Red Army soldier, `бійця Ч.А.`, working as a woodcutter and NKVD informer in `Черчик`), a 22 December 1945 sabotage raid around `Я[в]орів` (Yavoriv) against road bridges and power/telephone lines (accompanied in Vol. 31, p. 230 by a sketch map titled *План знищення мостів, електричної і телефонної ліній*), a 25 December 1945 attack on the destroyer-battalion (*istrebiteli*) post and village offices in `Завад[і]в` (Zavadiv; Vol. 31, p. 231), a 5 January 1946 raid disarming the *istrebiteli* post in `Дацки` (Datsky), an evasion of Soviet ambushes at `Шутов[а]` (Shutova, Yavoriv district) via `Черчик` to `Рогізно` (Rohizno), and the 29 December 1945 capture of sick rifleman **`Лопух`** (Lopukh) in `Любин[і]` (Liubyni) after his grenade failed to explode (Vol. 31, p. 232).
- **Casualty reports No. IV-b (`28243`, `28247`, `28262`, `28269`, `28273`, `28282`, Nov 1945 – Apr 1946):** Record nine fallen fighters of `"Переяслави І"`:
  - *Malyna* (b. 1921, `Мел[ь]ники`, killed 17.11.1945 in a clash with Polish *shturmovtsi*, Vol. 31, p. 228; buried `Залеска-Воля`),
  - *Verhun* (V. D., b. 1923, `Черчик`, accidental self-shooting on 30.11.1945 at `Мел[ь]ники`, Vol. 31, p. 229; buried `Наконечне`),
  - *Kat* (forename O., surname unread, b. 1922, `Черчик`, killed 16.01.1946 in `Черчик`, finished himself off),
  - *Medvedko* (forename M., surname unread, b. 1921, `Рогізно`, killed 19.02.1946 during a Soviet sweep near *Lishcheshne* on the fields of Rohizno, body taken to Yavoriv, Vol. 31, pp. 233–234; clear text *"на полях с. Рогізна"* confirms `Сріїосу = Рогізно` on the same sheet),
  - *Pevnyi* (sergeant-major, b. 1907, `Яворі[в]`, killed in the forest near *Lishcheshne* and body taken to Sudova Vyshnia; dated 7.03.1946 on casualty sheet `28273`, 1.03.1946 in Vol. 31, p. 234, and 2.03.1946 in *Biblioteka* Vol. 5, pp. 84, 102, 150, 213, 224, 345, which likewise lacks his surname),
  - *Kruk* (I. I., squad leader, b. 1919, `Яворі[в]`, killed 7.03.1946 on the fields of `с. Вілька Роснівська` and buried in Krakovets; Vol. 31, p. 235 records the same death and burial under pseudonym *Kruk* in `с. В.[оля] Роснівська` without giving his surname),
  - *Tyhr* (V. I., b. 1918, `Черчик`), *Soroka* (V. A., b. 1923, `Черчик`), and *Lisovyk* (P. S., b. 1906, `Черчик`), all three caught in a bunker on 27.03.1946 and buried in Prylbychi. All three men are attested together in *Litopys UPA. Biblioteka*, Vol. 5 (Horbal 2003, from Soviet DALO files giving death date 25.03.1946 at khutir Senativ / Cholgyni): *Tyhr* (V. I., Cherchyk, pp. 220, 249), *Soroka* (V. A., recorded under pseudonym *Rul* from Tyhr's group, pp. 221, 225, 255, 358), and *Lisovyk* (P. S., deputy of Tyhr, pp. 223, 224, 318, 349).

## Verification

- **Ciphertext-only key derivation (`derive_key.py --check`):** Using a Ukrainian character bigram model (with word boundaries) trained strictly on the disjoint clear-text prose of `reading.md` (outside `⟦...⟧`), an exhaustive scan of all 7-digit calendar dates in 1944–1946 and unconstrained `0..9` period-7 coordinate ascent both uniquely recover **`[1, 2, 8, 1, 9, 4, 5]`** (`12.8.1945`) as #1 (`-3.3893` vs #2 `-3.4702`).
- **Statistical null controls (`control.py`):** Scored across all 48 enciphered letter words (290 unambiguous cipher letters, skipping `?` at S29 pos 6) against 5,000 random period-7 keys on the disjoint clear-text bigram LM (3,396 clear letters):
  - Two-era model (`A33`/`A32`): score `-3.2721`; 5,000 random `0..9` keys mean `-4.1994`, sd `0.1321`, **`z = 7.02`**, `0/5000` exceedances; 5,000 random `0..32` keys mean `-4.2488`, sd `0.1077`, **`z = 9.07`**, `0/5000` exceedances.
  - Sensitivity check, single alphabet `A33` across all 8 documents: `0..9` **`z = 6.66`**, `0..32` **`z = 8.02`**, `0/5000` exceedances.
  - Sensitivity check, single alphabet `A32` across all 8 documents: `0..9` **`z = 6.34`**, `0..31` **`z = 7.68`**, `0/5000` exceedances.
- **Key replay (`docs/_replay.py pereyaslavy1945 --check`):** **25 of 48 enciphered letter words exact (52.1%)**, 11 bracket-marked, 12 unread `[...]`, **0 unmarked differences (0.0%)**, and 4 `no-value` open items (the 4 proposed disguised numbers in `28248`); **209 of 290 letter units exact (72.1%)**, 10 marked, 71 unread, 5 `no-value` (4 numeric figures + 1 `?` at S29 pos 6), 0 unmarked.
- **Per-document breakdown:**
  - Counted (`read in part`, >= 60%): `28247` (4/5 = 80.0%), `28262` (4/5 = 80.0%), `28269` (2/3 = 66.7%), `28282` (8/9 = 88.9%) — combined **18 of 22 (81.8%)**.
  - Below 60% (`decoded, not read`): `28243` (2/6 = 33.3%), `28248` (1/12 = 8.3% with the 4 proposed numbers counted as holes; 1/8 = 12.5% letter words alone; 5/12 = 41.7% if the proposed numeric rule were accepted), `28254` (3/6 = 50.0%), `28273` (1/6 = 16.7%).
- **Scan check:** Every clear-text word, name, and cipher span was re-checked on native-resolution crops extracted directly from the eight archival PDFs (`decode.py --check` reproduces `decryption.txt` verbatim).

## Transcription doubts

- `S16` (`28248:L13w`, `Нршуре`) - read: `мо[с]тів` (counted as hole); checked: image, decode, transcription (Warsaw duplicate in Vol. 31, p. 230); the ЦДВР scan shows tail-less `ш` (`Нршуре` -> `мортів`), whereas the Warsaw duplicate prints `Нрщуре` (-> `мостів`) alongside a map titled *План знищення мостів*.
- `S26` (`28254:L13`, `Щхюпіб`) - read: `Шутов[а]` (counted as hole); checked: image, decode, transcription (Vol. 31, p. 232); zoomed crop and Vol. 31 both confirm `ю` at pos 3 (`шутовю`, `б` for `ґ` = `а`+4), naming the village of Shutova in Yavoriv district.
- `S29` (`28254:L23`, `Мьзіц?`) - read: `Любин[і]` (counted as hole); checked: image, decode, transcription (Vol. 31, p. 232); pos 6 is cramped at the right margin (`{м, и, л}`; Vol. 31 prints `Мвзіцм`), transcribed `?` -> `любин?`.
- `S42` (`28273:r2_c2_w2`, `Їідт`) - read: `І.[в]` (counted as hole); checked: image, decode; zoomed crop shows a single dot over pos 2 (`і`, giving `б`, where the double-dotted `ї` would give the `в` of the common forename).
- `S50` (`28282:r3_c2_w1`, `Рртпид`) - read: `П.[р]` (counted as hole); checked: image, decode, external register (*Litopys UPA. Biblioteka*, Vol. 5, pp. 223–224, 349); zoomed crop confirms capital `Р` (not `Ф`), giving `а` for `р` at pos 5 (`и` for `щ`) in the surname of P. S. (*Lisovyk*).

## Clear-text scan audit

Every clear-text word, name, place, and signature across all eight reports was re-checked on native-resolution crops extracted from the archival PDFs (and cross-checked where available against the contemporary Warsaw duplicates in *Litopys UPA*, Vol. 31, pp. 229–235):

- `28248`: corrected `бійця Я.Ф.` to `бійця Ч.А.` (Red Army soldier, *Червоної Армії*, confirmed in Vol. 31, p. 230), `та по переслуханні` to `а по переслуханні`, `удоводнено` to `удовіднено`, and `станиця істребітєлів` to `стан. істрибітелів`; verified `стріл. Цигана`.
- `28254`: corrected `стр. Ліщука` / `Стр. Ліщук` to `стр. Лопуха` / `Стр. Лопух` (clear in both occurrences and confirmed in Vol. 31, p. 232) and `живим` to `живий`. The name after `на спеціяльну всипу` begins with capital `Б` (matching `Бриль`) and ends in `-ка` with unclear middle strokes on the ЦДВР scan, so it is left unread as `[?]` rather than guessing an accusation; the Warsaw duplicate in Vol. 31, p. 232 prints `Батька`.
- `28273`: corrected `біля Міщиного` to `біля Ліщешного` (hamlet *Lishcheshne* near Selyska/Rohizno, confirmed in Vol. 31, pp. 233–234, 293) and `с. Вілова Росівська` to `с. Вілька Роснівська` (modern *Rosnivka*, Yavoriv district; ms. first word looks like `Вілова`/`Вілька`, Vol. 31, p. 235 prints `с. В.[оля] Роснівська`).
- `28243`, `28247`, `28262`, `28269`, `28282`: verified all pseudonyms (`Малина`, `Вергун`, `Кат`, `Медведко`, `Тигр`, `Сорока`, `Лісовик`), places (`Рогізна`, `Яворів`, `Судова Вишня`, `Краковець`, `Прилбичі`), and restored the bottom signatures (`Бунч. Певний. К-р Бриль.` on `28243`/`28247`; `В заст. бунч. віст. Дзвін. К-р Бриль.` on `28262`; `Бунч. Дзвін. К-р Бриль.` on `28273`/`28282`).

## Remaining gaps

- 12 unread letter words (`[...]`) across six reports (`28243`: S01 `Бточфик`, S02 `Щаюлд`, S04 `Пїхрчеі`; `28248`: S12 `Вессі`, S20–S21 `вийг-вриїн`, S23 `Зрупітт`; `28254`: S24 `Бештікцир`; `28262`: S30 `Гїпбщ`; `28269`: S35 `Єтиксрвй`; `28273`: S38 `Нбшду`, S39 `Гпіє`) - blocker: needs-physical-access; comparison of `28248` and `28254` with the contemporary Warsaw duplicates printed in *Litopys UPA*, Vol. 31 (pp. 229–232) shows that the garbled village names on the ЦДВР copies arose from scribal recopying errors of the same `12.8.1945` cipher (`Вессі` <- Warsaw `Вххсі` -> `бунрв`, one letter from *Бунів*; `вийг-вриїн` <- Warsaw `випє-Ориіт` -> `бжіе-новий`, where `Ориіт` is exact *Новий* and `випє` is two letters from *Яжів*; `Бештікцир` <- Warsaw `Ґхюпікцл` -> exact `гутовиск`). The remaining unread personal names (`Malyna`, `Kat`'s surname S30 `Гїпбщ`, `Medvedko`'s surname S35, and `Pevnyi` S38–S39) are absent from Vol. 31 and *Biblioteka* Vol. 5 and require archival duplicates or regional casualty files.
- 11 bracket-marked letter words (`Мел[ь]ники` S03/S10, `Я[в]орів` S14, `мо[с]тів` S16, `Завад[і]в` S22, `Шутов[а]` S26, `Любин[і]` S29, `Яворі[в]` S40/S43, `І.[в]` S42, `П.[р]` S50) - blocker: illegible; each carries one clerk slip, handwritten glyph omission/variant, or cramped margin glyph on the ЦДВР scan and is counted as a hole.
- 4 disguised numeric figures in `28248` (`285369`, `2315267`, `67120943`, `136274`) - blocker: no-key-material; stripping two leading and three trailing digits (`raw[2:-3]` -> proposed `[5]`, `[15]`, `[120]`, `[6]`) lacks an external key sheet or clear parallel figure list, so all four are bracket-marked and counted as holes.

Methods tried on the garbled words before marking them open: all 7 key offsets (0..6), 32- and 33-letter alphabets (plus mid-`ь`, Russian 32, and reversed-4-block UPA alphabets), `+K`, `-2K`, Beaufort, Atbash, reversed key, all 448 misaligned-strip shifts, all 2,190 calendar date keys in 1944–1946, 76 Ukrainian/UPA keywords, unconstrained periodic searches (`p=3..9`), sibling VO-2/TV-13 keys, single-digit omissions/duplications, leading nulls, and full-text searches of *Litopys UPA* Vol. 31 and *Litopys UPA. Biblioteka* Vol. 5.

## Escalation

- [x] siblings: checked neighbouring `acdvr-31-10-*` files on `avr.org.ua` and the Warsaw duplicates of `28248` and `28254` in *Litopys UPA* Vol. 31 (pp. 228–237), which confirmed scribal copying corruption on `28248` and `28254` and supplied no duplicate copies of the six casualty sheets.
- [x] clear-pages: checked all clear prose and margins across all eight sheets (confirming `Рогізно` from clear `с. Рогізна` on `28269`, correcting `Ч.А.`, `Лопух`, `Ліщешного`, and `Вілька Роснівська`, and marking the unclear `28254` informer name as `[?]`).
- [x] known-keys: tested the `12.8.1945` key across all offsets, alphabets, and variants, plus sibling VO-2/TV-13 keys (`1-0-2-1-9-4-6`, `2-3-4-1-2-3`, `1-2-7-1-7-8-9`) and all 1944–1946 calendar date keys.
- [x] print: searched *Litopys UPA* Vol. 31 (Toronto–Lviv, 2000) and *Litopys UPA. Biblioteka* Vol. 5 (Horbal, Toronto–Lviv, 2003); Vol. 31 prints `28248` and `28254` undeciphered, and Vol. 5 attests the three men of report 28282 (*Tyhr*, *Soroka* and *Lisovyk*, clarifying the slip in S50 `Рртпид`), while *Malyna*, *Kat*, *Medvedko*, *Kruk*'s surname, and *Pevnyi*'s surname are absent from both volumes.
- [x] key-rebuild: verified the 33-letter (`Nov 1945–Feb 1946`) and 32-letter (`Mar–Apr 1946`) alphabet schedules and continuous surname+given-name key progression; no further key parameters remain open.
- [x] retry: retried every unread word and doubtful glyph against zoomed PDF crops and the full Vol. 31 / Vol. 5 cross-check; remaining gaps require archival duplicates (ЦДВР, ГДА СБУ, Potichnyj Collection) or regional casualty registers (*Reabilitovani istoriieiu: Lvivska oblast*).
