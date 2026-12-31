# Six Soviet telegrams in the cipher ZARNICA, May and June 1920

Status: in progress. Read in part: 471 of 630 cipher words (74.8%) stand whole in the figures as received, in six telegrams with one key.

The Polish Cipher Bureau read these telegrams in 1920 and found the key; what is added is the cipher sheets, the parts its text leaves out or got wrong, and the added key values.

| Telegram | Date (1920) | Files | Words as received | Share | State |
|---|---|---|---:|---:|---|
| no. 3101 (catalogue 9582) | 3 May | this folder | 56 of 79 | 70.9% | read in part |
| `no1` (no. 72/a) | May | `texts/no1` | 40 of 55 | 72.7% | read in part |
| `no2` (no. 71/a) | 22 May | `texts/no2` | 20 of 25 | 80.0% | read in part |
| `no4` (no. 462 / 3462) | 27-28 June | `texts/no4` | 115 of 146 | 78.8% | read in part |
| `no7` (no. 1889 ch/22453) | 24 June | `texts/no7` | 23 of 24 | 95.8% | read |
| `no9` (no. 283/s) | 29 May | `texts/no9` | 217 of 301 | 72.1% | read in part |
| **Total** | | | **471 of 630** | **74.8%** | |

`python3 replay.py --check` checks all six; `python3 controls.py --check` runs 200 shuffled keys against each of the five in `texts/`. `decode.py` applies the key to no. 3101 alone.

## Telegram no. 3101 (catalogue 9582)

### The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.653, part 4, [PDF pp. 37-39](https://web.archive.org/web/20200703192750id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_4.pdf#page=37). Catalogue 9582.
Three sheets of teleprinter strips, sent on from Zhytomyr to Lt Kowalewski in Warsaw. The heading in clear names the
addressees; the end in clear gives the date, no. 3101 and "redeus" (Stanislav Redens).

- `transcription.txt`: 158 groups of five digits, three of them broken. The letter r between groups is a separator.
- `typed_text.txt`: the Bureau's typed Russian text, "Zarnica No 8", Warsaw, 9 August 1920, I.301.8.649, part 6, [PDF p. 63](https://web.archive.org/web/20200703172739id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_649_6.pdf#page=63).

### Reading

`reading.tsv` has the 79 words with their pairs as received; `reading.md` and `translation.md` give the sentences.

