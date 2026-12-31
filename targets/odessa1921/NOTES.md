# Odessa–Moscow–Sevastopol Five-Figure Cipher `21845` (Catalogue `12057`), May–June 1921

- **Status:** read in part (`101` of `143` strict unedited cipher words read, `70.63%`, across `3` radiograms: `29/41`, `42/66`, `30/36`; `98/143 = 68.53%` before collating Wire no. 67 with its Polish copies; `101/138 = 73.19%` excluding `5` single-cell half-group pads before `STOP`; key `partial`)
- **Method:** `read after matching with key from external sources` (Polish Cipher Bureau solved-key sheets of 22 July 1921: [CAW-WBH I.301.8.631/4 p. 85](https://web.archive.org/web/20200703131815id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_4.pdf#page=85) and [I.301.8.631/3 p. 53](https://web.archive.org/web/20200703141720id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_3.pdf#page=53))
- **Archive:** NARA RG 59, Central Decimal File 861.00, microfilm `M316` Rolls `042`–`043` (Frames `042-0867`, `042-1262`, `043-0581`), collated for Wire no. 67 with five Polish Hughes-tape copies in [CAW-WBH I.301.8.658/2 pp. 5–12](https://web.archive.org/web/20200703143237id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_658_2.pdf#page=5)
- **Correspondents:** Mikhailov / Leonidov (Odessa) → Berg (`Denezhny 5`, Moscow) and Klevtsov for Andreev (`Nakhimovskaya 40`, Sevastopol)

---

## 1. Outside key and cipher mechanism

This target is **solved with an outside archival key**, not broken ciphertext-only. The Polish Cipher Bureau solved the five-figure syllabic table **`21845`** by `22 July 1921` and entered it twice in its solved-key books:

- **Copy A:** [CAW-WBH I.301.8.631/4, p. 85](https://web.archive.org/web/20200703131815id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_4.pdf#page=85) (folio `385`, headed `„21845”`, `"msk" / "Sew"`, `Rozwiązany 22/VII. 21.`): *"1. Grupa na początku „21845” oznacza godło i wskaźnik[...]. 2. Wyrzuca się cyfrę środkową każdej grupy. 3. dla czytania zestawia się po kolei w sposób następujący np: 74[2]59 = 79 45 i t. d."*
- **Copy B:** [CAW-WBH I.301.8.631/3, p. 53](https://web.archive.org/web/20200703141720id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_3.pdf#page=53) (folio `253`, entry `20.`, `Godło szyfru 21845`): *"1) Grupa na początku 21845 oznacza godło szyfru. 2) Wyrzuca się liczbę środkową każdej grupy. 3) Dla czytania zestawia się pierwsza z piątą i druga z czwartą."*

Every five-figure group `d1 d2 d3 d4 d5` drops null `d3` and extracts two two-digit coordinates `(d1 d5)` and `(d2 d4)` into the 10×10 Russian syllabic/letter grid (`key.tsv`, `95` active cells across the two Bureau copies; cells `32, 44, 63, 98` blank on both sheets; cell `06` struck out `~~но~~` on `631/4` p. 85 and blank on `631/3` p. 53). Wire `043-0581` opens with dual indicator `13130 21845` (routing prefix `13130` plus active table `21845`) and decrypts throughout in table `21845`.

Strict word counts use **Bureau-attested values only** (values written on either `631/4` p. 85 or `631/3` p. 53, including stacked `96 = си/сы`, `07 = вы/по`, `60 = ми/я/а`, `26 = бо/и`, `23 = ке`). Both Bureau sheets clearly write **`по`** in cell **`71`** (even though the texts want `му` four times — and a contemporary Polish codebreaker pencilled `му` above `78351` on `658/2` p. 5); cell `71` stays `по` and every word requiring `71=му` stays a hole. Struck/blank cell **`06`** likewise stays unresolved (`[06]`).

---

## 2. Wire no. 67 (`042-0867`): May 1921 Polish translation and collation of five Polish copies

**Wire no. 67 (`042-0867`) is NOT an unread wire.** A contemporary Polish Cipher Bureau translation from May 1921 survives in [CAW-WBH I.301.8.658/2, p. 4](https://web.archive.org/web/20200703143237id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_658_2.pdf#page=4) (folio `142`, dossier `1979`, `Dow. Frontu Ukraińskiego / Ref. radio-wywiadu`, `Wysyłająca stacja: Mikołajów`, `Odbiorcza: Moskwa`, `Data przyjęcia: 19/V 1921 r.`):

> *"Moskwa Dyżurny 5. Bergu. Zaczęły przypływać statki. Dzisiaj przybyły bułgarski i włoski statki. Przyjechało kilka towarzyszy i delegat bułgarski na kongres. Według dawniejszego adresu depeszę otrzymuję niepunktualnie. Proszę adresować depesze podług następującego adresu: Odessa Ludowy Komisari[at] do Spraw Zagranicznych. Leonodowy. Przy tem........ Leonidow L 87."*

Five Polish Hughes-tape intercept copies of Wire no. 67 follow on `CAW-WBH I.301.8.658/2` pp. 5–12 (`texts/042-0867/polish_copies.txt`): **P1** (p. 5, folio 143, `plt rdtel nr 7`, ppor. Majewski, 19 May 17:30, from slot 4 onward, carrying pencil codebreaker glosses `высы лаи те вы следу ще му` and `с прие том михаи[ло]в`), **P2** (p. 6, folio 144, 2nd Army, kapr. Zieliński, 20 May 04:26, tail from slot 62), **P3** (pp. 7–8, folios 145–146, Grodno station no. 6, kapr. Marciniak, 19 May 09:50, from slot 8), **P4** (pp. 9–10, folios 147–148, Lwów fixed station, st.m. Dułyk, 19 May 09:46, complete), and **P5** (pp. 11–12, folios 149–150, Lwów fixed station, sierż. Jurkiewicz, 20 May 04:18, complete).

Collating `NARA M316-042-0867` (`texts/042-0867/m316_raw.txt`) against all five Polish copies (`texts/042-0867/collation.tsv`), changing a figure **only** where Polish copies show a clean figure, mends **five M316 corruptions** and rescues **three strict words**:

| Slot | M316-042-0867 | Collated figure | Shown by Polish copies | Effect |
|---:|---|---|---|---|
| `0` (ind) | `2{1/7}845` | `21845` | P4 (`p. 9`), P5 (`p. 11`) | Resolves overstruck indicator |
| `3` | `11495` (`15=ки`) | `11492` (`12=ри`) | P4 (`p. 9`), P5 (`p. 11`) | Mends **`прибывать`** (strict) |
| `16` | `023244` (6 digits) | `02324` (`04=с, 22=к`) | P1 (`p. 5`), P3 (`p. 7`), P4 (`p. 9`), P5 (`p. 11`) | Mends **`болгарский`** (strict; with `05365=ии`) |
| `20` | `309{6/8}1` | `30941` (`31=н, 04=с`) | P1 (`p. 5`), P4 (`p. 9`), P5 (`p. 11`) | Mends `нс` inside `[?итальянский]` (word remains hole due to missing `и-` and `26152=кп` on all 6 copies) |
| `78` | `536{5/3}6` | `53616` (`56=и, 31=н`) | P1 (`p. 5`), P2 (`p. 6`), P3 (`p. 8`), P5 (`p. 11`) | Mends **`Наркоминдел`** (strict) |

This lifts `042-0867` from `26/41` (`63.4%`) on M316 alone to **`29/41` (`70.7%`)** collated (`29/38 = 76.3%` excluding the 3 pre-STOP half-group pads `ре`, `за`, `ду`), while restoring `С приветом Михайлов` left blank (`Przy tem........`) in the May 1921 Polish translation. Every other slip in `042-0867` (`06359`, `26152`, `конгрес`, `03390`, `адресс`, `перемени`, `следюще-`) stands identically across all American and Polish copies and therefore originated in the Soviet transmission itself.

---

## 3. What is in the figures vs outside historical knowledge

- **Directly in the decoded ciphertexts:** `043-0581` names the Romanian Communist Party (`румынс[к]ой компартии`), the Comintern (`Коминтерном`), party assignments (`партийные поручения`), Neichev (`Нейчева`), and Max (`Макс`). `042-0867` reports arriving comrades and a singular `делегат от Болгарии на конгрес[с]`, signed `Михайлов` (`Leonidow`), giving `Одесса, Наркоминдел, Леонидову`. `042-1262` names `Соболевского`, `Казимир`, `Андрееву`, `Леонидову`, an immobilized yacht to be towed, and Armenians unwilling to wait any longer in Odessa (`63352[2]=35=х` is a pre-STOP half-group pad, not `"for them"`).
- **Outside historical knowledge (NOT in the cipher figures):** That **`Denezhny 5` (`Денежный переулок, 5`, Moscow)** was the house of the **Communist International** (the former Berg mansion used by the Comintern / OMS under Pyatnitsky) comes from outside historical knowledge, not from the figures. In the telegram headers (`MOSKWA DENEJNY 5 PERGU` / `BERGU`), `Bergu` is Russian dative singular (*"to Berg"*, a recipient name or cover-name at Denezhny 5), not an architectural label.
- **Uncertain coreference and proposal for cell `06` in `043-0581`:** Because cell `06` is struck (`~~но~~`) on `631/4` p. 85 and blank on `631/3` p. 53, `[06]` stays unresolved in the key and strict word count (`[06] лидер румынс[к]ой компартии ...` and `В Одессе [06] уже давно здесь имел некоторые партийные поручения`). As proposed in the maintainers' review of PR #5366, **`он`** ("he") for cell `06` fits both places grammatically and contextually — *«Он лидер румынской компартии, командирован в Одессу Коминтерном»* (referring back to Neichev, matching masculine singular *командирован*) and *«В Одессе он уже давно здесь имел некоторые партийные поручения»* (matching masculine singular *имел*) — recorded here as a proposal only and not added to the key or strict count without an archival witness.

---

## Transcription doubts

- `slot 0 (2{1/7}845)` (`042-0867`, M316 L01 g01) - read: `21845`; checked: image, decode, transcription; M316 overtypes 1 and 7, while Polish copies P4 (`658/2` p. 9) and P5 (`658/2` p. 11) print clean `21845` matching the Bureau key sheet.
- `slot 3 (11495)` (`042-0867`, M316 L01 g04) - read: `11492` (collated); checked: image, decode, transcription; M316 clearly types `11495` (`пкибывать`), while Polish copies P4 (`658/2` p. 9) and P5 (`658/2` p. 11) print clean `11492` (`прибывать`).
- `slot 16 (023244)` (`042-0867`, M316 L02 g06) - read: `02324` (collated); checked: image, decode, transcription; M316 appends an extra light `4`, while four Polish copies (P1, P3, P4, P5) print clean five-digit `02324` (`болгарский`).
- `slot 20 (309{6/8}1)` (`042-0867`, M316 L02 g10) - read: `30941` (collated); checked: image, decode, transcription; M316 overtypes `6/8`, while P1, P4, and P5 print clean `30941` (`нс`; word still stays a hole due to `26152`).
- `slot 78 (536{5/3}6)` (`042-0867`, M316 L08 g01) - read: `53616` (collated); checked: image, decode, transcription; M316 overtypes `5/3`, while P1, P2, P3, and P5 print clean `53616` (`Наркоминдел`).
- `d5 of 6591?` (`042-1262`, M316 L04 g02) - read: `?`; checked: image, decode; 5th figure is overtyped `6/5` (`65915` gives `отправке`, `65916` gives `отжаравке`), kept masked as `?` and counted as a hole (`alternatives.tsv`).
- `d2 of 0?824` (`043-0581`, M316 L03 g07) - read: `?`; checked: image, decode; 2nd figure is heavily overtyped `2/3`, kept masked as `?` and counted as a hole (`[?румынской]`).
- `d1 of ?3433` (`043-0581`, M316 L04 g03) - read: `?`; checked: image, decode; 1st figure is overtyped `8/5`, kept masked as `?` and counted as a hole (`[?командирован]`).
- `d5 of 38241` (`043-0581`, M316 L04 g11) - read: `1`; checked: image, decode; 4x zoom shows the M316 typist typed interlinear `I` (`1`) directly above the `0` of `38240` (giving `38241` = `Коминтерном`; raw `38240` recorded in `alternatives.tsv`).
- `d2 of 26458` (`043-0581`, M316 L07 g09) - read: `6`; checked: image, decode; 4x zoom confirms the rounded upper dome of `6` (matching `55946`) rather than the flat top bar of `5`, giving strict `отправлен`.

## Remaining gaps

- `Bureau table 21845 cell 71 (по on both sheets) and struck/blank cells 06 and 63` - blocker: no-key-material; both `631/4` p. 85 and `631/3` p. 53 record `по` in cell `71` (where the wires want `му`), leave `63` blank, and strike/omit `06`, leaving `[?поэтому]`, `[?прежнему]`, `[?следующему]`, `[?сообщаю]`, and `[06]` x2 uncounted.
- `042-0867, sender slips present across all six American and Polish copies and three pre-STOP half-group pads` - blocker: illegible; `06359`, missing `[?и]` + `26152`, `конгрес`, `03390`, `адресс`, `перемени`, `следюще-`, and pads `ре/за/ду` appear on every surviving witness.
- `042-1262, two typed dot lacunae (24 dots and 19 dots), four-group damaged closing span, overstrike 6591?, and isolated slips` - blocker: needs-physical-access; only the NARA M316 sheet is known, with lost text in two dot runs, an unparsed 4-group tail, and no duplicate Polish intercept found in CAW.
- `043-0581, overstrikes 0?824 and ?3433, missing д in О[д]ессу, and orthographic выздоравлении` - blocker: illegible; physical overtyping and sender slips on the unique NARA M316 copy leave 4 non-table holes alongside the two `[06]` occurrences.

## Escalation

- [x] siblings — Checked all wires in Catalogue `12057`, separated Table `13130` wires (`042-0868`, `660/5` p. 29) into `proletarij1921`, collated all five Polish copies of Wire no. 67 (`CAW 658/2` pp. 5–12), searched 78,968 local CAW OCR and transcription files for shared five-figure groups (zero further copies of `042-1262` or `043-0581`), and tested two further Nikolaev–Denezhny 5 wires (`M316-044-0195` and `M316-045-0244`) on blind train slices under both tables and all 120 drop-1-of-5 rules (clean negative; `M316-044-0195` has 3-digit structure `IC=23.56`).
- [x] clear-pages — Inspected `CAW 658/2` p. 4 (finding and quoting the May 1921 Polish translation of Wire no. 67) and adjacent folios of `631/3` (pp. 51–54), `631/4` (pp. 84–87), and `660/5` (pp. 27–31); no translation exists for `042-1262` or `043-0581`.
- [x] known-keys — Matched directly to both Polish Cipher Bureau sheets for `21845` (`631/4` p. 85 and `631/3` p. 53) and confirmed `043-0581` uses `21845` rather than `13130`.
- [x] print — Searched Polish and Russian diplomatic editions, `PRINT_INDEX.tsv`, and exact Russian and Polish phrase queries; none of these three radiograms was found in print.
- [x] key-rebuild — Audited all 100 cells across both Bureau sheets; per strict outside-key rules, unattested cells (`06`, `63`) and `71=по` are not overwritten from context.
- [x] retry — Re-audited every disputed figure, overstrike, and interlinear correction on 4x native RGB scan crops and verified contiguous cell-to-word alignment via `replay.py` and `docs/_replay.py --check`.

## Reproduction and disclosure

Run from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 targets/odessa1921/replay.py
PYTHONDONTWRITEBYTECODE=1 python3 docs/_replay.py odessa1921 --check
PYTHONDONTWRITEBYTECODE=1 python3 targets/odessa1921/ru_validate.py
PYTHONDONTWRITEBYTECODE=1 python3 targets/odessa1921/ru_validate.py --control
PYTHONDONTWRITEBYTECODE=1 python3 docs/_check_profile.py odessa1921
PYTHONDONTWRITEBYTECODE=1 python3 docs/_check_reading.py odessa1921
```

AI disclosure: AI models (Claude, Gemini) were used for blind double-pass scan transcription, Polish copy collation, internal review, statistical controls, and packaging. Credits: Polish Cipher Bureau (`polish-cipher-bureau-1920`, July 1921 key table `21845` and May 1921 Polish translation of Wire no. 67); Craig Vander Galien (`vandergalien`, transcription and packaging); Daniel Bourdeau (`bourdeau`, Catalogue `12057` and `wbh_x3` key-book cross-reference).
