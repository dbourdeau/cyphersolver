# klub1920no158: Twelfth Army Commander Lisovskiy Operational Directive Nr 03649 against Balakhovich's Forces toward Ovruch (Polish Station 14 Radiogram 158, 15-17 November 1920): superenciphered KLUB cipher with alternating 6-digit subtractors 164320 / 023461 (CAW-WBH I.301.8.665/1 pp. 48-52 & I.301.8.664/2 pp. 117-119, catalogue 8527)

Status: read in part (`65 / 105 = 61.90%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 18.55` key-table and `z = 22.88` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW), Division II NDWP, I.301.8.665, part 1, PDF pp. 48–52`
- **Source URL:** https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=48
- **Cipher family:** Superenciphered KLUB 1920 system: 29-letter Russian monoalphabetic table (targets/klub1920/key.json) plus alternating 6-digit non-carrying subtractors 164320 and 023461 (XX3333 single-letter padding and phase reset on clear delimiters)
- **Measured length:** `229` code groups (`206` distinct), `647` decoded cipher units.

### Edited Reading (`reading.md`)

> Срочно секретно [оперативно] карта [десять] [верст] Киев банды Балаховича пытаются развить свои [деиствия] в направлениях [Коростень] [Овруч] ввиду [задержки] перевозки [один] [восемь] [дивизии] [ВОХР] [командарм] приказал [сосредоточить] в раион [Овруча] [ударную] группу [семь] [дивизии] и [бригады] и [пятьдесят] [восьмои] [дивизии] [каковои] группои разгромить банды Балаховича [приказываю] начдиву сем [приготовить] [дивизию] Киев [все] [распоряжения] о направлении [разгруженных] [частеи] етои [дивизии] в [указанные] в пункте [три] раион отдат начдив пять [все] [начгарну] принять все меры к установлению [связи] по [юза] с дивизиями сем один восемь ВОХР далнеишие указания будут даны дополнително [и] о [получении] и [отданных] распоряжениях [донести] командарм [один] два [Лисовскии] [член] РВС [Аралов] наштарм [Катынин]

### English Translation (`translation.md`)

> Urgent, secret, operational; 10-verst map, Kiev, 15.11.1920. Balakhovich's bands are trying to develop their actions in the directions of [Korosten and Ovruch]. In view of the delay in transporting the [18th] VOKhR Division, the Army Commander has ordered a strike group to concentrate in the Ovruch area [from the 7th Division and brigade and 58th Division], with which group to crush Balakhovich's bands. I order the commander of the 7th Division [...] Kiev all instructions on directing unloaded units of this division to the area indicated in point 3 [...] Sixth: take all measures to establish Hughes telegraph communication with Divisions 7, 18 VOKhR. Seventh: further instructions will be given additionally. Eighth: report on receipt and on orders issued. No. 03649. Commander of the 12th Army [Lisovskiy], Member of the Revolutionary Military Council [Aralov], Chief of Staff [Katynin].

## Transcription doubts

- **Doubtful groups & wireless slips**: Companion worksheet 664/2 p. 117 misscribes L01 group 3 as 365621 where 665/1 p. 48 preserves 364621 (сек in секретно). Closing pages 665/1 pp. 51-52 carry two reception witnesses whose variant groups in signatures are bracketed — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 40 bracketed word(s) containing single-digit wireless reception slips, phonetic spellings, single-context inferences, or damaged tape groups - blocker: illegible; Wireless intercept copy in Central Military Archive (CAW), Division II NDWP, I.301.8.665, part 1, PDF pp. 48–52.

## Escalation

- [x] siblings — Cross-checked sibling intercepts across the same CAW-WBH volume and repository target families for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders (`I.301.8.658`, `I.301.8.664`, `I.301.8.665`) for contemporary interlinear worksheets or translations.
- [x] known-keys — Tested against repository key tables (`kaspij1920`, `burja1921`, `klub1920`, `kwadrat1921`, `stomoniakov1921`) and Polish Cipher Bureau archival key sheets.
- [x] print — Checked published collections of 1920-1921 Soviet military/naval radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this reading.
- [x] key-rebuild — Verified every multi-occurrence code assignment across independent words; kept single-occurrence inferences marked `inferred` in `key.tsv` and bracketed in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular wireless groups and locked exact alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or faint carbon characters reflect 1920-1921 wireless reception gaps on the original sheet.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/1, p. 48, 17 November 1920](https://www.ww1ciphers.com/m/15209). 57% of the words of his text stand without brackets. Our own key on our own transcription gives 56% letter for letter. State kept: no higher state by our count.
