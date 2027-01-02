# kharkov1921 — Polish reception of catalogue 9594 and catalogue 9593, fuller collated text of 9594, and companions 657_1_p117 and 10644

Status: read in part

George Lasry read both telegrams (`9594` and `9593`) from the American `NARA RG 59, M316` roll 47 intercepts (frames `0185–0189` and `0191`) and published the full 29-row sliding-strip key before us in December 2026 (`ww1ciphers.com/m/9896`, `/m/9897`, `/m/9900`), and Mark Vladimir Prizmic published a partial reading of frame `0185` on 28 December 2026 (`doi:10.5281/zenodo.25707517`). Our key extension started independently from **Tarruck Wheeler's** December 1921 base key (`rak1921no98`, [issue #4516](https://github.com/dbourdeau/cyphersolver/issues/4516)) on the Polish sheets (`CAW-WBH, Oddział II NDWP, I.301.8.657, part 1`, [PDF scan](https://web.archive.org/web/20200703150458id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_1.pdf#page=47)); what this folder adds is the Polish reception of `9594` and `9593` collated against the American `NARA M316` roll 47 scans ([NAID 604709981](https://catalog.archives.gov/id/604709981)), a fuller collated text of `9594`, and the two Polish-only companions `657_1_p117` (`pp. 117–118`) and `10644`.

