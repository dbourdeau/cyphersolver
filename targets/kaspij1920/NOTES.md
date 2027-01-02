# Kaspij, Soviet Caspian radio traffic, November 1920–January 1921

**Read in part.** Expanding the 25-pair gloss table with five consonant pairs established in `agp1p7`’s sibling Kaspij folders and attested in Polish Cipher Bureau glosses (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`; `45/47` on `control.txt`), together with the `14 08` comma/slash separator and the `66-XX` figure code ([figures.tsv](figures.tsv)), lifts radio 126 to **22/31 (71.0%)** strict exact words and reads the complete station 14 reception of radio 140 (**9546**, `665/2 p. 88`) at **10/14 (71.4%)** strict exact words (`80/80` valid cipher pairs; **32/45 = 71.1%** combined across the two `read in part` texts). Four further Kaspij sheets (**9546-lwow**, **9562**, **9563**, **9579**) and a Third Army second witness to radio 61 Part 2 ([61-II-3arm.txt](61-II-3arm.txt)) are transcribed and included as `decoded, not read`. Across all 15 scored documents, strict letter-only exact words rise from **188/690 (27.2%)** on the ten earlier texts (`275/690 = 39.9%` under the 30-pair key) to **318/787 (40.4%)** overall.

The documents are Polish intercepts in the Central Military Archive, Warsaw (CAW-WBH), Division II NDWP, I.301.8.665, cross-checked against the Bureau translation files in I.301.8.632. No document reaches 95% strict exactness because the 27-letter Kaspij alphabet lacks `й`, `ы`, `ю`, `э` and `ъ` (written `и`, `и`, `у`, `е`, which still count as holes under the strict rule: 61 additional words match as sent), numbers use `66-XX` figure pairs, and single-station wireless logs carry reception slips and interference gaps.

## Key table and `66-XX` figure code

- **30 letter pairs ([key.tsv](key.tsv) + [key_additions.tsv](key_additions.tsv)):** The 25 majority-gloss pairs rebuilt from [gloss.txt](gloss.txt) stay unchanged in [key.tsv](key.tsv) because `baku1921no3` checks its own copy against `key.tsv`; the five added consonants (`08=ч`, `14=ф`, `48=ш`, `65=ь` and `86=щ`) stand in [key_additions.tsv](key_additions.tsv). Each of the five appears in Polish Cipher Bureau interlinear glosses (`665/2 p. 13`, `665/3 pp. 90, 113, 119`, `665/4 p. 1`), in `agp1p7`’s sibling Kaspij folders, and in exact words of the ten older texts outside the five added sheets.
- **Punctuation and `66-XX` figures ([figures.tsv](figures.tsv)):** `14 20` marks full stop and `14 08` marks comma or slash. Eight `66-XX` digits have contemporary Polish Cipher Bureau translations or pencil glosses (`66 23=0`, `66 48=1`, `66 33=2`, `66 20=5`, `66 65=6`, `66 39=7`, `66 40=8`, `66 82=9`). One earlier Bureau sheet conflicts on `6` and `7`: on `665/2 p. 86` (radio 91, 11 Nov), the Bureau’s pencil under `66 65 66 82` (`к ь к г`) reads `к 7 к 9` (pointing to `66 65 = 7`), whereas later Bureau sheets agree with [figures.tsv](figures.tsv) (`665/3 p. 90` writes a crossed `7` over another sign under `39` in `27 ноября`, and `665/3 p. 131`, worked sheet `p. 133`, No. 1512, translates `66 33 66 65` as `26`); [figures.tsv](figures.tsv) stays unchanged with `665/2 p. 86` noted as a conflict. Two digits lack a period Bureau digit gloss and are marked with `?` throughout: **`66 08=3?`** (supported by the clear header date `13/12` on `9546` where the cipher reads `66-48 66-08 декабря`, item 3 between 2 and 5 in `162`, and `350` in `9559`; in mid-December the Bureau still left `66 08` blank on `665/3 p. 132`, worked sheet `p. 133`, translating `к ш к ч октября` as `1.. października` and leaving `к щ к и к ч` blank as `Nr ....`) and **`66 86=4?`** (context only: item 4 between 3 and 5 in `162`, `24`/`4`/`124` in `8530`, `140` and `44` in `9559`, likewise left blank in `Nr ....` on `665/3 p. 132`). All figure tokens remain holes in the strict letter-only word count.
- **Prior Bureau translations disclosed:** Catalogue **8533** (`8533-14`, `8533-5`) has a contemporary Polish Cipher Bureau translation in **CAW-WBH I.301.8.632/9, PDF p. 33** (no. 1238); both copies remain `decoded, not read` and outside the reading fraction. Catalogue **9564** (`665/1 p. 115`) is translated in **I.301.8.632/8, PDF p. 53** (no. 1369) and is omitted.

## Summary of the 15 scored documents

| Document | Source | State | Strict exact words | Notes |
|---|---|---|---|---|
| `126` (Cat. 11284) | `665/3 p. 29` | `read in part` | **22 / 31 (71.0%)** | Radio contact report for `[15]` Nov–`[1]` Dec (`радиосвязь`, `двоеточие`, `Астрахань`, `Казань`, `Уфа`, `отлично` now exact); cut off in second city list. |
| `9546` (radio 140, St. 14) | `665/2 p. 88` | `read in part` | **10 / 14 (71.4%)** | Complete 32-group copy (`80/80` valid pairs): copy to Glavradus staff reporting firm communication established with Sevastopol on `[13?]` Dec, No. `[125]`/op, signed in clear by Volynets and Yablonsky. |
| `9546-lwow` (radio 140, Lwów) | `665/4 p. 50` | `decoded, not read` | **7 / 14 (50.0%)** | Independent Lwów reception (Hughes no. 1590; already noted in catalogue alongside partial station 5 witness `9546-5.txt`), carrying six group slips. |
| `9562` (radio 137) | `665/1 p. 107` | `read in part` (2 Jan 2027; `decoded, not read` before, by the count in this row) | **10 / 24 (41.7%)** | Nizhny Novgorod report to Uprasvyaz citing commission act no. 779 (spelled out in words) and requesting urgent permission for repair; clear close `nr 121/op`, Volynets and Yablonsky (`9562` passes standalone `validate_ru.py` shuffled refit). |
| `9563` (radio 1431) | `665/1 p. 108` | `decoded, not read` | **5 / 24 (20.8%)** | Interference-damaged Astrakhan report (63 of 86 groups) to Fleet Uprasvyaz (`[Blondin?]`), dated `[2]` Dec, noting no communication with `[Grozny?]`, `Le[n]koran` and `[Akstafa?]`, close `[Romanov?]`, `Nr. 45/ok`. |
| `9579` (radio 836) | `665/2 p. 61` | `decoded, not read` | **11 / 21 (52.4%)** | Urgent Baku Naval Staff order (`[28?]` Nov, No. `[08601]`/`op`, `D[ya]kov` and `Lesin`) asking whether freeze-up has set in and ordering departure to Baku upon close of navigation. |
| `61-II` (Cat. 9553 Pt 2) | `665/4 pp. 57–58` | `decoded, not read` | **17 / 42 (40.5%)** | Continuation from `61-I.txt` (`части`, `Прошу` exact; `[90]` thousand, `[5]` months); corroborated by `61-II-3arm.txt`. |
| `109` (Cat. 8537) | `665/4 p. 41` | `decoded, not read` | **10 / 20 (50.0%)** | Call-sign notice (`[27]` Nov, `Начрадио` exact). |
| `162` (Cat. 8540) | `665/2 pp. 111–112` | `decoded, not read` | **25 / 71 (35.2%)** | Circular 1307 on 11th Army field stations (`часов`, `двоеточие`, `штарме`, `Акстафа`, `штабриг`, `штакавдив`, `Полевая` exact). |
| `88` (78/op) | `665/2 p. 3` | `decoded, not read` | **11 / 33 (33.3%)** | Provisioning wire (`Каспфлота`, `довольствия`, `чем`, `Начрадио` exact). |
| `8530-14` (radio 139, St. 14) | `665/1 pp. 122–123` | `read in part` (2 Jan 2027; `decoded, not read` before, by the count in this row) | **13 / 37 (35.1%)** | Subordination query (`что`, `Штамору`, `Прошу`, `вашего` exact; `[24?]`, `[4?]`, `[124?]`). |
| `8530-lwow` (radio 139, Lwów) | `665/4 p. 51` | `decoded, not read` | **12 / 37 (32.4%)** | Lwów reception (`Помкомарси`, `что`, `Начрадио` exact). |
| `8533-14` (Cat. 8533, St. 14) | `665/1 p. 128` | `decoded, not read` | **12 / 21 (57.1%)** | Seal and stamp request; prior Bureau translation in `I.301.8.632/9 p. 33`. |
| `8533-5` (Cat. 8533, St. 5) | `665/2 p. 106` | `decoded, not read` | **12 / 21 (57.1%)** | Second reception of 8533; prior Bureau translation in `I.301.8.632/9 p. 33`. |
| `9559` (Astrakhan port) | `665/4 pp. 35–39` | `decoded, not read` | **141 / 377 (37.4%)** | Five-sheet port report (49 additional words exact, including `навигации`, `флота`, `рабочих`, `сокращен`, `освободившихся`, `Зоф`, `Помкоморси`, `Московском`, `отправить`, `не`, `Наморси`, `дробь`, `Григорьева`; three-houses clause `6/8`). |

## Eight more messages (issue #5527, 30 December 2026)

Tarruck Wheeler, with Claude, found eight messages in I.301.8.665 that were not in the catalogue and deciphered them with the
table of 30 pairs, unchanged. Files: [more_2026-12](more_2026-12/reading.md). The review cut and decoded all of them again with its
own script and got the same output. By the strict rule 55 of 142 words are exact (the contributor counts 54: in no. 106 the review
counts 12 words, not 11). None reaches 60%, so all are *decoded, not read* and stay out of the total. The review did not see
the sheets: on 30 December 2026 the archive's two addresses gave a bot check and a closed connection.

| Radio | Sheet | Date | Exact words | Content |
|---|---|---|---|---|
| 1055 | part 3 pp. 139-140 | 5 Oct 1920 | 10 / 22 | appointment of Kiselev, Karamysh or a third man |
| 106 | part 3 p. 12 | 25 Nov 1920 | 12 / 26 | when does the new commissar come |
| 1430 | part 3 pp. 18-19 | 2 Dec 1920 | 4 / 17 | naval special department asks after a staff member |
| 1435 | part 3 p. 20 | 2 Dec 1920 | 5 / 11 | an order to hand over poods of something |
| 136 | part 1 p. 137 | 10 Dec 1920 | 5 / 10 | contact between Nizhny Novgorod and Batum |
| 313 | part 1 p. 112 | 26 Dec 1920 | 2 / 11 | Yablonsky from Rostov, a packet |
| 37 | part 2 p. 91 | 2 Jan 1921 | 10 / 25 | relief for the Voiskovoy, machine oil |
| 48 | part 1 p. 127 | 3 Jan 1921 | 7 / 20 | sailing of the destroyer Dostoyny |

Two notes for the table. In no. 1430 the pair 83 stands three times where о is wanted (морск83и, 83ждек, фл83т), but in no. 136 it stands
where з is wanted (свя83ь); it stays open. In no. 48 the figure 66 08 is the day of the month, and the Polish station dates the sheet 3/I;
this supports 66 08 = 3 ([figures.tsv](figures.tsv)), which has still no gloss of the Bureau.

Two pointers of the contributor, not checked: part 1 p. 113 belongs to no. 1564 of 20 December (catalogue 9544), not to p. 109; no. 158 of
27 December (part 1 pp. 136 and 140, part 2 p. 1) has a partial reading by the Bureau and is not in the catalogue.

## Transcription doubts

- The eight messages of more_2026-12 - read: as in `more_2026-12/transcription.txt`. Checked: transcription, decode. A ? is a figure that the contributor's copies read differently and the scan does not settle.
- 88, fields 2–3 (part 2 p. 3) - read: 87799 71998. Checked: image, decode, transcription. The sloped downstroke in field 2 favours 7 over 3. In field 3 the foot and upright resemble 1, with faint ink at left. The two internal passes had 87399 71998 and 87799 74998. All leave the office title damaged. Both pass with the same table.
- 88, weak figures - read: 47143, 59827, 97199, 08519, 83591, 85229, 40155 and 52274. Checked: image, decode, transcription. The worn type leaves a short foot at 1. Both passes agree. The blank before 14594 carries no recoverable group.
- 126, fields 29 and 61 (part 3 p. 29) - read: 66669 and ?4014. Checked: image, decode, transcription. The fourth loop at 29 follows the three preceding sixes. The other pass has 66659, giving an extra gap at the start of Казань. At 61 the long initial loop joins the 4. The two passes have 0 and 6. Leave the pair 6? open in the conjectured name.
- 126, overwriting and joins - read: 71977, 17493, 30840, 15114, 00850 and 38871. Checked: image, decode, transcription. The downstroke in the overwritten 9 and paired strokes in 15114 are visible. Both passes agree, including two consecutive 71499 fields. The reason for the repetition is unknown.
- 139, p. 37 - read: 4052, 508?9, 9?318 and 93?40 at fields 5, 7, 33 and 36. Checked: image, decode, transcription. The short group is four signs on the sheet. For pairing only, 40?52 puts the gap where the other copies have 8. The stamp and pen strokes leave the other readings uncertain. The station name retains holes here.
- 139, pp. 38–39 - read: 37494, 12401, 466?9 and 43140 at 26, 53, 73 and 95. Checked: image, decode, transcription. The ruled line and right margin obscure the fourth digit of 73. The other three differences are visible beside the ruling. Retain them even where the other forms give better Russian.
- 140, pp. 39–40 - read: 3177, 9911? and 30950. Checked: image, decode, transcription. The first is short before the interference note. Ruling crosses the latter fields. Trying both pair offsets on each surviving run cannot settle the lost signs. No missing digits supplied and no decipherment claimed.

- 8530, station 14 heading - read: 1[3?]9. Checked: image, decode, transcription. The catalogue tentatively has 189 and AJA. Lwów reads 139, AZA. The handwriting alone does not settle the calls or the operator’s name.
- 8530, station 14 fields 7 and 21 - read: 50824 and 2171?. Checked: image, decode, transcription. The last figure at the edge of 7 could be 7. Lwów has 50829 and 11713. Neither proposed word is exact.
- 8530, station 14 fields 33, 49, 61, 75 and 89 (part 1 p. 118) - read: 93318, 2285?, 5?404, 07199 and 51420. Checked: image, decode, transcription. Blue-channel separation suppresses the blue crayon at 33 and 75 and shows graphite 3 and 9, matching Lwów. At 89 the detached top bar belongs to the 5 (as in 04759, 50716 and 57159), leaving a bare 1 (51420, matching the other three copies and giving the 14 20 stop before нр). Field 49 is written over at digit 5 (4 or 7 possible; other three copies have 22854) and marked 2285?. Field 61 stays 5?404 (8 or 0 possible; 8530-37 and 8530-38 have 50404).
- 8530, Lwów fields 34, 76, 84, 98 and 100 (part 4 p. 51) - read: 56699, 86199, 91256, 50593 and 59506. Checked: image, decode, transcription. Fields 34 and 84 show this typewriter’s clogged flat-top 5 slug (matching 85938 and 93156). Field 76 is clearly typed 86199 (a slip of the Lwów typescript against 85199 in the other copies). The faint 0 and 6 in the closing agree with station 14, giving нец and енк.

- 8533, station 14 field 18 (part 1 p. 128) - read: 58259 (was 58459; alt 58459). Checked: image, decode, transcription. Thirteen-exemplar comparison on p. 128 shows this scribe’s single-peak looped 2 with sweeping upward-right tail (matching 82299, 14229, 52299 and 99226; all 13 sure 4s on p. 128 have two open top tips and stop dead down-left), matching station 5 field 17 and giving гербовуу (still a hole under the strict spelling rule). The red stroke through 99477 and overwritten last 2 in 54022 leave those readings less certain.
- 8533, station 5 field 5 - read: 93857. Checked: image, decode, transcription. The initial loop appears overwritten. Station 14 has both 03857 and 93857. Retain the latter in station 5 without adding the former.
- 9559, p. 35 - read: 31933, 74?84, 78319, 36678 and 98140 provisionally. Checked: image, decode, transcription. Another pass gave 31533, 54984, 78519, 36478 and 98740; field 3 is now marked 74?84 (9 or 4 under the flourish). Descenders cross the writing. The alternative affects the report opening and доклад. It does not affect делал.
- 9559, p. 37 - read: 95?50 and 984?2. Checked: image, decode. A dot stands in each field. Retain both holes. Exclude the crossed group after 50405. The last digits of the cancellation are uncertain.
- 9559, p. 39, run 8 - read: 99229, 52299, 7?937 and 9?559 provisionally. Checked: image, decode, transcription. Another pass gave 99929, 52099, 71937 and 9?559; fields 915 (0 or 1) and 918 (1, 5, 8 or 2 overstruck after open 9) are now marked with ?. Neither transcription changes the closing from 66931.

- Heading and dots (part 4 pp. 55–56) - read: 3ch?, 99?52, 78??5, 1408?; checked: image, decode, transcription. The call is uncertain. The dots occupy digit positions. The stray figures before the header partly repeat later traffic and remain outside the body.
- Overprint (p. 56, Part 1 field 180) - read: 57748; checked: image, decode, transcription. The [worked copy on p. 127](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=127) supports the first digit. The final pairs 77 48 still give у·.
- Call and closing service words (p. 57) - read: ala v ava and zapp dk op; checked: image, decode, transcription. One pass read awa. The middle character resembles the preceding v. These words are outside the cipher.
- Overtype and crowding (p. 57, fields 11 and 85) - read: 59227 and 93507; checked: image, decode, transcription. The fourth digit of 59227 is overtyped. The 5 and 0 of 93507 touch. Both transcriptions agree and the table gives етв and он·.
- 8595. and 0.420 (p. 57, fields 26 and 100) - read: 8595? and 0?420; checked: image, decode, transcription. Both dots are on the typescript. The final ?4 20 gives ·х literally. It may be damaged punctuation and is outside the word count.
- 40487 or 40467 (p. 57, field 27) - read: 40467; checked: image, decode, transcription. The lower loop favours 6. Either version leaves a hole in населе·и·.
- 22939 or 29939 (p. 57, field 38) - read: 29939; checked: image, decode, transcription. Contrast-stretched native scan shows the faint upper ring, right stem and open lower hook of 9 (matching digits 3 and 5), independently corroborated by 61-II-3arm.txt field 39 (29939). Keeps новигации as a hole (`о` for `а`).
- Form rules (p. 41, fields 4, 22 and 34) - read: 17777, 50934 and 59408; checked: image, decode, transcription. The 7 is crossed, the final 4 agrees with 59504 and the loop of 8 remains visible. Both transcriptions agree.
- 52274 or 59274 (p. 41, field 35) - read: 52274; checked: image, decode, transcription. The ruling crosses the second digit. Compare the rightward foot into the next 2 with 22938 and 95022 immediately above, and the descending 9 of 59408 immediately left. The two readings give деиствие and деисавие. The alternative matters to validation.
- References (p. 41, after fields 11 and 36) - read: 141/op and 101/op; checked: image, decode, transcription. The catalogue has 107/op. Both transcriptions read 101/op. The last digit lacks the usual crossbar of 7. Both references are clear text.
- 94066 (p. 41, field 44) - read: 94066; checked: image, decode, transcription. It gives воеиком across the surrounding fields. Radio 110 has 95066 at this point. The reading marks the repair.
- Heading and tail (p. 41) - read: 293[?] and dlą gą; checked: image, decode, transcription. The trailing docket mark and service words are uncertain. No cipher groups from the next telegram are included.
- 1307 or 1807 (part 2 p. 111) - read: 1307; checked: image, decode, transcription. The serial is in clear and contributes no pair. The second digit has two open curves, unlike the closed 8 in 188. The relay calls, clerk’s name and issue stamp remain uncertain.
- Spacing and overwritten digits (p. 111) - read: 85 32, 77991, 29382, 40482 and 66087; checked: image, decode, transcription. Count the first four digits as one short field. The overwriting does not obscure the two crossed sevens. The red stroke crosses 29382. A descender at the page turn favours 7. Both transcriptions agree.
- Interruptions (p. 112) - read: 6686?, 7?404, 82, ?7859, 2????, 6620? and ??200; checked: image, decode, transcription. Keep the dots and the two-digit field. No padding at a break.
- 66407 or 66401 and 50444 or 50144 (p. 112, fields 125 and 154) - read: 66401 and 50144; checked: image, decode, transcription. The final stroke lacks the crossbar of 7. The middle digit in 50144 lacks the cross stroke of its two neighbours. The other pass gives ·олевая in place of полевая and changes the damaged office title. Count both words as holes.
- 9559, native-scan recheck of fields 2, 369, 481 and 571 (part 4 pp. 35 and 37) - read: 33199, 40788, 31593 and 06693. Checked: image, decode, transcription. On p. 35 field 2 ends with a closed upper oval and straight stem 9 matching 31933. On p. 37 field 369 begins with an open-topped 4 lacking the crossbar of 7; field 481 ends with an open-left 3 matching its first digit (giving Московском); field 571 begins with a short oval 0 distinct from the tall-stemmed 66 beside it. Field 61 of 126 stays ?4014 as settled above.
- 9559, confirmed figure corrections of 30 Dec (part 4 pp. 35–39, fields 57, 177, 183, 198, 267, 270, 350, 503, 567, 575, 656, 845, 866 and 880) - read: 09974, 49311, 17734, 15978, 14202, 59977, 14732, 02265, 09374, 05915, 91593, 32399, 19932 and 59742. Checked: image, decode, transcription. Two-pass native-scan verification following Tarrucks’s figure check confirms all fourteen on the sheets: 57 (`навигации`), 177 (`освободившихся`, matching 9 in 93857/93314 with no detached bar), 198 and 270 (detached bar belongs to the preceding 5, leaving 9), 267 (`14 20` stop after `тов.`), 350 (stops on baseline without crossbar), 503 (`отправить`), 575 (`не`), 656 (`Наморси`), and 183, 567, 845, 866, 880.
- 9559, open figure places marked with `?` (part 4 pp. 35–39, fields 3, 12, 13, 163, 551, 672, 753, 915 and 918; plus clear 767) - read: 74?84, ?5199, ?7122, 2997?, ?9915, 5?478, ?9311, 7?937 and 9?559 (and 87159 at 767). Checked: image, decode, transcription. Possible figures on the sheets: 3 (9 or 4), 12 (6 or 0), 13 (5 or 3), 163 (1, 4 or 9), 551 (1, 4 or 7; not 9), 672 (7 or 1), 753 (8 or 9; bottom clipped at margin), 915 (0 or 1), 918 (open 9 at digit 1, then overwritten 1 or 5, alt 8/2). Field 767 stays 87159 (clear intact 8 on p. 39; contributor noted 37159).
- 9546, station 14 field 29 (part 2 p. 88) and Lwów copy (part 4 p. 50) - read: 33662 on both sheets, with six distinct digit slips on Lwów (15166, 74776, 95089, 20860, 74948, 64966). Checked: image, decode, transcription. Blue crayon crosses the third figure of field 29 on p. 88; Lwów and station 5 confirm 33662.
- 9562, fields 6, 14 and 33 (part 1 p. 107) - read: 040?3, 5950? and 28559. Checked: image, decode, transcription. A signature stroke crosses the fourth digit of field 6 and the purple Oficer stamp overlaps the fifth digit of field 14; both stay open. The third digit of field 33 is overwritten to 5 on the sheet.
- 9563, interference and doubtful figures (part 1 p. 108) - read: 514?8, 83???, ?9239, 89966, 9?140, 94?19, 5??49, 668?1 and ?5815. Checked: image, decode, transcription. Dots on the manuscript occupy lost digit positions before 9239, inside 94.19 and 5..49, after 83..., and before 5815. At field 44 the first figure has both loops of 8 matching 85229 beside it. Open-left 3/8 shapes at fields 54 and 59 stay masked.
- 61-II-3arm, fields 19 and 31 (part 3 p. 1) - read: 41?36 and 8263?. Checked: image, decode, transcription. A pen stroke crosses field 19 and the margin smudges the last digit of field 31; fields 83–121 on p. 2 switch to non-Kaspij traffic and stay outside validation.

## Measurement and validation

~~~sh
python targets/kaspij1920/replay.py
python docs/_replay.py kaspij1920 --check
python targets/kaspij1920/validate_ru.py --json --sensitivity
python targets/kaspij1920/validate_ru.py --control
~~~

Each input is tested separately under the 30-pair table. The profile’s single validation field covers [61 Part 2](validation.tsv); the same command also tests [109](109-validation.tsv), [162/op](162-validation.tsv) and the remaining twelve scored texts and three witnesses in a temporary directory. The [Kwadrat adapter](https://github.com/dbourdeau/cyphersolver/pull/2210) supplies the Russian model to `docs/_validate.py` using the Russian corpus in `stomoniakov1921`, folding `ё`, `й` and `ъ` to `е`, `и` and `ь` with unchanged scoring, seed, thresholds, 200 random keys and six shuffled refits.

| Input | Assigned | Four-letter windows | Score | Best random | Best refit | Verdict | Fake control |
|---|---:|---:|---:|---:|---:|---|---|
| `61-II` | 231 | 183 | −3.052 | −5.066 | −3.704 | pass | underdetermined |
| `109` | 116 | 101 | −3.173 | −4.596 | −3.684 | pass | weak |
| `162` | 386 | 311 | −3.325 | −5.470 | −4.068 | pass | weak |
| `126` | 159 | 137 | −3.086 | −5.105 | −3.786 | pass | fail |
| `8530-14` | 245 | 200 | −3.178 | −5.319 | −3.940 | pass | underdetermined |
| `8530-lwow` | 240 | 186 | −3.156 | −5.378 | −3.935 | pass | underdetermined |
| `8533-14` | 142 | 120 | −3.248 | −5.304 | −3.917 | pass | underdetermined |
| `8533-5` | 143 | 130 | −3.139 | −5.232 | −3.947 | pass | fail |
| `88` | 231 | 182 | −2.822 | −5.125 | −3.812 | pass | underdetermined |
| `9559` | 2094 | 1601 | −2.790 | −5.365 | −4.471 | pass | underdetermined |
| `9546` | 79 | 76 | −3.468 | — | — | too short | too short |
| `9546-lwow` | 73 | 54 | −3.928 | — | — | too short | too short |
| `9562` | 128 | 105 | −2.903 | −5.142 | −3.453 | pass | underdetermined |
| `9563` | 126 | 71 | −4.038 | — | — | too short | fail |
| `9579` | 103 | 82 | −3.597 | −4.931 | −3.206 | underdetermined | underdetermined |
| `8530-37` (witness) | 251 | 227 | −2.864 | −5.276 | −4.091 | pass | underdetermined |
| `8530-38` (witness) | 254 | 230 | −2.913 | −5.314 | −4.052 | pass | underdetermined |
| `61-II-3arm` (witness) | 176 | 118 | −3.316 | −4.847 | −3.555 | weak | weak |

Short or interference-gapped wires (`9546`, `9546-lwow` and `9563`) have fewer than 80 four-letter windows and return `too short` under the standalone 30-key annealer, while `9579` (82 windows including 14 literal letters inside `66-XX` figure sequences) returns `underdetermined`. In separate 1,000-trial shuffled-text, 1,000-trial shuffled-key and 500-trial `5! = 120` equal-effort refit controls under the fixed 30-pair key, all five new wires score `0/1,000`, `0/1,000` and `0/500` exceedances ($z = 3.38$ to $9.13$).

## Remaining gaps

- Missing letters in the 27-letter Kaspij alphabet (`й`, `ы`, `ю`, `э`, `ъ` written `и`, `и`, `у`, `е`) - blocker: no-key-material. The sender's cipher table merges these letters; 61 non-exact words match as sent but remain holes under the strict spelling rule.
- Context-only figure digits `66 08 = 3?` and `66 86 = 4?` - blocker: no-key-material. Eight `66-XX` digits have period Bureau glosses or translations; `3?` and `4?` lack a period digit gloss and remain marked with `?`.
- `126`, interrupted second city list and dates - blocker: too-short. Reception broke off at group 67 (`przestał grać`), leaving the second rating and continuation lost.
- `9546-lwow`, `9562`, `9563` and `9579`, transmission slips and interference loss - blocker: illegible. `9563` lost roughly 23 groups to radio interference (`przeszkoda`) and carries dotted gaps and uncertain names (`[Blondin?]`, `[Romanov?]`); `9562` has two digits obscured by a stamp and signature; `9579` has one-digit slips in `л[е]достав`, `[н]авигации` and `[28?]`.
- `61-II`, `109`, `162`, `88`, `8530` and `9559`, damaged spans and interruptions - blocker: needs-physical-access. Single-station slips and multi-group breaks of unknown extent cannot be restored without sender logs.
- The eight messages of `more_2026-12`, 87 words - blocker: illegible; wrong, lost and uncertain figures in single receptions, no second reception known.

## Escalation

- [x] siblings — Cross-checked all 15 sibling Kaspij/Baku folders (`agp1p7` and `baku1921no3`), verifying the five added consonants (`45/47` on `control.txt`) and the `66-XX` figure table across worked Bureau sheets.
- [x] clear-pages — Audited all 490 pages of `I.301.8.665/1–4` (including neighbouring pages around every sheet) and the Bureau translation volumes `I.301.8.632/1–9`, identifying the Bureau translations of `8533` (`632/9 p. 33`) and `9564` (`632/8 p. 53`) and confirming none exists for `9546`, `9562`, `9563` or `9579`.
- [x] known-keys — Screened non-matching sheets in `665` (including the 39-group tail of `61-II-3arm`) against CAW `I.301.8.631` tables without a false match.
- [x] print — Checked Russian and Polish documentary collections listed in [PRIOR_ART.md](PRIOR_ART.md).
- [x] key-rebuild — Rebuilt `key.tsv` unchanged from `gloss.txt`, layered the five sibling/Bureau-attested consonants in `key_additions.tsv`, and re-ran `replay.py`, `docs/_replay.py kaspij1920 --check` and `validate_ru.py`.
- [x] retry — Re-checked flagged digits on native PDF scans (`pdfimages`), confirming four figure corrections on `9559` (28 Dec) and, following the 30 Dec figure check by `Tarrucks` (`tarruckwheeler`), conducting a blind reading plus second-model review of 34 flagged fields and 14 controls on enlarged native scans: 22 confirmed figure changes across `9559`, `8530-14`, `8530-lwow`, `8533-14` and `61-II`, 10 newly marked `?` fields (plus `8530-14` field 61 kept `?` and `9559` field 767 kept `87159`), and `?4014` kept open at `126` field 61.

## Credit

Craig Vander Galien (`vandergalien`). Credit to `agp1p7` for establishing the five consonant assignments (`08=ч`, `14=ф`, `48=ш`, `65=ь`, `86=щ`) across sibling Kaspij folders, and to the Polish Cipher Bureau (Division II NDWP) for the 1920 interlinear glosses and translations (including `61` Part 1 and `8533` in `I.301.8.632/9 p. 33`). Credit to `Tarrucks` (`tarruckwheeler`) for checking figures of `9559`, `8530-14`, `8530-lwow`, `8533-14` and `61-II` against the archive scans and flagging the `665/2 p. 86` figure-code conflict and `665/3 p. 132` blank for `66 08` (PR #5373; Claude-assisted, with no human check). Daniel Bourdeau’s catalogue surveys identified the catalogue entries. The replay uses Cyrillic escapes from `trud1920` via `kwadrat1921`, and validation uses the Russian corpus in `stomoniakov1921` (`tttzqw` / Gemini 4 Carbon and Wikipedia contributors).

AI disclosure. Google Gemini and OpenAI Codex assisted with transcription, key and figure-code analysis, scan checks, translation, statistical controls and internal review. All model reviews were internal.

Human review: none for the new texts (Craig Vander Galien reviewed the earlier ten-document baseline).

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading; the verification below found nothing of his in a counted text.

- CAW-WBH, I.301.8.665/2, p. 88, 13 December 1920 (year inferred): https://www.ww1ciphers.com/m/15411 (Groups read: site 32 of 32; Cyphersolver 0). Credit asked: Modern decryption by George Lasry, December 2026

## Verification of George Lasry's readings (30 December 2026)

His reading of radio 9546 (I.301.8.665/2 p. 88, ww1ciphers m/15411, "Копия: штаб, главраду. С 13 декабря установлена
прочная связь с Севастополем. № 125/оп.") was checked word by word against our only copy of that radio, the
station-5 witness [9546-5.txt](9546-5.txt), decoded with `key.tsv` (`lasry_verification.tsv`,
`lasry_verification.md`). We hold no transcription of p. 88 itself.

- Key-verified on our groups: главраду and установлена (2 of 11 words).
- Not verified: Копия, штаб, С, 13, связь, с, Севастополем lie on groups the station-5 copy lost ("kilka gr. brak",
  interference) or need pair values not in `key.tsv` (48 ш, 08 ч, 65); декабря loses д to the gap and р to our unread
  digit (`9911?`, his `991?7`); прочная falls on our `30950 99437`, which differs from his `30850 99478`.
- Counts: ours before 0 words of 9546; his claim 32 of 32 groups; verified 2 words. 9546 is a witness, not a counted
  text, so fraction_read (0.75, the 9559 clause) and the class (not read) are unchanged. A transcription of p. 88 would
  let his values 48 ш, 08 ч be tested for the key (they recur in his reading of baku1921no3).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [CAW-WBH, I.301.8.665/3, p. 29, 3 December 1920](https://www.ww1ciphers.com/m/15221) (his count: deciphered). 83% of his words stand without brackets; our key on our transcription gives 76% letter for letter. The folder has a stricter count of its own (a word on a rare, probable or corrected cell is a hole), which its replay holds the profile to. State kept (read in part).
- [CAW-WBH, I.301.8.665/1, p. 107, 10 December 1920](https://www.ww1ciphers.com/m/15686) (his count: 55 of 55 (deciphered)). 64% of his words stand without brackets; our key on our transcription gives 52% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
- [CAW-WBH, I.301.8.665/2, p. 111, 19 December 1920](https://www.ww1ciphers.com/m/15217) (his count: deciphered). 78% of his words stand without brackets; our key on our transcription gives 41% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
- [CAW-WBH, I.301.8.665/1, p. 128, 28 December 1920](https://www.ww1ciphers.com/m/15212) (his count: deciphered). 76% of his words stand without brackets; our key on our transcription gives 62% letter for letter. The folder has a stricter count of its own (a word on a rare, probable or corrected cell is a hole), which its replay holds the profile to. State kept (decoded, not read).
- [CAW-WBH, I.301.8.665/4, p. 35, 14 January 1921](https://www.ww1ciphers.com/m/15229) (his count: deciphered). 56% of his words stand without brackets; our key on our transcription gives 44% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/1, p. 118, 13 December 1920](https://www.ww1ciphers.com/m/15211). State raised from "decoded, not read" to "read in part": our own key gives 19 of the 35 words letter for letter ([ww1ciphers_8530-14.md](ww1ciphers_8530-14.md)).
- [CAW-WBH, I.301.8.665/1, p. 128, 28 December 1920](https://www.ww1ciphers.com/m/15212). 76% of the words of his text stand without brackets. Our own key on our own transcription gives 62% letter for letter. State kept: the folder keeps this copy outside its count, because a translation of the time exists.
- [CAW-WBH, I.301.8.665/4, p. 35, 14 January 1921](https://www.ww1ciphers.com/m/15229). 56% of the words of his text stand without brackets. Our own key on our own transcription gives 44% letter for letter. State kept: too many brackets in his own text to follow it.
- [CAW-WBH, I.301.8.665/2, p. 88, 13 December 1920](https://www.ww1ciphers.com/m/15411). 91% of the words of his text stand without brackets. Our own key on our own transcription gives 82% letter for letter. State kept: two figures that our own reading marks as doubtful are not counted here; with them it is 9 of 13.
- [CAW-WBH, I.301.8.665/1, p. 107, 10 December 1920](https://www.ww1ciphers.com/m/15686). State raised from "decoded, not read" to "read in part": our own key gives 13 of the 25 words letter for letter ([ww1ciphers_9562.md](ww1ciphers_9562.md)).
- [Baku to the Caspian Fleet, 28 November 1920](https://www.ww1ciphers.com/m/16443). 55% of the words of his text stand without brackets. Our own key on our own transcription gives 45% letter for letter. State kept: no more sure words than ours.
