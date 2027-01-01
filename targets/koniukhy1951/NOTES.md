# Novyi Yarychiv OUN Youth-Recruit Roll Seized in the Koniukhy Tract (September 1951)

- **Status:** read in part (`156 / 197 = 79.2%` strict unredacted lexical cipher words+numerals exact with `41` holes tabulated in `slips.tsv`; `139 / 180 = 77.2%` unredacted fraction words alone excluding `17` exact `-748` numerals; `893 / 920 = 97.07%` unredacted fraction tokens valued; `0.0%` unmarked replay differences; `124` personal-name signs across `20` name words redacted for privacy)
- **Archive / Shelfmark:** Sectoral State Archive of the Security Service of Ukraine (HDA SBU), Kyiv, f. 13, spr. 372, t. 26, ff. 154–156 (`hdasbu-13-0-372-26-027.pdf`)
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [22227](https://avr.org.ua/viewDoc/22227) (3 handwritten pages, open public viewer; SHA-256 `99725af566067128f369bff83337375f72ecc7dd013dcd99bc2f20097fd5b45e`)
- **Companion archival folios in the same file:**
  - f. 153 (`avr.org.ua` record [22226](https://avr.org.ua/viewDoc/22226), SHA-256 `0433c81543bf609df371949271d7402b7238fec1dc6bc315bee54b21220849b2`): MGB archival cover note recording the 7 September 1951 seizure and naming the key brochure (*Чорноморець — «Збірка поезій»*).
  - ff. 157–158 (`avr.org.ua` record [22228](https://avr.org.ua/viewDoc/22228), SHA-256 `34f01e22d9aafebb9948079354b27b7cfd008665d7da7cfc296c584c96c69132`): Period MGB Russian translation/decipherment of all seven Novyi Yarychiv raion entries signed by Sr. Lt. M. on 12 September 1951 (certified April 1958 by Sr. Lt. B.).
- **Date:** 1951 (seized 7 September 1951; MGB translation dated 12 September 1951)
- **Plaintext language:** Ukrainian (Galician dialect)
- **Privacy redaction:** The seven recruits listed in this roll were born in 1930–1932 and some may still be living. At the maintainers' request, their surnames, first names, and father's names (20 words encoded by 124 fraction signs on the first line of each entry, excluding their underground pseudonyms) are hidden throughout this package. Their home villages are masked too, and only the district or county is given (maintainers, 31 December 2026); cover names and birth years are kept. The cipher signs of the village names are kept as they stand on the sheet; the masked words were compared with the key before they were masked and are counted as before. The key and these signs are published, so a determined reader could still work the villages out. The names stand as `[name: N signs]` in `transcription.txt`, `[name]` in `reading.md`, `translation.md`, and `decryption.txt`; the villages as `(закрито)` in `reading.md` and `[village masked]` in `decryption.txt`. All sign, word, replay, and control counts reported here are recomputed strictly on the remaining unredacted text (`920` fraction tokens across `110` distinct ink signs + `17` shifted numerals; `1,044` total fraction tokens across `115` signs appear on the three scans before redaction).
- **Prior decipherment (not a first break):** MGB Sr. Lt. M. deciphered and translated these seven profiles into Russian on 12 September 1951 (`22228`, ff. 157–158) using the captured key booklet *Чорноморець — «Збірка поезій»*. Our contribution is: (1) identifying and transcribing verbatim the untitled 3-page handwritten ciphertext (`22227`, catalogued on `avr.org.ua` only as *"Без назви. Документ із зображенням цифрових кодів"*), (2) rebuilding `87` unredacted homophonic fraction signs (`key.tsv`), the exact `+748` numerical disguise, and partial verse fragments of the lost key booklet, and (3) recovering the original Ukrainian wording—including passages left blank, omitted, or altered in Sr. Lt. M.'s 1951 Russian translation—while keeping every 1951 ink slip and unvalued sign explicitly marked as a hole.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

---

## How the cipher works

Every letter (and two punctuation marks encoded by four signs: `1/9`, `3/9`, `4/9 = '.'`, `5/25 = ':'`) is written as a handwritten vertical fraction **`line / column`**, pointing to the occurrence of that character on a chosen page of the OUN underground poetry brochure ***Чорноморець — «Збірка поезій»*** (named on f. 153, `avr.org.ua/viewDoc/22226`). Common Ukrainian letters are drawn homophonically from lines 1–6 (up to 6 homophones for `в`, `к`, and `о`), while rarer letters come from deeper lines (`9/32 = ь`, `11/9 = є`, `12/1 = б`, `13/30 = ф`, `15/11 = ж`, `16/13 = щ`, `23/1 = ж`, `23/9 = ю`, `24/9 = ю`). Word spaces are mostly kept, though several short phrases run together.

All numerals in the text (birth years, school grades, and numeric recognition pairs) are enciphered separately by **adding the fixed constant `748`** (`748` is even pencilled by the 1951 MGB analyst underneath `2679` on f. 154 and `2680` on f. 155). Subtracting `748` recovers every single number (`17 / 17` exact).

### Worked line (`F154_E4_L7`, Entry 4 recognition pair; plus `F154_E4_L2` birth year)

- Ciphertext (`F154_E4_L7`): `6/16  2/7  9/9 ,  6/16  2/21  9/9`
  - `6/16` → **`ч`** (line 6, col. 16)
  - `2/7` → **`и`** (line 2, col. 7)
  - `9/9` → **`й`** (line 9, col. 9)
  - `,` → clear comma
  - `6/16` → **`ч`**
  - `2/21` → **`у`** (line 2, col. 21; repeat-confirmed across the three pages)
  - `9/9` → **`й`**
  - Result: **`Чий, Чуй`** (matching `22228` Entry 4: `"Чий — Чуй"`).
- Shifted numerals: `2678 - 748 = 1930` (birth year of Entry 4, "Ostap", `F154_E4_L2`); `752 - 748 = 4` (4 grades of elementary school, `F154_E4_L4`); `763 - 748 = 15` and `799 - 748 = 51` (Entry 5 password `15 - 51`, `F154_E5_L9`).

---

## What was happening

According to the MGB archival cover note (`avr.org.ua/viewDoc/22226`, f. 153), on **7 September 1951** Soviet security forces discovered a bunker of the **Zhovkva nadraion OUN leadership** (*Жолківський надрайонний провід ОУН*) in the **"Koniukhy" forest tract** (*урочище Конюхи*, Novyi Yarychiv raion, Lviv oblast). Inside they seized enciphered lists of **59 young recruits** (*"юнаків"*) secretly recruited into the OUN across seven raions north and east of Lviv (Novyi Yarychiv 7, Velyki Mosty 4, Kulykiv 16, Zhovkva 12, Rava-Ruska 4, Briukhovychi 10, Maheriv 6), together with their cipher key, the underground OUN poetry pamphlet *Чорноморець — «Збірка поезій»*.

Folios 154–156 (`avr.org.ua/viewDoc/22227`) preserve the **Novyi Yarychiv raion roll of all seven recruits**, bound out of sequence in the dossier: f. 156 holds Entries 1–3 (pseudonyms "Nechai", "Bystryi", "Chumak"), f. 154 holds Entries 4–5 ("Ostap", "Orest"), and f. 155 holds Entries 6–7 ("Ihor", "Vasylko"). Each profile records the recruit's full name and father's name (redacted here for privacy), underground pseudonym, birth year, native village (and resettlement status for displaced youths from Peremyshl county; the villages are masked here), education, occupation, and a two-part verbal recognition password (*кличка*) plus short challenge-response pair for underground couriers.

### What the cipher original adds beyond the 1951 MGB Russian translation (`22228`)

| Entry | `22228` (Sr. Lt. M., 12 Sep 1951 Russian translation) | `22227` (Decoded Ukrainian cipher original) |
|---|---|---|
| **1 (`F156_E1`, "Nechai")** | `Играете ли Вы в футбол? — Играю только в волейбол` | Preserves Galician sports terminology: `чи ви грає[...]е копаний мяч — граю лише відбиванки`. |
| **2 (`F156_E2`, "Bystryi")** | `1931`, `7 кл.`, `"Могу продать _______"` (blank left untranslated) | Reads `2680 - 748 = 1932`, `753 - 748 = 5 кл. н ш`, `голуб[...]в л[и]стоношів` ("carrier pigeons"), and reply `[м]ожу продати лиш[...] шекій` — ink slips in `л[и]стоношів` (`2/2 = а`) and `[м]ожу` (`2/8 = в`, with crossed `3/7 = о` exact), open `1/17` at the end of `лиш[...]`, and the Polish/Galician pigeon-fanciers' term *шекій* (*szeki* / German *Schecke*, piebald pigeons), explaining why Sr. Lt. M. left a blank. |
| **3 (`F156_E3`, "Chumak")** | `1933` | Reads `2680 - 748 = 1932`. |
| **4 (`F154_E4`, "Ostap")** | `рабочий, каменщик (муляр)` (stonemason) | Explicitly reads `столяр` (carpenter) and `осібн[...]к` (independent farmer). |
| **5 (`F154_E5`, "Orest")** | `Конституцию СССР` | Encodes `конститусію` using `1/1 = с` for `ц` (no `ц` coordinate in key lines 1–6). |
| **6 (`F155_E6`, "Ihor")** | village name in one word, `ученик 10 кл.`, `"Имеете ли Вы шубу? — Имею только шинель"` | Preserves the Ukrainian original `к[о]жух` (sheepskin coat, single inversion slip `2/3` for `3/2`, rendered generically as Russian `шубу`), the full village name (masked), `10 класу с ш`, and `маю шинель` (without `только`). |
| **7 (`F155_E7`, "Vasylko")** | `1929`, village name in one word, education omitted, `"Без пароля. В 1950 г. взят в Советскую Армию?"` | Reads `2678 - 748 = 1930`, the full village name (masked), `освіта 7 кл. н ш`, `забрали в армію`, plus a clear Ukrainian correction by the scribe at the bottom of f. 155, on the spelling of a surname (its content is left out here for privacy). |

---

## Reconstructed Key-Booklet Coordinate Grid (*Чорноморець — «Збірка поезій»*)

Placing the `87` unredacted valued `(line, col)` signs back onto their page coordinates recovers four consecutive multi-letter runs of Ukrainian text from the lost key booklet, providing independent structural verification of the key table:

```text
L01 (1..38): ста..... . голкв.ч..х....ї........к....з   (c10-14: 'голкв', 1/9 = '.', 1/11 = 'о' x3)
L02 (1..39): дан..миверхо...ї....у...і....є..ш.....ш    (c06-12: 'миверхо' — 7 consecutive signs!)
L03 (1..39): пор.дком . в......................к.....к  (c01-09: 'пор[я]дком.' — 8 of 9 consecutive!)
L04 (1..39): ста..яив . вер.........у................ю  (c06-12: 'яив.вер' — 7 consecutive incl. 4/9 = '.' x2!)
L05 (1..46): вер.о.н......у......л...:......п..з..........ч  (5/25 = ':')
L06 (1..46): р...у..........ч..п..к.......................ч
L07 (1..05): ...пр
L09 (1..32): ..є....ій......................ь
L11 (1..09): ........є
L12 (1..18): б.........ч....к.к
L13 (1..30): .............................ф
L15 (1..11): ..........ж
L16 (1..13): ............щ
L23 (1..09): ж.......ю
L24 (1..09): ........ю
```

In particular, `L01 c10–14` (**`голкв`**), `L02 c06–12` (**`миверхо`**), `L03 c01–09` (**`пор[я]дком.`**), and `L04 c06–12` (**`яив.вер`**) confirm the recovered coordinates directly from the underlying verse text. (Two valued signs that now have `count = 1` in the unredacted body, `5/35 = з` and `7/4 = п`, were also corroborated in the redacted name lines.)

---

## Crossed-7 and Full-Page Ink Audit

All three pages (`ff. 154–156`) were re-audited sign by sign on 1-bit Otsu-thresholded zooms, with special attention to every `7`, `2`, and `4` across all three pages (the 1951 clerk crosses his `7`, which can resemble a `2` or `4`). Nine signs were corrected verbatim on the scans:
- `F156_E2_L5` (`кли[...]ка[...]`, 3rd sign): `2/2` → **`2/7`** (clear crossed `7`, exact `и`; removes false slip)
- `F156_E2_L6` (`[м]ожу`, 2nd sign): `3/2` → **`3/7`** (clear crossed `7`, exact `о`)
- `F156_E2_L6` (`лиш[...]`, 2nd sign): `4/2` → **`2/7`** (clear upper `2`, not `4`; denominator read `2/7 = и` from its descending stem and mid-height crossbar tick, though the light left side of the crossbar leaves `2/2 = а` visually possible — the word already counts as a hole via final `1/17`)
- `F156_E2_L6` (`лиш[...]`, last sign): `1/14` → **`1/17`** (clear crossed `7` in denominator; left open `?`)
- `F154_E4_L1` (`Остап`, 3rd sign): `1/6` → **`1/2`** (clear flat-bottom `2`, exact `т`; leaves `1/6` conflicting across 4 different letters on `ff. 154–156`, so `1/6` is now left open `?`)
- `F155_E6_L3` (masked village, 5th sign): `1/3` → **`4/3`** (clear open-top `4`, exact)
- `F155_E7_L2` (`Василько`, 4th sign): `2/7` → **`4/7`** (clear open-top `4` over crossed `7`, exact `и`)
- `F155_E7_L3` (masked village, 1st word, 4th sign): `6/16` → **`6/46`** (clear `46`, exact)
- `F155_E7_L3` (masked village, 2nd word, 2nd sign): `4/25` → **`4/2`** (single-digit denominator `2`, exact; eliminates spurious singleton `4/25`)

All remaining `7`, `2`, and `4` tokens across `ff. 154–156` match the scans verbatim (including `F156_E2_L6` `л[и]стоношів` `2/2`, `F156_E3_L3` `Перемишль` `7/4` and `2/6`, `F156_E3_L4` `район[...]` `1/29`, `F156_E3_L5` `о[...]л.` `12/4`, `F156_E3_L7` `7/10`, `F156_E3_L8` `6/4` and `2/4`, and `F155_E7_NOTE` `2/7` and `4/29`).

## Transcription doubts

Twenty-three unvalued open signs (`27` unredacted tokens affecting `25` words) are left strictly as `?` in `key.tsv` and `[...]` in `reading.md`:

- `1/6` (`F154_E4_L6` `осібн[...]к`, `F155_E7_L4` `Ново[...]ричівского`, `F156_E2_L7` `Са[...]`, `F156_E3_L9` `шос[...]их`): clear `1/6` in ink at four positions corresponding to four different expected letters (`и`, `я`, `м`, `т` — likely numerator slips for `4/6 = я`, `2/6 = м`, etc.); left open without majority support; read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `4/16` (`F154_E4_L4`, `ос[...]іта`): clear `4/16` in ink (likely clerk slip for `4/10 = в`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `3/12` (`F154_E4_L5`, `колг[...]спі`): clear `3/12` in ink immediately after `1/12 1/10` (likely slip for `3/2 = о`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `4/19` (`F154_E5_L5`, `лісоте[...]нічно-`): clear `4/19` in ink (likely slip for `1/19 = х`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `2/23` and `2/44` (`F154_E5_L7`, `СС[...]`): final two tokens at right margin (corresponding to `СССР` in `22228`, occur once each); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `12/45` (`F155_E6_L2`, `п[о]в[...]т`): cramped/overwritten fourth token (`12/45` vs `2/45` vs `2/25`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `4/29` (`F155_E7_NOTE`, `прізвищ[...]`): clear cursive `2` in `29` (ambiguous case ending `-у`/`-і`/`-е`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `8/2` (`F156_E1_L5`, `грає[...]е`): clear figure-8 numerator `8/2` in ink (expected `т`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `8/46` and `1/25` (`F156_E2_L5`, `кли[...]ка[...]`): closed-loop `8/46` (for `6/46 = ч`) and clear `1/25` (for `5/25 = :`), occur once each; read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `2/5` (`F156_E2_L5`, `голуб[...]в`): clear single-digit denominator `2/5` (likely omitted `2` from `2/25 = і`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `1/17` (`F156_E2_L6`, `лиш[...]`): clear crossed `7` in `1/17` (expected `е`, occurs once); preceding token has clear upper `2` (`2/7 = и` vs visually possible `2/2 = а`); read: open `[...]`; checked: 1-bit multi-threshold image zoom, decode.
- `4/33` (`F156_E2_L7`, `са[...]`): open-top `4/33` across horizontal fold (likely slip for `1/33 = к`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `6/3` (`F156_E3_L2`, `ур[о]д[...].`): clear `3/5 6/3` in ink (transposed/garbled `од`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `12/33` (`F156_E3_L3`, in a masked village name): clear `12/33` in ink (occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `1/29` (`F156_E3_L4`, `район[...]`): clear `1/29` in ink (expected `у`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `5/20` (`F156_E3_L4`, `Новояричівс[...]ог[о]`): clear `5/20` in ink (expected `к`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `12/4` (`F156_E3_L5`, `о[...]л.`): clear `12/4` in ink (clerk slip for `12/1 = б`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `7/10` (`F156_E3_L7`, `д[о][...]чились`): European crossed `7/10` in ink (likely slip for `4/10 = в`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `6/14` (`F156_E3_L7`, `[...]а`): clear `6/14` before `1/3 = а` (expected `н` in `на`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `6/4` (`F156_E3_L8`, `[...]а` and `в[...]ився`): clear `6/4` twice on line 8 for two different expected letters (`н` and `ч`), proving a clerk slip; read: open `[...]`; checked: 1-bit zoomed image crop, decode.
- `2/4` (`F156_E3_L8`, `[...]е`): clear `2/4` before `2/9 = е` (slip for `2/3 = н`, occurs once); read: open `[...]`; checked: 1-bit zoomed image crop, decode.

## Verified 1951 Scribe Slips

All `41` unredacted hole words across the three pages (`16` valued clerk slips, `21` open-sign words, and `4` words containing both) are listed one per row in **`slips.tsv`** with exact ink tokens and mechanical key output. Frequent slip patterns by the 1951 scribe include writing `1/10` (`г`) for `4/10` (`в`) (four times in Entry 5's unredacted body), inverting `2/3` (`н`) for `3/2` (`о`) (five times across Entries 4, 6, 3), writing `1/6` across four different letters (now left open `?`), substituting `1/1` (`с`) for `ц`, and writing `2/2` (`а`) for `и` (`л[и]стоношів`). Because the key was rebuilt from this document without the surviving key booklet, every unredacted word containing any slip or open sign is counted strictly as a hole (`156 / 197 = 79.2%` exact).

---

## Verification

- **Mechanical reproduction (`python3 decode.py --check`):** exits 0 (`decryption.txt` matches `transcription.txt` + `key.tsv` + `-748` verbatim across all `920` unredacted fraction tokens, `124` redacted name signs, and `17` shifted numerals).
- **Key coverage (unredacted body):** `87 / 110` distinct fraction signs valued covering **`893 / 920` tokens (`97.07%`)**; **`71` repeat-confirmed signs (`>= 2` occurrences)** alone cover **`877 / 920` tokens (`95.33%`)**; `16` context/gloss singletons (`1.74%`); `23` open signs covering `27` tokens (`2.93%`) left unvalued (`?`).
- **Strict word-level count (recomputed on the unredacted text, excluding the `20` redacted name words; every slip or open-sign word counted as a hole):**
  - Joined lexical cipher words + `17` exact `-748` shifted numerals (`197` total, joining the 5 line-wrapped words `Микл-ашів`, `Но[в]оя-ричі[в]ско-го`, `лісоте[...]нічно-го`, `м-аєте`, `Львівс-ка`): **`156 / 197` exact (`79.2%`)**, **`41` holes** (`slips.tsv`).
  - Fraction words alone (excluding the `17` shifted numerals): **`139 / 180` exact (`77.2%`)**, `41` holes.
  - Per-line whitespace tokens inside `⟦...⟧` before joining the 5 line-wrapped words: **`161 / 202` exact (`79.7%`)**, `41` holes (`144 / 185 = 77.8%` excl. numerals).
- **Key replay (`docs/_replay.py koniukhy1951 --check`):** exits 0 (`reproduces (every difference marked)`):
  - Letter units (`replay.json`): **`869 / 888` exact (`97.9%`; `98.0%` with `i/y`)**, `18` marked, `27` open (`no-value`), **`0` silent**, **`0` dropped**, **`0.0%` unmarked** (most values on one sign: `3`).
  - Replay word units (where `[...]` splits open-sign words inside `_replay.py`): `180 / 200` exact (`90.0%`), `1` `i/y` (`Льв[і]вска`), `19` marked, `26` `no-value`, `0` silent, `0` dropped, `0.0%` unmarked.
- **Statistical null controls (`python3 control.py`):** 5,000 random homophonic value-multiset permutations per test scored on the `920` unredacted body tokens using a strictly disjoint Ukrainian character bigram LM trained on external 1945–1949 UPA/OUN clear Ukrainian prose (`6,358` words, `40,391` letters, zero overlap with `22227`):
  - `all_valued` (`83` letter signs, `852` bigram-eligible tokens): `true = -2.8842`, `null = -4.3248 ± 0.1438`, **`z = 10.02`**, `p = 0.000200`, `0/5,000`.
  - `repeat_only_ge2` (`67` letter signs, `828` tokens): `true = -2.8624`, `null = -4.2407 ± 0.1437`, **`z = 9.59`**, `p = 0.000200`, `0/5,000`.
  - `repeat_only_ge3` (`57` letter signs, `801` tokens): `true = -2.8221`, `null = -4.1529 ± 0.1411`, **`z = 9.43`**, `p = 0.000200`, `0/5,000`.
  - `split_f154_155_to_f156` (`47` shared signs from ff. 154–155 scored strictly on f. 156, `364` tokens): `true = -2.7612`, `null = -4.1630 ± 0.1623`, **`z = 8.63`**, `p = 0.000200`, `0/5,000`.
  - `split_f156_to_f154_155` (`47` shared signs from f. 156 scored strictly on ff. 154–155, `385` tokens): `true = -2.8571`, `null = -4.1576 ± 0.1595`, **`z = 8.15`**, `p = 0.000200`, `0/5,000`.
  - `num_offset_748`: `17 / 17` exact (`7` birth years in `1930..1932`, `6` school grades in `4..10`, `4` password numerals `15-51` and `7-70`).

---

## Remaining gaps

- **23 unvalued open fraction signs (`27 / 920 = 2.93%` of unredacted fraction tokens, affecting 25 words listed in `slips.tsv`)** — blocker: no-key-material; each occurs once or conflicts across multiple letters (`1/6` across 4 letters, `6/4` across 2 letters), and settling whether any is a rare key coordinate vs. a 1951 clerk slip requires a surviving copy of the underground OUN poetry brochure *Чорноморець — «Збірка поезій»* (named in `avr.org.ua/viewDoc/22226`) or additional enciphered raion rolls from the same 7 September 1951 Koniukhy seizure.
- **16 additional unredacted words containing 1951 clerk slips on valued signs (`41` hole words total in `slips.tsv`)** — blocker: no-key-material; verified verbatim on 1-bit zoomed crops of the unique surviving manuscript witness (`avr.org.ua/viewDoc/22227`), and without a surviving key sheet or second enciphered copy of the Novyi Yarychiv roll, every corrected slip remains a hole under the strict rebuilt-key counting rule.

## Escalation

- [x] siblings: opened adjacent archival records in HDA SBU f. 13, spr. 372, t. 26 (`avr.org.ua` 22224–22230), locating the seizure cover note f. 153 (`22226`) and period MGB translation ff. 157–158 (`22228`); no other enciphered raion rolls or key-booklet scans are digitized in the series.
- [x] clear-pages: checked adjacent folios (`22226` f. 153 and `22228` ff. 157–158) and the 1951 scribe's own clear-text Ukrainian erratum note at the bottom of f. 155; used `22228` to verify dates and glosses.
- [x] known-keys: checked other digitized OUN/UPA fraction ciphers in `avr.org.ua` (including `ivan1946` and nearby HDA SBU f. 13 folders); each uses a distinct key brochure and none reproduces *Чорноморець — «Збірка поезій»*.
- [x] print: searched archival catalogues and online Ukrainian liberation-movement editions (`avr.org.ua`) for the underground poetry brochure *Чорноморець — «Збірка поезій»*; no digitized copy of the booklet was found.
- [x] key-rebuild: aligned all 7 entries against `22228`, rebuilt `87 / 110` unredacted signs (`71` repeat-confirmed covering `95.33%` of unredacted tokens, including `1/11 = о` [3×], `4/9 = .` [2×]), reconstructed four consecutive key-page runs (`голкв`, `миверхо`, `пор[я]дком.`, `яив.вер`), and verified via 5,000-trial disjoint bigram and cross-folio controls (`z = 8.15–10.02`, `0/5,000`).
- [x] retry: re-audited every `7`, `2`, and `4` across all three pages (`ff. 154–156`) on 1-bit Otsu zooms (correcting 9 ink tokens, leaving 4-way conflicting `1/6` and crossed-7 `1/17` open), redacted all 7 recruits' personal names across every file, tabulated all `41` unredacted hole words in `slips.tsv`, and re-ran `decode.py --check`, `control.py`, and `docs/_replay.py --check`.