**Comparison with George Lasry's published readings:**
- For `9594`, our collated text is fuller in one passage (`[?харьковского] округа борьба с бандои иванова [?криворожском] [?раионе] и бандои [?погорелова] славянском раионе`, where Lasry's reading has `Харь[…]. Первое`) and several words rescued by the Polish tape (`пять пять сабель` vs Lasry's `пять […]ть`, `военныи округ`, `славянскии`; `198/253` exact words here vs `183/227` by the same rough rule, while crediting Lasry's `Наштаорво, Начразведупр, Наштазап` and `Пет[р]енко`).
- For `9593`, Lasry's reading is better at the signature (`наштаукркрыма Сологуб, военком Шле[…]`, adopted and credited here); our `9593` text (`31/43` exact words) is not fuller than Lasry's (`~32` clean words), so what we add for `9593` is the Polish reception (`CAW I.301.8.657/1` pp. 46–47) only.

## Word counts on three bases (strict exact words, zero silent repairs)

Only words exact in the unedited mechanical output of the 29-row key count; every lost, truncated, or damaged word stands in the denominator. The states follow the bar of 1 January 2027 (75% read, 40% read in part): `9594` is read, `9593` and `657_1_p117` are read in part, `10644` is decoded, not read, and not counted. `657_1_p117` and `10644` have no American copies in M316 rolls 46–47. `657_1_p117` is counted with the figures of its two Polish sheets since 1 January 2027: six of its 56 words need the second sheet.

| Document | Polish alone (`CAW 657/1`) | American alone (`M316 r47`, blind / 3x zoom) | Both collated (`A + B`) | Overlap only (`A` vs `B` vs `A+B`) | State |
|---|---|---|---|---|---|
| [`9594`](texts/9594/reading.md) | `93 / 136` (`68.38%`, 316g) | `180 / 253` (`71.15%`) / `183 / 253` (`72.33%`, 598g) | **`198 / 253` (`78.26%`, 597g)** | `93/136` vs `105/137` (`106/137`) vs **`121/137` (`88.32%`)** | `read` *(counted)* |
| [`9593`](texts/9593/reading.md) | `15 / 28` (`53.57%`, 71g) | `28 / 43` (`65.12%`, 101g) | **`31 / 43` (`72.09%`, 101g)** | `15/28` vs `19/29` vs **`22/29` (`75.86%`)** | `read in part` *(counted)* |
| **Total of `9594` and `9593`** | `93 / 136` *(9594 only)* | `208 / 296` (`70.27%`) / `211 / 296` (`71.28%`) | **`229 / 296` (`77.36%`, 698g)** | `108/164` vs `124/166` (`125/166`) vs **`143/166` (`86.14%`)** | **`read in part`** |
| [`657_1_p117`](texts/657_1_p117/reading.md) | `50 / 97` (`51.55%`, 219g) | None in M316 rolls 46–47 | **`56 / 96` (`58.33%`, 219g, both Polish sheets)** | — | `read in part` *(counted)* |
| **Counted total (`9594`, `657_1_p117`, `9593`)** | | | **`285 / 392` (`72.70%`)** | | **`read in part`** |
| [`10644`](texts/10644/reading.md) | `10 / 38` (`26.32%`, 91g) | None in M316 rolls 46–47 | `10 / 38` (`26.32%`, 91g) | — | `decoded, not read` *(not counted)* |

## Collation of the two receptions (`collation.tsv`)

The American frames (`M316` roll 47, `0185–0191`) were read blind in two passes across all carbon impressions (`0185–0187`, `0188–0190`, `0191`) before comparing with the Polish sheets. Every group in [`collation.tsv`](collation.tsv) is chosen strictly from either Witness A (`CAW 657/1`) or Witness B (`NARA M316`); zero figures are altered or invented. Across the `52` overlap positions where the two sheets differ (`41` in `9594`, `11` in `9593`), `20` (`16` in `9594`, `4` in `9593`) are decided on paper by physical defect or group length (truncation, margin split, omission dots, or stray extra digit), while `32` (`25` in `9594`, `7` in `9593`) print intact 6-figure groups on both sheets and resolve single-digit telegraph slips using the key and decoded Russian word:

- **Catalogue `9594` (`597` collated groups):** `122` opening groups (`g1..g122`, including the `0188` Appendix inserted at `(SEE APPENDIX BELOW)` after `0185 L09.8`) survive only on Witness B; `316` overlap groups (`g123..g438`) align 1-to-1 across both sheets (`275` identical after carbon verification at `L35.4 = 953649` [`274` unmodified blind], `15` chosen from Polish A [`8` on paper, `7` by word/key], `26` chosen from American B [`8` on paper, `18` by word/key]); `159` closing groups (`g439..g597`) survive only on Witness B.
- **Catalogue `9593` (`101` collated groups):** `71` overlap groups (`g1..g71`) align 1-to-1 across both sheets (`60` identical, `4` chosen from Polish A [`0` on paper, `4` by word/key], `7` chosen from American B [`4` on paper, `3` by word/key]); `30` closing groups (`g72..g101`) survive only on Witness B.

## Cipher system, key support, and weak elements re-examined

- **Base system, strip (`29` two-figure numbers), `26` alphabet places, and first `10` row markers (`52, 93, 55, 21, 08, 47, 38, 28, 83, 58`):** Found by **Tarruck Wheeler** (`rak1921no98`, [issue #4516](https://github.com/dbourdeau/cyphersolver/issues/4516)).
- **Full 29-row key:** Published first by **George Lasry** in December 2026 (`ww1ciphers.com/m/9896`, `/m/9897`, `/m/9900`); independently recovered on the Polish training two-thirds (`rows 7..25` and `19 = ф, 24 = щ, 25 = ю`) and verified on both the Polish sealed final thirds and the newly collated American sections.
- **Archival inline clear breaks and fillers:** Splitting digit streams at the physically printed inline clear punctuation (`STOP`, `COMMA`, `PARENTHESIS` / `tczk`, `zpt`, `skoba`, listed in `key.json`) aligns all reception phases by strip membership alone with zero language model. Eight two-figure group-filler nulls pad the last pair immediately before clear punctuation (`9594`: `g222:34`, `g328:32`, `g366:12`, `g531:12`, `g544:12`, `g566:12`; `9593`: `g5:45`, `g50:14`).
- **Previously weak rows newly fixed (`61` and `04`) and elements still `weak` (`35`, `ф`, `щ`) (`key.tsv`, `key.json`):**
  - **Row 12 (`61`) — newly fixed (`weak` -> `strong`):** Was `2` full clean runs in `657_1_p117` (`ятагоно`, `иресем`); gains **2 full clean 8-letter runs** in `9594` (`g53: скукркры` in `штаво[и]ск Укркрыма`; `g289: четыреча` in `четыре часа`, rescuing Polish slip `31`) plus **1 partial run** in `9593` (`g93: мас[65]ло` of `-ма С[о]логуб`) -> **`4` full clean runs + `1` partial** across 3 wires.
  - **Row 14 (`04`) — newly fixed (`weak` -> `supported`):** Was `2` full clean 7-letter runs in `657_1_p117` (`g59: сположе`, `g107: апункты`) + 1 stub (`10644 g55: ие`); gains **1 full clean 8-letter run** in `9594` (`g522: ноябрявр` in `восьмого ноября в раионе`) -> **`3` full clean runs (+ `1` stub)** across 3 wires.
  - **Row 13 (`35`) — strengthened but still `weak` (`< 3` full clean runs; lightest of the 29 rows, confirmed in Lasry's published key):** Has **`2` full clean runs** (`657_1_p117 g110: четырет` [7/7 clean] and `9593 g90: укрк` [4/4 clean inside `[?наштаукркрыма]`]) plus **`1` partial Polish run** (`657_1_p117 g65: адыспок|штнстикх`, 7 coherent letters before a missed marker corrupts the remaining 8 letters), breaking the `35`/`45` tie `2` full + `1` partial to `0` full + `1` partial.
  - **`ф` (place `19`, strip `48`) — still `weak`:** Zero new clean runs in the American head or tails (two new raw hits at `9594 g567` and `g587` sit in garbled spans); remains **`2` clean runs** (`алферова`, `федорова` in `9594`).
  - **`щ` (place `24`, strip `75`) — still `weak`:** Zero new occurrences in the American head or tails; **`2` exact words** (`мощная` in `9594`, `сообщить` in `9593`) and, with the second sheet of `657_1_p117`, a third: `стоящим` (1 January 2027; it was read as `[?настоящим]` before). The run was already clean on the first sheet, so the letter stays `weak`.
  - *(For completeness, `ю` [place `25`] grows from `5` to `7` exact words by adding `дюим` and `целью` in `9594`; row 15 `96` grows to `6` clean runs and row 19 `01` grows to `5` clean runs.)*

## Statistical controls

1. **Random-key and shuffled-pair controls (`controls.py` -> [`controls.tsv`](controls.tsv), 1,000 trials each):** Zero controls (`0/1,000`) beat the 29-row key on any of the four full telegrams, any of the four original Polish sealed final thirds, or any of the three zero-exposure American-only extensions (`9594` head `g1..g122`, `9594` tail `g439..g597`, `9593` tail `g72..g101`).
2. **Whole-text character 4-gram validation (`ru_validate.py` -> [`validation.tsv`](validation.tsv), `ru-caw` order 4):** See `profile.json` `outcome.validation` for the exact measured token count, score, random-key and shuffled-refit z-scores (`verdict: pass`; negative `--control` `verdict: underdetermined`).

## Historical content

- **Catalogue `9594` (collated, 13–14 November 1921, Armed Forces of Ukraine and Crimea operational summary no. `3988`):**
  - *Opening (`AM_HEAD`, `g1..g122`):* Addressed to Chiefs of Staff of the Orel Military District (`[?наштаорво]`, dropped `р`), Intelligence Directorate of the Republic (`[?начразведупр] Респ`), Western Front (`[?наштазап]`), North Caucasian Military District (`наштаСКВО`), and `[?Moscow]`; dated 13 November, 16:45; operational summary of the Staff of Troops of Ukraine and Crimea as of 18:00 (map 10 versts to the inch) summarizing anti-banditry operations in the Kharkov District against Ivanov's band (Krivoi Rog sector) and Pogorelov's band (Slavyansk sector), followed by *First. Kiev Military District: for lack of technical communications...*
  - *Body (`OV_TRAIN` + `OV_HOLD`, `g123..g438`):* Krivoi Rog sector (Ivanov's band of 55 sabres at Pokrovka, 20 versts SE of volost village Alferovo, pursued east toward Aleksandrovka by Verkhnedneprovsk uezd military commissariat detachment); Slavyansk sector (detachment of 1st Cavalry Regiment of the Separate Zavolzhskaya Red Hussar Brigade overtaking Pogorelov's band of 60 sabres at Novolyubovka, 25 versts NE of Liman station, at 04:00 on 10 November: 14 bandits sabred, 29 horses, saddles, rifles, and sabres captured); Lugansk sector (6 November battle with Fedorov's band by 3rd Squadron, Cavalry Regiment, Don Division near `[?Knyazhev]`, 35 versts N of Lugansk: 6 bandits sabred).
  - *Ending (`AM_TAIL`, `g439..g597`):* Cavalry regiment continues searching the area of Stanitsa Luganskaya to round up dispersed remnants of the band; in the Slavyansk sector, reports are confirmed that Ataman `[?Donchenko]`, who had earlier surrendered to Soviet authorities, crossed back over to the bandits during the 8 November engagement near `[?Shandryholove]`; no reports on `[?Petrenko]`'s band (`27->28` slip in `g536` + `36` for `63`, identified by Lasry); conclusions noting activity of Ivanov's band in the `[?Krivoi Rog]` sector (`-рогском` in `g562..g564`); outgoing number `3988`; signed by Chief of Operations Directorate, Staff of Troops of `[?Ukraine and Crimea]`, `[?Ma...rov]`, and for the Military Commissar, `[?Sokolov]`.
- **Catalogue `9593` (collated, 12–13 November 1921, Kharkov to Sevastopol, `W 129`, no. `1155` secret):** Wire communications are damaged; operational and intelligence reports must be sent by radio; asks why yesterday's evening and today's morning reports were not sent by radio; signed by `[?Chief of Staff of Armed Forces of Ukraine and Crimea]` `[?Sollogub]` (Nikolai Sollogub) and Military Commissar `[?Shlei...]` (division credited to George Lasry).
- **Polish-only companions (`657_1_p117`, `10644`):** 24th Rifle Division operational summaries (`no. [3]649/op`, where the 3 is restored from a changed figure, and `no. [?]676/op`, where the thousands figure is lost) from Ladyzhino / Bubnovka; no American copies found across all frames of M316 rolls 46–47. `657_1_p117`: the sector of the 72nd Brigade is quiet; on the `[?tenth]` of November a platoon of the `[?2]14th` Regiment took the leader of a band at a village meeting in Bubnovka; the band had robbed `[?peasants]` on the night of the `[?ninth]`. Before 1 January 2027 these notes gave the night of the 7th or 8th and the numbers 1649 and 1676.

## Restored stretches of `657_1_p117` and `10644` (1 January 2027, issue #5974)

Tarruck Wheeler, with Claude (Anthropic), proposed a reading for 13 damaged stretches. In most of them one wrong marker had shifted every letter up to the next marker. We decoded all of them again with our own code, from `key.tsv` and the transcriptions: each comes out as he writes it, with the changes he lists and no others. The key is unchanged.

| text | stretch | typed, then read as | counted? |
|---|---|---|---|
| `657_1_p117` | спокоино десятаго | 36 → 86 (marker) | no |
| | двести | 47 → 49 (marker) | no |
| | четырнадцатаго полка стоящим | 47 → 74 (marker), 97 → 07: both on the second sheet | **yes** |
| | девятое | 09 → 02 | no |
| | сводка нр три | 09 → 02 | no |
| | шестьсот сорок девять | 38 → 88, 23 → 27, 88 → 78 | no |
| | бандит житель с Бубновка | 50 → 53, 77 → 76 (marker), 68 → 69, 16 → 10 | no |
| | поимке | 54 → 53 | no |
| | нр три т[ысячи] | 73 → 74 (marker), 88 → 89 | no |
| | двадцать четыре Дулов | 87 → 97 (marker), 89 → 99, 58 → 59, 43 → 48 | no |
| `10644` | чк состояние | 45 → 35 (marker) | no |
| | дорог прежнее | 97 → 96 (marker), 58 → 59, 49 → 44 | no |
| | военком | 70 → 75 | no |

- **The rule.** A word counts when each of its figures stands on one of the sheets of the same message (the rule used for `krym1920`). So к, двадцати and Бубновка (found by him in issue #5830) and четырнадцатаго, полка and стоящим count: 56 of 96 (четырнадцат and ого became one word). четырнадцатаго takes 74 from the second sheet and 77 from the first. `texts/657_1_p117/collation.tsv` lists the five groups.
- **Not counted.** The other words need a figure that stands on no sheet. They are shown in brackets in the reading. They make the report readable from the quiet sector to the robbery and the earlier report.
- **Row 13 (marker 35)** gains no exact run: its run in `10644` (чксостоян) starts from a changed marker.
- **Dulov.** д, у, л and в are exact, о is from a changed figure.
- His control: each telegram shuffled 2,000 times, the best shuffled fit never under 6 wrong figures, the real text 0 to 4. We did not run it again. He looked at the changed groups on the scan; the archive's site could not be reached in the review.

## Transcription doubts

- `9594 g345 / B:L35.4 (953649)` (NARA M316 r47 f0185–0187 vs CAW `g223`) - read: `953649`; checked: image, decode, transcription; blind Pass 1–2 read darkened `3` on top copy `0185` as `5` (`955649`), but 3x zoom on carbon impressions `0186` and `0187` shows a clear rounded-top `3` agreeing with Polish CAW `g223 = 953649` (`зарубленными`).
- `9594 g516 / B:P2L01.2 (809544)` (NARA M316 r47 f0188–0190) - read: `809544`; checked: image, decode, transcription; blind Pass 1 read `609544` and blind Pass 2 read `809544`; 3x zoom across all three impressions `0188–0190` shows a closed upper oval matching `8` in `858181` directly below it (`<80:r16>время боя`).
- `9594 g586 / B:P2L08.5 (759610)` (NARA M316 r47 f0188–0190) - read: `759610`; checked: image, decode; all three impressions clearly print `6` (`759610`), not `5`, so the figure is kept unchanged and `[?укркрыма]` stays a hole.
- `9594 g589 / B:P2L08.8 (0799?3)` (NARA M316 r47 f0188–0190) - read: `0799?3`; checked: image, decode; fifth digit is genuinely overstruck/illegible on all three impressions (`[?ма...ров]`, kept masked).
- `9594 g596..g597 / B:P2L09.5..6 (489 881)` (NARA M316 r47 f0188–0190) - read: `489 881`; checked: image, decode; split 3+3 with a space on the typescript (if joined, `48 98 81` at `r=20` decodes to `лов` = `Соколов`); kept unmerged and counted as a hole (`[?соколов]`).
- `657_1_p117 g113 (618978)` (CAW PDF p. 118 L3 pos 6) - read: `618978`; checked: image, decode; 3x native RGB zoom shows Cpl. Szenajch's baseline loop plus faint top stem dot of `6` (`четыре тире семь`).
- `9593 g19 (276936)` (CAW PDF p. 47 L1 pos 8 vs NARA M316 r47 f0191 `M3L03.6`) - read: `276936`; checked: image, decode, transcription; confirmed both by 3x native RGB colour zoom on CAW (reddish-brown foxing spot next to flat-top `3`) and verbatim on NARA frame `0191` (`276936`, `оперативныя`).
- `657_1_p117 g107 (636404 vs 632404)` (CAW PDF p. 118 vs Copy 2 p. 120) - read: `636404` on Copy 1, `632404` in the count since 1 January 2027 (`collation.tsv`); checked: image, decode, transcription; Copy 1 writes unmapped `64` (`[?бубновка]`), Copy 2 writes `24` (`к` at `r=15`).
- `657_1_p117 g219 (2748?6)` (CAW PDF p. 118 L14 pos 4) - read: `2748?6`; checked: image, decode; incomplete fifth stroke before sign-off, kept masked.
- `657_1_p117 g13 (036230 vs 536230)` and `g15 (985076 vs 885076)` (CAW PDF p. 118 vs Copy 2 p. 119) - read: Copy 1's figures; checked: image, decode, transcription; with Copy 2's figures the key gives `к` and `двадцати` (`к двадцати одному часу`) where Copy 1 gives `?` and `дваджати`. Since 1 January 2027 both words are counted with Copy 2's figures, like бубновка.
- `657_1_p117 g89 (472477 vs 742470)` and `g94 (970136 vs 070136)` (CAW PDF p. 117 vs Copy 2 p. 119) - read: `742477`, `070136` in the count (`collation.tsv`); checked: image (by Tarruck Wheeler, issue #5974), decode, transcription; 74 and 07 stand on Copy 2, 77 on Copy 1; the key gives четырнадцатаго полка стоящим.
- `657_1_p117, Copy 2 (texts/657_1_p117/copy2_p119.txt)`: **corrected on 31 December 2026.** Tarruck Wheeler compared the file with the scan (issue 5830) and found that its closing part gave Copy 1's figures in most places where the two copies differ, that the middle was missing, and that a Polish sentence and a time (04:30) in its heading are not on the sheet. We compared PDF pp. 119-120 again, figure by figure, and every point is right. The error was ours: the second reading of these pages was called blind, but it had been filled in from Copy 1. No word count used the wrong figures. We then compared the whole of `9593` (71 groups, PDF pp. 46-47) and 71 groups of `9594` (PDF pp. 47-48) with the scan and found no difference. A model made these comparisons; no person has checked them.

## Remaining gaps

- `Catalogue 9594 (collated, 55 holes) and catalogue 9593 (collated, 12 holes) caused by reception dropouts, typed dots, 3+3 splits, duplicated line, or sender/wireless slips verified on all surviving scans` - blocker: illegible; every remaining hole is audited in [`gaps.tsv`](gaps.tsv) (`67` rows total: `55` in `9594`, `12` in `9593`). Where only Witness B covers the opening or ending, all three carbon impressions (`0185–0187`, `0188–0190`, `0191`) agree on the printed defects; where both A and B overlap, surviving holes are shared sender or wireless errors printed clearly on both sheets.
- `Catalogue 9594, unverified micro-toponym Княжев (g418..g420)` - blocker: needs-physical-access; sharp identical figures on both A and B decode to `княжев` (~35 versts north of Lugansk), kept uncounted pending a period 3-verst military-topographic sheet of Starobelsk/Lugansk uezds.
- `Companion 657_1_p117 (56/96 = 58.33%, 40 holes) and catalogue 10644 (10/38 = 26.32%, 28 holes)` - blocker: illegible; heavy radio interference (`qrm`) and damaged groups; most holes need a figure that stands on no sheet, and the end of `657_1_p117` is lost (`words.tsv` has a note on each); an exhaustive image-verified check of all six-figure wires across M316 rolls 46–47 (`2,880` frames) found zero American copies of either wire.
- `Weak row marker 35 (row 13) and weak alphabet letters ф (place 19) and щ (place 24)` - blocker: no-key-material; row marker `35` has `2` full clean runs (`657_1_p117 g110 четырет`, `9593 g90 укрк`) plus `1` partial run (`657_1_p117 g65 адыспок|штнстикх`, `< 3` full clean runs, though confirmed in Lasry's published key), while `ф` and `щ` remain on `2` exact words (`алферова`, `федорова`; `мощная`, `сообщить` plus `стоящим`) with zero new clean runs in the American sections.

## Escalation

- [x] siblings — Audited all `2,880` frames of NARA M316 rolls 46 and 47 (plus rolls 45 and 48) directly from OCR and verified images of every six-figure intercept (`047-0185..0193`, `047-0405`, `047-0408`), confirming `0185–0190` = `9594` and `0191–0193` = `9593`, and confirming zero American copies of `657_1_p117` or `10644` (`0405`/`0408` are a separate naval cipher wire `Nr 1036/SHF` = `CAW 8525`/`NARA 12069`). Also searched `12,352` indexed CAW pages and 26 other Sept 1921–Mar 1922 six-figure intercepts.
- [x] clear-pages — Verified no Polish Cipher Bureau translation or interlinear decipherment of the six-figure bodies exists in `I.301.8.657/1` or `4,094` Bureau dossier rows, and no cleartext decipherment accompanies M316 frames `0185–0191`.
- [x] known-keys — Screened all four telegrams against 251+ Polish Cipher Bureau tables (`I.301.8.631/1-5`) and published 1920–1922 Soviet keys before extending Tarruck Wheeler's base key (`rak1921no98`, issue `#4516`).
- [x] print — Searched *Dokumenty vneshnei politiki SSSR*, `docs.historyrussia.org`, Nowik, Pepłoński, and Civil War literature; documented George Lasry's (`ww1ciphers.com/m/9896`, `/m/9897`, `/m/9900`) and Mark Vladimir Prizmic's (`doi:10.5281/zenodo.25707517`) December 2026 prior online solutions of the American frames.
- [x] key-rebuild — Rebuilt all 19 added row markers and 3 open alphabet places strictly on the Polish training two-thirds, re-audited all 29 rows and weak letters across the full collated 1,008-group corpus (`61, 04` newly fixed; `35, ф, щ` remain `weak`).
- [x] retry — Collated `9594` (`597` groups) and `9593` (`101` groups) group by group (`collation.tsv`), re-inspected every disputed digit across all three NARA carbon impressions (`0185–0187`, `0188–0190`, `0191`), audited all 67 remaining holes (`gaps.tsv`), and verified 100% deterministic replay via `replay.py --check` (that program is now `replay_first_count.py`, see below).

## Reproduction and disclosure

```sh
PYTHONDONTWRITEBYTECODE=1 python3 replay.py
PYTHONDONTWRITEBYTECODE=1 python3 controls.py --check
```

`replay.py` was written new for the count of 1 January 2027. The program of the first count is kept as `replay_first_count.py`: `controls.py` uses it, and its own check asserts the counts of 30 December 2026. We did not run it or `controls.py` again. `controls.tsv`, `validation.tsv` and `texts/657_1_p117/decryption.txt` still use the first sheet alone; `decryption_both_copies.txt` is the output with both.

AI disclosure: AI models (Google Gemini, Anthropic Claude) performed the blind native-scan transcriptions of both Polish and American images, group-by-group collation, training-set key extension, statistical controls, internal model review, and packaging under Craig Vander Galien's direction. All model reviews are internal; no person has checked the figures or the readings.

Credits: Tarruck Wheeler with Claude (check and full transcription of Copy 2 of `657_1_p117`, 31 December 2026; restored stretches of `657_1_p117` and `10644`, issue #5974, 1 January 2027; CC BY 4.0); George Lasry (`lasry`, `prior solution`, Dec 2026, full 29-row key and readings of both telegrams on NARA M316 roll 47 frames `0185–0189` and `0191`, `ww1ciphers.com/m/9896`, `/m/9897`, `/m/9900`, including the `9593` signature division `наштаукркрыма Сологуб, военком Шле[…]` and `9594` `Наштаорво`/`Пет[р]енко`); Mark Vladimir Prizmic (`prizmic`, `prior solution`, 28 Dec 2026, partial reading of frame `0185`, `doi:10.5281/zenodo.25707517`); Tarruck Wheeler (`tarruckwheeler`, `key or decipherment used`, [issue #4516](https://github.com/dbourdeau/cyphersolver/issues/4516), sliding-strip system, 29-number strip, 26 letters, and first 10 row markers); Polish radio monitoring stations preserved in CAW-WBH (`caw-wbh`) and the Polish Cipher Bureau (`polish-cipher-bureau-1920`, four-figure address gloss on `p. 119`); US National Archives (`NARA RG 59, M316 roll 47`, NAID `604709981`); Daniel Bourdeau (`bourdeau`, catalogue entries `9594`, `9593`, `10644`, `12703`, `12704`); Craig Vander Galien (`vandergalien`, Polish reception of `9594` and `9593`, fuller collated text of `9594`, independent 19-row key verification on the Polish sheets, and decoding of the two Polish-only companions).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station RAK to Station HG, 15 November 1921](https://www.ww1ciphers.com/m/15581). 59% of the words of his text stand without brackets. Our own key on our own transcription gives 3% letter for letter. State kept.
