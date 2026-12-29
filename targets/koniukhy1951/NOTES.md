# Novyi Yarychiv OUN Youth-Recruit Roll Seized in the Koniukhy Tract (September 1951)

- **Archive / Shelfmark:** Sectoral State Archive of the Security Service of Ukraine (HDA SBU), Kyiv, f. 13, spr. 372, t. 26, ff. 154–156 (`hdasbu-13-0-372-26-027.pdf`)
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [22227](https://avr.org.ua/viewDoc/22227) (3 handwritten pages, open public viewer; SHA-256 `99725af566067128f369bff83337375f72ecc7dd013dcd99bc2f20097fd5b45e`)
- **Companion archival folios in the same file:**
  - f. 153 (`avr.org.ua` record [22226](https://avr.org.ua/viewDoc/22226), SHA-256 `0433c81543bf609df371949271d7402b7238fec1dc6bc315bee54b21220849b2`): MGB archival cover note recording the 7 September 1951 seizure and naming the key brochure (*Чорноморець — «Збірка поезій»*).
  - ff. 157–158 (`avr.org.ua` record [22228](https://avr.org.ua/viewDoc/22228), SHA-256 `34f01e22d9aafebb9948079354b27b7cfd008665d7da7cfc296c584c96c69132`): Period MGB Russian translation/decipherment of all seven Novyi Yarychiv raion entries signed by Sr. Lt. Malanchuk on 12 September 1951 (certified April 1958 by Sr. Lt. Baturin).
- **Date:** 1951 (seized 7 September 1951; MGB translation dated 12 September 1951)
- **Plaintext language:** Ukrainian (Galician dialect)
- **Prior decipherment (not a first break):** MGB Sr. Lt. Malanchuk deciphered and translated these seven profiles into Russian on 12 September 1951 (`22228`, ff. 157–158) using the captured key booklet *Чорноморець — «Збірка поезій»*. Our contribution is: (1) identifying and transcribing the untitled 3-page handwritten ciphertext (`22227`, catalogued on `avr.org.ua` only as *"Без назви. Документ із зображенням цифрових кодів"*), (2) rebuilding the 92-sign homophonic fraction key table (`key.tsv`), the exact `+748` numerical disguise, and partial verse fragments of the lost key booklet, and (3) recovering the original Ukrainian wording—including passages left blank, omitted, or altered in Malanchuk's 1951 Russian translation.

---

## How the cipher works

Every letter (and two punctuation marks encoded by three signs: `1/9` and `3/9 = '.'`, `5/25 = ':'`) is written as a handwritten vertical fraction **`line / column`**, pointing to the occurrence of that character on a chosen page of the OUN underground poetry brochure ***Чорноморець — «Збірка поезій»*** (named on f. 153, `avr.org.ua/viewDoc/22226`). Common Ukrainian letters are drawn homophonically from lines 1–6 (up to 6 homophones for `в` and `к`, 5 for `о` and `р`), while rarer letters come from deeper lines (`9/32 = ь`, `11/9 = є`, `12/1 = б`, `13/30 = ф`, `15/11 = ж`, `16/13 = щ`, `23/1 = ж`, `23/9 = ю`, `24/9 = ю`). Word spaces are mostly kept, though several short phrases run together.

All numerals in the text (birth years, school grades, and numeric recognition pairs) are enciphered separately by **adding the fixed constant `748`** (`748` is even pencilled by the 1951 MGB analyst underneath `2679` on f. 154 and `2680` on f. 155). Subtracting `748` recovers every single number (`17 / 17` exact).

### Worked line (`F154_E4_L7`, Entry 4 recognition pair; plus `F154_E4_L2` birth year)

- Ciphertext (`F154_E4_L7`): `6/16  2/7  9/9 ,  6/16  2/41  9/9`
  - `6/16` → **`ч`** (line 6, col. 16)
  - `2/7` → **`и`** (line 2, col. 7)
  - `9/9` → **`й`** (line 9, col. 9)
  - `,` → clear comma
  - `6/16` → **`ч`**
  - `2/41` → **`у`** (line 2, col. 41)
  - `9/9` → **`й`**
  - Result: **`Чий, Чуй`** (matching `22228` Entry 4: `"Чий — Чуй"`).
- Shifted numerals: `2678 - 748 = 1930` (birth year of Vasyl Matviiv, `F154_E4_L2`); `752 - 748 = 4` (4 grades of elementary school, `F154_E4_L4`); `763 - 748 = 15` and `799 - 748 = 51` (Entry 5 password `15 - 51`, `F154_E5_L9`).

---

## What was happening

According to the MGB archival cover note (`avr.org.ua/viewDoc/22226`, f. 153), on **7 September 1951** Soviet security forces discovered a bunker of the **Zhovkva nadraion OUN leadership** (*Жолківський надрайонний провід ОУН*) in the **"Koniukhy" forest tract** (*урочище Конюхи*, Novyi Yarychiv raion, Lviv oblast). Inside they seized enciphered lists of **59 young recruits** (*"юнаків"*) secretly recruited into the OUN across seven raions north and east of Lviv (Novyi Yarychiv 7, Velyki Mosty 4, Kulykiv 16, Zhovkva 12, Rava-Ruska 4, Briukhovychi 10, Maheriv 6), together with their cipher key, the underground OUN poetry pamphlet *Чорноморець — «Збірка поезій»*.

Folios 154–156 (`avr.org.ua/viewDoc/22227`) preserve the **Novyi Yarychiv raion roll of all seven recruits**, bound out of sequence in the dossier: f. 156 holds Entries 1–3 (`Osyp Vytynskyi`, `Yaroslav Lys`, `Mykolai Berko`), f. 154 holds Entries 4–5 (`Vasyl Matviiv`, `Ivan Voznyi`), and f. 155 holds Entries 6–7 (`Roman Ivanukh`, `Teofil Matsybora`). Each profile records the recruit's full name, father's name, underground pseudonym, birth year, native village (and resettlement status for displaced youths from Drohoiv, Peremyshl county), education, occupation, and a two-part verbal recognition password (*кличка*) plus short challenge-response pair for underground couriers.

### What the cipher original adds beyond the 1951 MGB Russian translation (`22228`)

| Entry | `22228` (Malanchuk, 12 Sep 1951 Russian translation) | `22227` (Decoded Ukrainian cipher original) |
|---|---|---|
| **1 (`F156_E1`)** | `Играете ли Вы в футбол? — Играю только в волейбол` | Preserves Galician sports terminology: `чи ви граєте копаний мяч — граю лише відбиванки`. |
| **2 (`F156_E2`)** | `1931`, `7 кл.`, `"Могу продать _______"` (blank left untranslated) | Reads `2680 - 748 = 1932`, `753 - 748 = 5 кл. н ш`, `голубів л[и]стоношів` ("carrier pigeons"), and reply `можу продати л[и]ш[е] шекій` — two ink slips in `лтшв` (`лише`) plus the Polish/Galician pigeon-fanciers' term *шекій* (*szeki* / German *Schecke*, piebald pigeons), explaining why Malanchuk left a blank. |
| **3 (`F156_E3`)** | `1933` | Reads `2680 - 748 = 1932`. |
| **4 (`F154_E4`)** | `рабочий, каменщик (муляр)` (stonemason) | Explicitly reads `столяр` (carpenter) and `осібник` (independent farmer). |
| **5 (`F154_E5`)** | `Конституцию СССР` | Encodes `конститусію` using `1/1 = с` for `ц` (no `ц` coordinate in key lines 1–6). |
| **6 (`F155_E6`)** | `с. Белка`, `ученик 10 кл.`, `"Имеете ли Вы шубу? — Имею только шинель"` | Preserves the Ukrainian original `к[о]жух` (sheepskin coat, single inversion slip `2/3` for `3/2`, rendered generically as Russian `шубу`), full village name `Білка Верхня`, `10 класу с ш`, and `маю шинель` (without `только`). |
| **7 (`F155_E7`)** | `1929`, `с. Ярычив`, education omitted, `"Без пароля. В 1950 г. взят в Советскую Армию?"` | Reads `2678 - 748 = 1930`, `с. Яричів Старий`, `освіта 7 кл. н ш`, `забрали в армію`, plus the 1951 scribe's clear Ukrainian erratum note at the bottom of f. 155: *"трету букву в прізв[и]щ[...] читати ц"* ("read the third letter in the surname as `ц`", correcting his `1/1 = с` substitution in `Ма[ци...]ра`). |

---

## Reconstructed Key-Booklet Coordinate Grid (*Чорноморець — «Збірка поезій»*)

Placing the 92 valued `(line, col)` signs back onto their page coordinates recovers unmistakable consecutive Ukrainian text from the lost key booklet, providing independent structural verification of the key table:

```text
L01 (1..38): ста..т.. . г.лкв.ч..х....ї........к....з   (1/9 = '.')
L02 (1..41): дан..миверхо...ї....у...і....є..ш.....ш.у  (c06-12: 'миверхо' — 7 consecutive signs!)
L03 (1..39): пор.дком . в......................к.....к  (c01-09: 'пор[я]дком.' — 8 of 9 consecutive!)
L04 (1..39): ста..яив.вер........лу..т.....ї.......ю
L05 (1..46): вер.о.н......у......л..і:......п..з..........ч  (5/25 = ':')
L06 (1..46): р...у.и........ч..п..к.......................ч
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

In particular, `L02 c06–12` (`2/6=м, 2/7=и, 2/8=в, 2/9=е, 2/10=р, 2/11=х, 2/12=о` → **`ми верхо`**) and `L03 c01–09` (`3/1=п, 3/2=о, 3/3=р, 3/5=д, 3/6=к, 3/7=о, 3/8=м, 3/9=.` → **`пор[я]дком.`**) confirm the recovered values directly from the underlying verse text.

---

## Transcription doubts

All three pages were transcribed from 280-DPI grayscale renders and verified on zoomed crops (`<=168 KB` JPEGs) before building the final key table. Six unvalued open singletons (affecting 5 words) are left as `?` in `key.tsv` and `[...]` in `reading.md`:

- `2/23` and `2/44` (`F154_E5_L7`): final two tokens of `СС[...]` (corresponding to `СССР` in `22228`; cramped ink at right margin, occur once each); read: open `[...]`; checked: image, decode.
- `12/45` (`F155_E6_L2`): fourth token of `п[о]в[...]т` (`повіт`; cramped/overwritten numerator `12` vs `2` and denominator `45` vs `25`, occurs once); read: open `[...]`; checked: image, decode.
- `23/12` (`F155_E7_L1`): fifth token of `Ма[ци...]ра` (`Мацибора`; cramped 7-token rendering of an 8-letter surname where the scribe omitted `о` and used `1/1 = с` for `ц`, occurs once); read: open `[...]`; checked: image, decode.
- `4/49` (`F155_E7_NOTE`): final token of `прізв[и]щ[...]` in the scribe's bottom erratum note (occurs once, ambiguous case ending `-у`/`-і`/`-е`); read: open `[...]`; checked: image, decode.
- `6/14` (`F156_E3_L7`): penultimate token of the line before `1/3 = а` (`[...]а шофера` = `на шофера`; occurs once); read: open `[...]`; checked: image, decode.

## Verified 1951 Scribe Slips

Every deviation between `decryption.txt` and `reading.md` was re-checked on zoomed crops and confirmed to be written in ink on the 1951 manuscript: `2/3` (`н`) inverted for `3/2` (`о`) in `псевд[о]` (`F154_E4_L1`) and `к[о]жух` (`F155_E6_L5`); `1/10` (`г`) for `х`/`в` in `Су[х]оріча` (`F154_E4_L2`) and `Ль[вів]ска` (`F154_E5_L4`, also omitting `ів`); omitted `о` in `першог[о]` (`F154_E5_L5`); `1/1` (`с`) intentionally substituted for `ц` in `конститу[ц]ію` (`F154_E5_L7`) and `Ма[ци...]ра` (`F155_E7_L1`); `4/10` (`в`) for `р` in `УСС[Р]` (`F154_E5_L8`); `2/2` (`а`) for `о`/`и` in `псевд[о]` (`F155_E6_L1`, `F156_E2_L1`), `прізв[и]щ[...]` (`F155_E7_NOTE`), `кл[и]чка:` (`F156_E2_L5`), `л[и]стоношів` (`F156_E2_L6`); `4/3` (`а`) for `о` in `п[о]в[...]т` (`F155_E6_L2`) and `Те[о]філь` (`F155_E7_L1`); `4/2` (`т`) and `1/14` (`в`) in `л[и]ш[е]` (`F156_E2_L6`); `1/1` (`с`) for `і` in `осьв[і]та` (`F156_E3_L5`); and `1/3` (`а`) for `о` in `д[о]вчились` (`F156_E3_L7`).

---

## Verification

- **Mechanical reproduction (`python3 decode.py --check`):** exits 0 (`decryption.txt` matches `transcription.txt` + `key.tsv` + `-748` verbatim across all `1,044` fraction tokens and `17` shifted numerals).
- **Key coverage:** `92 / 98` distinct fraction signs valued covering **`1,038 / 1,044` tokens (`99.43%`)**; **`71` repeat-confirmed signs (`>= 2` occurrences)** alone cover **`1,017 / 1,044` tokens (`97.41%`)**; `21` singletons supported by Ukrainian context and `22228`; `6` singletons left honestly open (`?`).
- **Key replay (`docs/_replay.py koniukhy1951 --check`):** exits 0 (`reproduces (every difference marked)`):
  - Non-open-code fraction words: **`188 / 206` exact (`91.3%`)**, `18` bracket-marked 1951 ink slips, **`0` silent**, **`0` dropped**, **`0.0%` unmarked**.
  - Including all `5` open-sign words (`210` fraction words total, where `replay.json` classifies `Ма[ци...]ра` as `marked` because the bracket combines slip `ци` with open `23/12`, leaving `4` pure `no-value` words): `188 / 210` exact (`89.5%`), `205 / 210` read incl. marked slips (`97.6%`). Including the `17 / 17` exact shifted numerals (`227` cipher words/numerals total): **`205 / 227` exact (`90.3%`)**, **`222 / 227` read incl. marked slips (`97.8%`, `5` open-sign holes)**.
  - Letter units (`replay.json`): **`1,013 / 1,032` exact (`98.2%`)**, `19` marked, `6` open (`no-value`), `0` silent, `0` dropped, `0.0%` unmarked.
- **Statistical null controls (`python3 control.py`):** 5,000 random homophonic value-multiset permutations per test scored on a strictly disjoint Ukrainian character bigram LM trained on external 1945–1949 UPA/OUN clear Ukrainian prose (`6,358` words, `40,391` letters, zero overlap with `22227`):
  - `all_valued` (`89` letter signs, `1,002` bigram-eligible tokens): `true = -2.8571`, `null = -4.3389 ± 0.1439`, **`z = 10.29`**, `p = 0.000200`, `0/5,000`.
  - `repeat_only_ge2` (`68` letter signs, `968` tokens): `true = -2.8342`, `null = -4.2614 ± 0.1422`, **`z = 10.03`**, `p = 0.000200`, `0/5,000`.
  - `repeat_only_ge3` (`59` letter signs, `945` tokens): `true = -2.8159`, `null = -4.2309 ± 0.1428`, **`z = 9.91`**, `p = 0.000200`, `0/5,000`.
  - `split_f154_155_to_f156` (`51` shared signs from ff. 154–155 scored strictly on f. 156, `449` tokens): `true = -2.7879`, `null = -4.1751 ± 0.1590`, **`z = 8.73`**, `p = 0.000200`, `0/5,000`.
  - `split_f156_to_f154_155` (`51` shared signs from f. 156 scored strictly on ff. 154–155, `450` tokens): `true = -2.8093`, `null = -4.1745 ± 0.1594`, **`z = 8.56`**, `p = 0.000200`, `0/5,000`.
  - `num_offset_748`: `17 / 17` exact (`7` birth years in `1930..1932`, `6` school grades in `4..10`, `4` password numerals `15-51` and `7-70`).

---

## Remaining gaps

- **6 unvalued singleton fraction signs (`2/23`, `2/44`, `12/45`, `23/12`, `4/49`, `6/14`; `6 / 1,044 = 0.57%` of fraction tokens, affecting 5 words)** (`blocker: no-key-material`): Each occurs only once in the three surviving pages, in cramped or slip-affected ink. Settling their exact coordinates requires locating a surviving copy of the underground OUN poetry brochure *Чорноморець — «Збірка поезій»* (named in `avr.org.ua/viewDoc/22226`) or additional enciphered raion rolls from the same 7 September 1951 Koniukhy seizure.
- **18 bracket-marked 1951 scribe slips (`19` letter units)** (`blocker: needs-physical-access`): Verified directly on 280-DPI zoomed crops to be slips made by the 1951 cipher scribe himself (such as `1/1 = с` for `ц` and `2/3` inverted for `3/2`), not transcription errors; they cannot be removed without altering the original ink.
