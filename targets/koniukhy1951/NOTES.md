# Novyi Yarychiv OUN Youth-Recruit Roll Seized in the Koniukhy Tract (September 1951)

- **Status:** read in part (`174 / 217 = 80.2%` strict lexical cipher words+numerals exact with `43` holes tabulated in `slips.tsv`; `157 / 200 = 78.5%` fraction words alone excluding `17` exact `-748` numerals; `1,021 / 1,044 = 97.80%` fraction tokens valued; `0.0%` unmarked replay differences)
- **Archive / Shelfmark:** Sectoral State Archive of the Security Service of Ukraine (HDA SBU), Kyiv, f. 13, spr. 372, t. 26, ff. 154–156 (`hdasbu-13-0-372-26-027.pdf`)
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [22227](https://avr.org.ua/viewDoc/22227) (3 handwritten pages, open public viewer; SHA-256 `99725af566067128f369bff83337375f72ecc7dd013dcd99bc2f20097fd5b45e`)
- **Companion archival folios in the same file:**
  - f. 153 (`avr.org.ua` record [22226](https://avr.org.ua/viewDoc/22226), SHA-256 `0433c81543bf609df371949271d7402b7238fec1dc6bc315bee54b21220849b2`): MGB archival cover note recording the 7 September 1951 seizure and naming the key brochure (*Чорноморець — «Збірка поезій»*).
  - ff. 157–158 (`avr.org.ua` record [22228](https://avr.org.ua/viewDoc/22228), SHA-256 `34f01e22d9aafebb9948079354b27b7cfd008665d7da7cfc296c584c96c69132`): Period MGB Russian translation/decipherment of all seven Novyi Yarychiv raion entries signed by Sr. Lt. Malanchuk on 12 September 1951 (certified April 1958 by Sr. Lt. Baturin).
- **Date:** 1951 (seized 7 September 1951; MGB translation dated 12 September 1951)
- **Plaintext language:** Ukrainian (Galician dialect)
- **Prior decipherment (not a first break):** MGB Sr. Lt. Malanchuk deciphered and translated these seven profiles into Russian on 12 September 1951 (`22228`, ff. 157–158) using the captured key booklet *Чорноморець — «Збірка поезій»*. Our contribution is: (1) identifying and transcribing verbatim the untitled 3-page handwritten ciphertext (`22227`, catalogued on `avr.org.ua` only as *"Без назви. Документ із зображенням цифрових кодів"*), (2) rebuilding `93` homophonic fraction signs (`key.tsv`), the exact `+748` numerical disguise, and partial verse fragments of the lost key booklet, and (3) recovering the original Ukrainian wording—including passages left blank, omitted, or altered in Malanchuk's 1951 Russian translation—while keeping every 1951 ink slip and unvalued sign explicitly marked as a hole.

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
  - `2/21` → **`у`** (line 2, col. 21; repeat-confirmed 21 times across the three pages)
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
| **1 (`F156_E1`)** | `Играете ли Вы в футбол? — Играю только в волейбол` | Preserves Galician sports terminology: `чи ви грає[...]е копаний мяч — граю лише відбиванки`. |
| **2 (`F156_E2`)** | `1931`, `7 кл.`, `"Могу продать _______"` (blank left untranslated) | Reads `2680 - 748 = 1932`, `753 - 748 = 5 кл. н ш`, `голуб[...]в л[и]стоношів` ("carrier pigeons"), and reply `[м]ожу продати л[и]ш[е] шекій` — ink slips in `вожу` and `лтшв` (`лише`) plus the Polish/Galician pigeon-fanciers' term *шекій* (*szeki* / German *Schecke*, piebald pigeons), explaining why Malanchuk left a blank. |
| **3 (`F156_E3`)** | `1933` | Reads `2680 - 748 = 1932`. |
| **4 (`F154_E4`)** | `рабочий, каменщик (муляр)` (stonemason) | Explicitly reads `столяр` (carpenter) and `осібн[и]к` (independent farmer). |
| **5 (`F154_E5`)** | `Конституцию СССР` | Encodes `конститусію` using `1/1 = с` for `ц` (no `ц` coordinate in key lines 1–6). |
| **6 (`F155_E6`)** | `с. Белка`, `ученик 10 кл.`, `"Имеете ли Вы шубу? — Имею только шинель"` | Preserves the Ukrainian original `к[о]жух` (sheepskin coat, single inversion slip `2/3` for `3/2`, rendered generically as Russian `шубу`), full village name `Білка Верхня`, `10 класу с ш`, and `маю шинель` (without `только`). |
| **7 (`F155_E7`)** | `1929`, `с. Ярычив`, education omitted, `"Без пароля. В 1950 г. взят в Советскую Армию?"` | Reads `2678 - 748 = 1930`, `с. Яричів Старий`, `освіта 7 кл. н ш`, `забрали в армію`, plus the 1951 scribe's clear Ukrainian erratum note at the bottom of f. 155: *"трету букву в прізвищ[...] читати ц"* ("read the third letter in the surname as `ц`", correcting his `1/1 = с` substitution in `Ма[ци...]ра`). |

---

## Reconstructed Key-Booklet Coordinate Grid (*Чорноморець — «Збірка поезій»*)

Placing the `93` valued `(line, col)` signs back onto their page coordinates recovers four consecutive multi-letter runs of Ukrainian text from the lost key booklet, providing independent structural verification of the key table:

```text
L01 (1..38): ста..т.. . голкв.ч..х....ї........к....з   (c10-14: 'голкв', 1/9 = '.', 1/11 = 'о' x3)
L02 (1..41): дан..миверхо...ї....у...і....є..ш.....ш    (c06-12: 'миверхо' — 7 consecutive signs!)
L03 (1..39): пор.дком . в......................к.....к  (c01-09: 'пор[я]дком.' — 8 of 9 consecutive!)
L04 (1..39): ста..яив.вер........лу..т.....ї.......ю    (c06-12: 'яив.вер' — 7 consecutive incl. 4/9 = '.' x2!)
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

In particular, `L01 c10–14` (**`голкв`**), `L02 c06–12` (**`миверхо`**), `L03 c01–09` (**`пор[я]дком.`**), and `L04 c06–12` (**`яив.вер`**) confirm the recovered coordinates directly from the underlying verse text.

---

## Transcription doubts

All three pages (`ff. 154–156`) were re-audited sign by sign on zoomed grayscale crops to ensure `transcription.txt` reproduces the exact ink digits without smoothing clerk slips (including confirming `7/4 = п` [2×] and `2/6 = м` in `Перемишль` on `F156_E3_L3`, `12/4` in `о[...]л.` on `F156_E3_L5`, `1/29` in `район[...]` on `F156_E3_L4`, `2/7 = и` in `прізвищ[...]` on `F155_E7_NOTE`, `2/3` on `F155_E6_L1`, `4/3` on `F155_E6_L2` and `F156_E2_L7`, `2/21` on `F154_E4_L7`, `1/11 = о` three times on `f. 156`, and `4/9 = .` twice on `f. 154` and `f. 156`). Twenty-two unvalued open signs (`23` tokens affecting `21` words) are left strictly as `?` in `key.tsv` and `[...]` in `reading.md`:

- `4/16` (`F154_E4_L4`, `ос[...]іта`): clear `4/16` in ink (likely clerk slip for `4/10 = в`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `3/12` (`F154_E4_L5`, `колг[...]спі`): clear `3/12` in ink immediately after `1/12 1/10` (likely slip for `3/2 = о`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `4/19` (`F154_E5_L5`, `лісоте[...]нічно-`): clear `4/19` in ink (likely slip for `1/19 = х`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `2/23` and `2/44` (`F154_E5_L7`, `СС[...]`): final two tokens at right margin (corresponding to `СССР` in `22228`, occur once each); read: open `[...]`; checked: zoomed image crop, decode.
- `12/45` (`F155_E6_L2`, `п[о]в[...]т`): cramped/overwritten fourth token (`12/45` vs `2/45` vs `2/25`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `23/12` (`F155_E7_L1`, `Ма[ци...]ра`): fifth token of cramped 7-token rendering of `Мацибора` (occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `4/29` (`F155_E7_NOTE`, `прізвищ[...]`): clear cursive `2` in `29` (corrected from `4/49`; ambiguous case ending `-у`/`-і`/`-е`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `8/2` (`F156_E1_L5`, `грає[...]е`): clear figure-8 numerator `8/2` in ink (expected `т`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `8/46` and `1/25` (`F156_E2_L5`, `кл[и][...]ка[...]`): closed-loop `8/46` (for `6/46 = ч`) and clear `1/25` (for `5/25 = :`), occur once each; read: open `[...]`; checked: zoomed image crop, decode.
- `2/5` (`F156_E2_L5`, `голуб[...]в`): clear single-digit denominator `2/5` (likely omitted `2` from `2/25 = і`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `4/33` (`F156_E2_L7`, `са[...]`): open-top `4/33` across horizontal fold (likely slip for `1/33 = к`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `6/3` (`F156_E3_L2`, `ур[о]д[...].`): clear `3/5 6/3` in ink (transposed/garbled `од`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `12/33` (`F156_E3_L3`, `Біл[...]а`): clear `12/33` in ink (blending `12/18` and `1/33` for `к`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `1/29` (`F156_E3_L4`, `район[...]`): clear `1/29` in ink (expected `у`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `5/20` (`F156_E3_L4`, `Новояричівс[...]ог[о]`): clear `5/20` in ink (expected `к`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `12/4` (`F156_E3_L5`, `о[...]л.`): clear `12/4` in ink (clerk slip for `12/1 = б`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `7/10` (`F156_E3_L7`, `д[о][...]чились`): European crossed `7/10` in ink (likely slip for `4/10 = в`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `6/14` (`F156_E3_L7`, `[...]а`): clear `6/14` before `1/3 = а` (expected `н` in `на`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.
- `6/4` (`F156_E3_L8`, `[...]а` and `в[...]ився`): clear `6/4` twice on line 8 for two different expected letters (`н` and `ч`), proving a clerk slip; read: open `[...]`; checked: zoomed image crop, decode.
- `2/4` (`F156_E3_L8`, `[...]е`): clear `2/4` before `2/9 = е` (slip for `2/3 = н`, occurs once); read: open `[...]`; checked: zoomed image crop, decode.

## Verified 1951 Scribe Slips

All `43` hole words across the three pages (`22` valued clerk slips, `15` open-sign words, and `6` words containing both) are listed one per row in **`slips.tsv`** with exact ink tokens and mechanical key output. Frequent slip patterns by the 1951 scribe include writing `1/10` (`г`) for `4/10` (`в`) (five times in Entry 5), inverting `2/3` (`н`) for `3/2` (`о`) (five times across Entries 4, 6, 3), writing `1/6` (`т`) for `и`/`я`/`м` (three times), substituting `1/1` (`с`) for `ц` (explicitly documented by the scribe's own erratum note at the bottom of f. 155), and substituting `2/2` (`а`) for `и`. Because the key was rebuilt from this document without the surviving key booklet, every word containing any slip or open sign is counted strictly as a hole (`174 / 217 = 80.2%` exact).

---

## Verification

- **Mechanical reproduction (`python3 decode.py --check`):** exits 0 (`decryption.txt` matches `transcription.txt` + `key.tsv` + `-748` verbatim across all `1,044` fraction tokens and `17` shifted numerals).
- **Key coverage:** `93 / 115` distinct fraction signs valued covering **`1,021 / 1,044` tokens (`97.80%`)**; **`74` repeat-confirmed signs (`>= 2` occurrences)** alone cover **`1,002 / 1,044` tokens (`95.98%`)**; `19` context/gloss singletons (`1.82%`); `22` open signs covering `23` tokens (`2.20%`) left unvalued (`?`).
- **Strict word-level count (every slip or open-sign word counted as a hole):**
  - Joined lexical cipher words + `17` exact `-748` shifted numerals (`217` total, joining the 5 line-wrapped words `Микл-ашів`, `Но[в]оя-ричі[в]ско-го`, `лісоте[...]нічно-го`, `м-аєте`, `Львівс-ка`): **`174 / 217` exact (`80.2%`)**, **`43` holes** (`slips.tsv`).
  - Fraction words alone (excluding the `17` shifted numerals): **`157 / 200` exact (`78.5%`)**, `43` holes.
  - Per-line whitespace tokens inside `⟦...⟧` before joining the 5 line-wrapped words: **`179 / 222` exact (`80.6%`)**, `43` holes (`162 / 205 = 79.0%` excl. numerals).
- **Key replay (`docs/_replay.py koniukhy1951 --check`):** exits 0 (`reproduces (every difference marked)`):
  - Letter units (`replay.json`): **`987 / 1,016` exact (`97.1%`; `97.2%` with `i/y`)**, `28` marked, `23` open (`no-value`), **`0` silent**, **`0` dropped**, **`0.0%` unmarked**.
  - Replay word units (where `[...]` splits open-sign words inside `_replay.py`): `189 / 217` exact (`87.1%`), `1` `i/y` (`Льв[і]вска`), `27` marked, `21` `no-value`, `0` silent, `0` dropped, `0.0%` unmarked.
- **Statistical null controls (`python3 control.py`):** 5,000 random homophonic value-multiset permutations per test scored on a strictly disjoint Ukrainian character bigram LM trained on external 1945–1949 UPA/OUN clear Ukrainian prose (`6,358` words, `40,391` letters, zero overlap with `22227`):
  - `all_valued` (`89` letter signs, `981` bigram-eligible tokens): `true = -2.8780`, `null = -4.3229 ± 0.1370`, **`z = 10.55`**, `p = 0.000200`, `0/5,000`.
  - `repeat_only_ge2` (`70` letter signs, `951` tokens): `true = -2.8586`, `null = -4.2393 ± 0.1365`, **`z = 10.11`**, `p = 0.000200`, `0/5,000`.
  - `repeat_only_ge3` (`61` letter signs, `928` tokens): `true = -2.8408`, `null = -4.1921 ± 0.1351`, **`z = 10.00`**, `p = 0.000200`, `0/5,000`.
  - `split_f154_155_to_f156` (`51` shared signs from ff. 154–155 scored strictly on f. 156, `427` tokens): `true = -2.8042`, `null = -4.1757 ± 0.1577`, **`z = 8.70`**, `p = 0.000200`, `0/5,000`.
  - `split_f156_to_f154_155` (`51` shared signs from f. 156 scored strictly on ff. 154–155, `450` tokens): `true = -2.8529`, `null = -4.1743 ± 0.1506`, **`z = 8.78`**, `p = 0.000200`, `0/5,000`.
  - `num_offset_748`: `17 / 17` exact (`7` birth years in `1930..1932`, `6` school grades in `4..10`, `4` password numerals `15-51` and `7-70`).

---

## Remaining gaps

- **22 unvalued open fraction signs (`23 / 1,044 = 2.20%` of fraction tokens, affecting 21 words listed in `slips.tsv`)** — blocker: no-key-material; each occurs once (or conflicts across two letters, `6/4` on `F156_E3_L8`), and settling whether any is a rare key coordinate vs. a 1951 clerk slip requires a surviving copy of the underground OUN poetry brochure *Чорноморець — «Збірка поезій»* (named in `avr.org.ua/viewDoc/22226`) or additional enciphered raion rolls from the same 7 September 1951 Koniukhy seizure.
- **22 additional words containing 1951 clerk slips on valued signs (`43` hole words total in `slips.tsv`)** — blocker: no-key-material; verified verbatim on zoomed grayscale crops of the unique surviving manuscript witness (`avr.org.ua/viewDoc/22227`), and without a surviving key sheet or second enciphered copy of the Novyi Yarychiv roll, every corrected slip remains a hole under the strict rebuilt-key counting rule.

## Escalation

- [x] siblings: opened adjacent archival records in HDA SBU f. 13, spr. 372, t. 26 (`avr.org.ua` 22224–22230), locating the seizure cover note f. 153 (`22226`) and period MGB translation ff. 157–158 (`22228`); no other enciphered raion rolls or key-booklet scans are digitized in the series.
- [x] clear-pages: checked adjacent folios (`22226` f. 153 and `22228` ff. 157–158) and the 1951 scribe's own clear-text Ukrainian erratum note at the bottom of f. 155; used `22228` to verify names, dates, and glosses.
- [x] known-keys: checked other digitized OUN/UPA fraction ciphers in `avr.org.ua` (including `ivan1946` and nearby HDA SBU f. 13 folders); each uses a distinct key brochure and none reproduces *Чорноморець — «Збірка поезій»*.
- [x] print: searched archival catalogues and online Ukrainian liberation-movement editions (`avr.org.ua`) for the underground poetry brochure *Чорноморець — «Збірка поезій»*; no digitized copy of the booklet was found.
- [x] key-rebuild: aligned all 7 entries against `22228`, extended the key to `93 / 115` signs (`74` repeat-confirmed covering `95.98%` of tokens, including `1/11 = о` [3×], `4/9 = .` [2×], and `7/4 = п` [2×]), reconstructed four consecutive key-page runs (`голкв`, `миверхо`, `пор[я]дком.`, `яив.вер`), and verified via 5,000-trial disjoint bigram and cross-folio controls (`z = 8.70–10.55`, `0/5,000`).
- [x] retry: re-audited every single fraction token across all three pages (`ff. 154–156`) on zoomed grayscale crops (including shadow-normalized checks of f. 155 Entry 6, f. 155 note, and f. 156 Entries 2–3), retried every open sign and slip against the extended key, tabulated all `43` hole words in `slips.tsv`, and re-ran `decode.py --check`, `control.py`, and `docs/_replay.py --check`.