| Count | Words |
|---|---|
| As received, values from the interlinear or from other telegrams (the count used here) | 56 of 79 (70.9%) |
| As received, values from the interlinear only (the count before issue #5488) | 52 of 79 (65.8%) |
| Holes: a damaged group or word space, one of the two values set from the typed text, or lost letters | 23 |

The four added words are НАЧАЛЬНИК (twice), БЕРЕГОВЫХ and ЧАСА.

The contributor compares 76 words: 55 as received, 62 with the five values, 76 after ten repaired groups. The review ran
the contributor's script and got the same figures. The three words of difference from 55 are ТРИ, sent twice as РИ, and ПРИКАЗ(Ы), whose last digit is lost: holes here.

Ten groups are repaired in the reading: 51197 as 52197, 11861 as 11961, 74156 as 84156, 12763 as 12783, 85963 as 85973,
73195 as 73185, 75743 as 85773, 62611 as 52611, 75854 as 31854, 798.. as 70098. Group 23098 was sent twice running. In a
separate check from the same transcription, a second AI reader of the contributor's made the first eight and not the last two.

### What the telegram says

The chief of staff of a division and head of the garrison, Fiyalkovsky, ordered the town commandant to apologise to the
French command for a shot fired at the French warship La Scarpe; on 3 May the ship was received in port with a guard and
the anthem. The writer asks whether the head of a garrison may give such orders. The port is not named. The contributor
points to a French letter of 8 May 1920 (Documents diplomatiques français 1920, vol. I, no. 455) on La Scarpe under fire at
Ochakov; whether it is the same event is open. The review has not checked that letter.

## The five telegrams in `texts/`

Two counts stand side by side. **(a) strict:** 415 of 551 cipher words (75.3%) from the figures as received, with values from the interlinear or from another telegram; 46 and 76, which stand in one of the five only, are left out. **(b) with the text of the time:** 424 of 551 (77.0%), adding words that the interlinear or the Bureau's text of the same telegram gives where the figures do not disagree (rule of #4889). Conflicts stay open, in `conflicts.tsv`.

- **Cipher archive:** Central Military Archive, Warsaw (`CAW-WBH, Oddzial II NDWP, I.301.8.655, part 5`), [PDF pp. 16, 18-21, 23-30, 32-39](https://web.archive.org/web/20200704035623id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_5.pdf#page=23).
- **Contemporary Russian texts:** Polish Cipher Bureau file `CAW-WBH I.301.8.649, part 6`, [PDF pp. 61-62, 64, 69, 71, 72](https://web.archive.org/web/20200703172739id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_649_6.pdf#page=61), deciphered by Rupniewski and signed by Lt Jan Kowalewski in August 1920.

| Telegram | Best reception (`655/5`) | Other receptions (`655/5`) | Bureau text (`649/6`) | Cipher groups | (a) Strict | (b) With contemporary text | Conflicts (`conflicts.tsv`) |
|---|---|---|---|---:|---:|---:|---:|
| `no1` (no. 72/a) | PDF pp. 28-29 (St. 6) | PDF p. 32 (St. 23); pp. 33-34 (St. 24) | PDF p. 72 (`Sz. Nr 34160/II`) | 136 | 40 / 55 (72.7%) | 40 / 55 (72.7%) | 17 |
| `no2` (no. 71/a) | PDF p. 30 (Lwow) | PDF p. 21 (St. 10) | PDF p. 71 (`Sz. Nr 34169/II`) | 60 | 20 / 25 (80.0%) | 20 / 25 (80.0%) | 5 |
| `no4` (no. 462 / 3462) | PDF pp. 27, 35, 36, 16 (Lwow + St. 22) | PDF pp. 26, 18-20 (Torun) | PDF p. 69 (`Nr 34199`) | 398 | 115 / 146 (78.8%) | 123 / 146 (84.2%) | 26 |
| `no7` (no. 1889 ch/22453) | PDF pp. 37-38 (St. 22; verso p. 39) | none | PDF p. 64 (`Nr 34424`) | 76 | 23 / 24 (95.8%) | 23 / 24 (95.8%) | 3 |
| `no9` (no. 283/s) | PDF pp. 23-25 (Lwow) | none | PDF pp. 61-62 (`Nr 34426`) | 762 | 217 / 301 (72.1%) | 218 / 301 (72.4%) | 74 |
| **Total** | | | | **1,432** | **415 / 551 (75.3%)** | **424 / 551 (77.0%)** | **125** |

### What the cipher sheets add beyond `I.301.8.649/6`

1. **`no9` (`655/5 pp. 23-25` vs `649/6 pp. 61-62`):** PDF p. 24 is unglossed and was heavily abridged with dotted lacunae in `649/6`, and `649/6 p. 62` stops altogether at `КРЕМЕНЧУГ` (`p. 25 L17`). The cipher sheets restore:
   - the full biography of navigator Second Lieutenant `[Петр] Николаевич Владыченко` and Kharkov details of Lieutenant `[Павел] Александрович Владкес`;
   - ten unglossed closing lines on `p. 25 L17-L27` reporting an uprising-financing group travelling via Galatz-Warsaw toward Elisavetgrad-Kremenchug-Voznesensk and a 20-man landing near Odessa aiming to penetrate `[Алешки]` (`№ 283/s — предгубчека Буров`);
   - corrections to `649/6` misreadings where the cipher figures are exact: `МОСКВУ` (`649/6`: `монахов (?)`), `ОБРАТНО` (`p. 23` pencil: `кратно`), `МАТЬ ОТЦА` (`649/6`: `мать ОТХАЛЬ`), `ИМЕЮТ ДОКУМЕНТЫ` (`649/6`: `умеют довольно латынь (?)`), `КЛИМЕНКО` (`649/6`: `ВОЛИМЕНКО`), `БОГОДУХОВСКИЙ УЕЗД` (`649/6`: `БОГОДУХОВ свои уезд`), `ЯКИМОВИЧ` (`649/6`: `ЯКИМОВ`), `КОЖЕЛЯКО` (`649/6`: `КОЖЕЛЯ`), `ЦЫГАНЕНКО` (`649/6`: `ЦЫЛЬНЕР`), `ПУЧКОВ` (`649/6`: `ПУЧНОВ`), and `БРЮНЕТ ВЫСОКАГО РОСТА` (`649/6`: `собою невысокогороста`).
2. **`no7` (`655/5 pp. 37-38` vs `649/6 p. 64`):** Shows that `no7` was transmitted in mixed clear and cipher; both occurrences of the slandered official's name decode exactly from `87 52 25` to `СЕВЕЙ`, whereas `649/6 p. 64` printed `СЕВЕСА`. The final clear line on `p. 38 L10` reads literally `upraw delägoda nr 1907 =` (`649/6 p. 64`: `Управдел года №1917`); no personal identification is claimed beyond the figures and letters on the strip.
3. **`no1` (`655/5 pp. 28-29, 32, 33-34` vs `649/6 p. 72`):** All three station receptions carry the clear date `maj 1920` / `maja 1920` (`nr 72/a`), correcting the Bureau's header date `17/VII.1920` on `649/6 p. 72` by two months and placing `no1` alongside `no2` (`nr 71/a`, 22 May 1920), and supply the middle syllables of `РАЦИБ[О]РЖИНС[О]КАГО` (`649/6`: `РАЦ.......СКАГО`).
4. **`no4` (`655/5 pp. 27, 35, 36, 16` and `pp. 26, 18-20` vs `649/6 p. 69`):** Joins four separated sheets from two stations (including misfiled `p. 16`), preserves inline clear clauses (`при малейшем`, `необходимо пайки, за отсутствия средств`) omitted in `649/6 p. 69`, and confirms `БОЕВУЮ` (`единую правильно формированную боевую единицу`).

## Key (`key.tsv`: 99 of 100 cells, no value twice)

Two digits for a letter or a syllable, 85 for a space. The column `source` says where a value comes from: `interlinear` (the Bureau's pencil values on ZARNICA no. 9, I.301.8.655, part 5, [PDF p. 23](https://web.archive.org/web/20200704035623id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_5.pdf#page=23)), `other telegrams`, `one other telegram`, `typed text` (no. 3101 alone) or `open`.

Before issue #5488, `key.tsv` had 86 valued pairs: 81 from the pencil interlinear on `655/5 p. 23` (with `85 = space`) and `03, 07, 36, 71, 95`, set from the typed text of no. 3101. Two values stood twice (`07 = Ш` beside `67 = Ш`, `19 = К` beside `18 = К`). The five telegrams on `655/5` settle this:

- **Two published values corrected across telegrams:**
  - **`07 = ЛУ`** (replaces `Ш` from `no. 3101`'s `01 27 07 44` `ПРО[07]У`, a single `67->07` error): exact in `СИЛУ`, `СЛУЖИТ`, `[У]ГЛУБЛЕНИИ` (`no4`), `СЛУЖЕБНЫХ` (`no7`), `СЛУЖИЛ` (`no9`); non-fitting uses on `no7 p. 38 L06` (`08 35 58 07` `ВЫЕХА[07]` for `08 35 58 09` `ВЫЕХАТЬ` three lines earlier) and `no2 p. 21 L05` (`78 07` for `78 01` `ЗАП`) are single-digit slips (`09->07`, `01->07`).
  - **`19 = ОБ`** (replaces `К` from `p. 23 L16`'s `40 35 12 52 19` `ЧЕЛОВЕ[19]`, a single `18->19` error that the `p. 23` clerk copied into `L19` `19 69 39 79` as `кратно` for `ОБРАТНО`): exact in `ЗАВОСОБОТДЕЛА` (`no1`), `ОБ` (`no2`), `ОБОРОНЫ`, `ОБРЕЧЕНЫ`, `НЕОБХОДИМО`, `ОСОБУЮ` (`no4`), `ОБРАТНО` (`no9`), and explicitly glossed `об` in the Bureau's ink interlinear on `pp. 19, 27, 28, 30, 35`.
- **Two `no. 3101` typed-text values confirmed across telegrams:** **`03 = ЧА`** (`no1, no4, no9`, plus `p. 28` gloss `ви ча`) and **`95 = БЕ`** (`no4, no9`, plus `p. 35` gloss `ли бе`). By contrast, **`36 = БА`** and **`71 = ИИ`** do not stand in any exact word on `655/5` and keep the source `typed text` (excluded from `K_STRICT`).
- **Eleven new cross-telegram values (each in exact words on 2 to 5 telegrams and corroborated in Bureau sheet glosses):** **`13 = БУ`**, **`33 = МЫ`**, **`38 = СИ`**, **`51 = ЖИ`**, **`58 = ХА`** (also glossed `ха ть` on `p. 23 L21`), **`59 = Ь`**, **`60 = Б`**, **`61 = МИ`**, **`73 = ПА`** (also glossed `п па` on `p. 23 L15` and `б па` on `p. 28 L06`), **`86 = Ю`**, **`94 = ДУ`**.
- **Two single-telegram values (excluded from `K_STRICT` and strict count `(a)`):** **`46 = ПИ`** (`no9`: `ПО С[46]СКУ`, `ШТ[Б]СКА[46]ТАН` x2; glossed `ка пи` on `p. 25 L01`) and **`76 = Э`** (`no4`: `ПРИ [76]ТОМ` on `p. 36 L09` and `p. 19 L10`; glossed `Э то` on `p. 19 L10`, completing the 31st singleton letter of the 1918 Russian alphabet).
- **One open pair:** **`37`** (only two occurrences, both on `p. 25`: `08 35 37 35 39` `ВЫЕ[37]ЕТ` and `18 57 72 47 37 24 40 44 82 82` `КРЕМЕН[37]АЧУГГ`).

With `07 = ЛУ` and `19 = ОБ`, all 99 known cells of Zarnica are strictly bijective (zero duplicate values).

## Unread sheet: `I.301.8.655/5`, PDF p. 22

Page-by-page inspection of `I.301.8.655/5` located an uncatalogued, unglossed short Zarnica intercept on **PDF p. 22** (`Lwów, 3/V 1920`, sent `2 maja 1920 g.`, Odessa `nr 0106`, addressed in clear to Kharkov for `Rakówskij`, `Stalin`, `Mancew`, and to Moscow for `Dzerzinskij`, `Cziczerin`, `Krestinskij`, signed in clear `predgüböeka seredenskij`; no personal identification beyond the literal clear signature is claimed). No corresponding Russian text exists in `I.301.8.649/6`. Its cipher body consists of four ungrouped digit runs (`269944243059635 85179999211523 / 8532266003347 8556 85680541826685 / 43566 toöka 06140856855035 / 168508521016923812386`, 48 two-digit pairs at zero offset) damaged by dropped/inserted digits; while `68 05 41 82 66 = ДОСТИГЛИ` and `06 14 08 56 = ПЕРВЫМ` appear literally, the 48-pair slice ranks `3/201` (`2/200` shuffles beating, `controls.tsv`) and is therefore left out of `texts/` as unread.

## Transcription doubts

- `4?22` (`texts/no9/transcription.txt`, `655_5_p024 L03` group 2) - read: 4?22; checked: image, decode, transcription; enlarged scan shows an equal-ink typewriter overstrike of `2` and `7`, kept open as `?` (`БКУМЕ[4?]ТОВ`, hole).
- `6519` (`texts/no4/transcription.txt`, `655_5_p036 L06` group 4 and `655_5_p019 L08` group 2) - read: 6519; checked: image, decode, transcription; every `7` in this clerk's hand on `p. 36` carries a horizontal middle crossbar absent from the straight vertical stroke `1`, `p. 19 L08` agrees on `6519` with Bureau gloss `не об`, and `65 19 74 88 53 92` decodes to `НЕОБХОДИМО`.
- `5285` (`texts/no4/transcription.txt`, `655_5_p035 L03` group 3) - read: 5285; checked: image, decode, transcription; enlarged view inside the V-gap of the blue crayon annotation shows the curved base of `2`, matching the Bureau's ink gloss `ве —` directly below (`15 81 89 35 52` = `НИКОЛАЕВЕ`).
- `1460` (`texts/no4/transcription.txt`, `655_5_p027 L11` group 3) - read: 1460; checked: image, decode; heavily inked final `0` in `4147 2880 1460 2770 0985` (`ИНФОНРБРОВАТЬ`, already a hole from `2880`).

## Remaining gaps

- Two key values (36, 71) rest on the typed text of this telegram - blocker: no-key-material; the five other telegrams in `texts/` have no whole word with them.
- Repaired groups and broken digits - blocker: workable; the review compared sheet 2 (PDF p. 38) with the transcription: every group agrees, so the five repaired groups there are errors of the strips. Sheets 1 and 3 are not compared.
- About three groups lost to interference, and two broken pairs before ДИВИЗИИ - blocker: illegible; no second reception known.
- `Pair 37 (1 open cell of 100)` - blocker: no-key-material; attested only twice on `655/5 p. 25` (`ВЫЕ[37]ЕТ`, `КРЕМЕН[37]АЧУГГ`) with no second copy or parallel Zarnica sheet in 121 indexed CAW volumes.
- `Single-telegram pairs 46 (ПИ on no. 9) and 76 (Э on no. 4)` - blocker: no-key-material; `46` and `76` carry contemporary Bureau glosses (`p. 25 L01` `ка пи`, `p. 19 L10` `Э то`) but occur in exact words on one telegram each and are excluded from the strict cross-telegram decoder.
- `136 strict word holes across nos. 1, 2, 4, 7, 9 (gaps.tsv)` - blocker: illegible; clipped radio beginnings (`poczatek brakuje`) on nos. 1, 2, 4, 9, dotted operator lacunae, and single-copy radio transmission errors (`przeszkody`), all listed with reasons in `gaps.tsv` and `conflicts.tsv`.
- `Short unglossed Zarnica sheet CAW 655/5 PDF p. 22 (48 pairs, nr 0106, 2 May 1920)` - blocker: too-short; parity-damaged ungrouped digit runs without a Bureau text in `649/6` (`3/201` in 200-shuffle control).

## Escalation

- [x] siblings - every page of I.301.8.655/5, 654/2, 657/1 and 657/2 looked at, and 14,047 pages of 121 indexed CAW volumes searched for ZARNICA traffic: all 21 ZARNICA sheets of 655/5 found, none elsewhere in the indexed volumes. The Bureau's Zarnica nos. 3, 5, 6 and 10 (649/6 pp. 60, 65-67, 70) have no cipher sheet there.
- [x] clear-pages - the Bureau's six Russian texts in I.301.8.649/6 and every interlinear on 655/5 compared; heading and end in clear transcribed.
- [x] known-keys - the Bureau's table; the 81 entries of 655/5 p. 23 checked on the scan, 07 and 19 corrected, 03 and 95 confirmed.
- [ ] print - Google Books searched in Russian and Polish: Nowik describes the cipher, none of the telegrams found; printed Soviet collections not read page by page (`PRIOR_ART.md`).
- [x] key-rebuild - 99 of 100 cells known; 37 is open.
- [ ] retry - the damaged groups of no. 3101 on PDF pp. 37 and 39 to be looked at on the scan again. For the five others, seven sheets were read blind by a second AI model (2 of 3,012 figures differed, both settled on enlarged images).

## Credit

- **Polish Cipher Bureau, 1920:** key and decipherment of all six telegrams (I.301.8.649/6, Rupniewski and Lt Jan Kowalewski) and the interlinears on I.301.8.655/5.
- **Daniel Bourdeau and Cyphersolver:** catalogue entry 9582, and the match of its cipher, key and typed text on 23 December 2026 (`research/hunt_2026-12-23/wbh_z1`).
- **Andrew Sabo (Sydney), with Claude:** no. 3101: transcription, decode, comparison, reading and translation; the first key table (issue #3844, 25 December 2026; text CC BY 4.0, code MIT).
- **Craig Vander Galien, with Gemini and Claude:** key corrected and 13 values added (issue #5488, 30 December 2026); the five telegrams in `texts/`: match with the Bureau's texts, transcription, reading and translation (pull request #5487).
- **AI disclosure for the five telegrams:** Google Gemini models made the scan transcriptions, the archive matching, the second reading, the key extension, the controls and the package; Anthropic Claude coordinated, under Craig Vander Galien's direction. All model reviews are internal. No person has checked the figures or the readings.

The scans belong to the archive and are not licensed with this folder.
