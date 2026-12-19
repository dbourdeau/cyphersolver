# Kawalerja · Caucasus Front, 23 December 1920

Catalogue 8532 is the [station 14 reception](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=74) of the same telegram. The header gives 311/3549 and 132 groups. The footer dates receipt to 27 December at 21:10.

**Key recovered based on adjacent plaintext · read in part.** Mobilization telegram 3549/моб (relay serial 311) orders the recipients to expedite Front order 2480/сек on releasing Red Army men on indefinite leave, following the procedure in order 2553/сек. It asks them to acknowledge receipt. It does not establish that anyone was released.

[Russian reading](reading.md) · [English translation](translation.md) · [Group-by-group decryption](decryption.tsv) · [Key](key.json) · [Prior work and searches](PRIOR_ART.md)

The Polish Cipher Bureau broke the Soviet field cipher it called **Kawalerja** in 1920. **The Bureau had already deciphered this telegram.** A typed copy of the station 14 reception, [I.301.8.665/1, pp. 77–78](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=77), carries a Russian interlinear decipherment of the address, the order and the signatures. Craig Vander Galien reported it after the merge (PR #2166, issue #2328; Google Gemini located the copy). The edition below was made before it was seen, with the key rebuilt from the Bureau's other workings. No first decipherment is claimed.

The address names the chiefs of staff of the 11th Army and the troops of Te[r]ek oblast, the Dagestan oblast military commissar and probably the chief of staff of the Caucasian Labour Army. The last title breaks off at «Кавтрудово[…]». The date in cipher is 23 December. The clear header gives 24 December at 21:10 for transmission. The year follows from the file and the Caucasus Front heading in the signature block. Station and relay dates on the forms are later.

## The four receptions

CAW/WBH, Division II NDWP. Page numbers refer to the archived PDFs. Unless specified otherwise they refer to I.301.8.664, part 1.

- [Station 5, pp. 55–56](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=55), ink folios 54–55. [Typescript](transcription.txt), relay 642. The Bureau marked the repeated address run. Keeping the first occurrence gives the header count of 132 groups.
- [Station 11, pp. 108–111](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=108). [Manuscript](station11.txt). The [typescript, pp. 36–38](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=36), copies the same reception, including the jump from 266745 to 168376. It introduces further slips such as 3267247 for 327247. It has no separate vote.
- [Station 6, pp. 57–58](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=57). [Partial reception](station6.txt). The operator marks interference with *przeszkoda*. The parallel headed station 7 on pp. 59–60 repeats the operator’s name, time and many damaged groups. We used it for comparison only.
- [Station 14, I.301.8.665/1, pp. 74–75](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=74). [Manuscript, receipt 1020](station14.txt). The [catalogue](https://cyphersolver.com/solve/8532.html) sample belongs to A12–A13. The opening is 335291 256274. The stop after A25 and the turn from B65 to B66 fix the alignment.

The [collation](decryption.tsv) labels the 25 address groups A1–A25 and the 107 groups after *toczka* B1–B107. Each row gives the witnesses, their literal outputs at that position, the reception used, the selected group, additive, pairs and unedited letters. A dash means absent or set aside. A dot means no assignment. A field with an unclear digit or the wrong width gives ···. The six repeat rows and the alternative at B31 stay visible outside the count. The short fields of station 6 are aligned by the intact runs on either side. Their placement is approximate and no field depends on that reception alone.

Station 5 supplies the base text. We use whole station 11 groups where station 5 is damaged or the other reading fits the Russian word. For example, B22 gives цик against рик in приказа. These are editorial choices, not a majority rule. The four transcriptions retain the figures as received.

### Station 14 against the reading

All 132 groups align in order, without a gap or repeat. Of these, 119 match the adopted groups exactly, eight differ and five have a doubtful digit. The [collation](decryption.tsv) gives the figures and the unedited output of each reception. Station 14 preserves the five groups B9–B13 missing from station 11. It agrees with station 11 at B22 (рик in приказа) and with station 5 at B67–B68 (исе ктч). At B91 it supports the а before Бузников but cannot decide the word boundary.

| Slot | Station 14 | Adopted | Evidence |
|---|---|---|---|
| B33 | 387353 | 387352 | Stations 5, 6 and 11 give дро in дробь. |
| B51 | 384485 | 384475 | Stations 5 and 11 give дст in руководствуясь. |
| B59 | 084082 | 084582 | Stations 5, 6 and 11 give мпр across the word boundary. |
| B71 | 187171 | 187271 | Stations 5 and 11 give ени in получение. |
| B75 | 237666 | 236666 | Stations 5 and 11 give ите in подтвердите. |
| B77 | 337357 | 337375 | Stations 5 and 11 give нрт at the start of the number. |
| B95 | 334654 | 334652 | Stations 5 and 11 give нко in военком. |
| B107 | 284322 | 284421 | Stations 6, 11 and 14 give в··. Only station 5 gives во· at the end of неразборчиво. |

B107 is an editorial choice. The ending of the word favors station 5, while the other three receptions favor 284322. The last sign remains unresolved under either reading.

## Reading the Bureau’s key

The [interlinear extracts](glosses.tsv) from 287 and 288 on pp. 5 and 74 supply most of the table. Those dispatches concern cipher procedure. The glosses on pp. 34 and 40 supply ц and ж respectively. These are the Bureau’s earlier decipherments and serve only as key evidence. The table has 29 assignments, grade C from contemporary plaintext. A question mark in the extracts withholds that value. In the start column A means 034251 and B means 015243.

Subtract alternately as six-place integers. Begin with **034251** at A1 and again at B1. Take the remainder in pairs from the left. Thus 386761 − 034251 gives 35 25 10, or два. The pencil calculations on p. 56 fix both additives. 236481 − 034251 gives 20 22 30 (иян), and 156773 − 015243 gives 14 15 30 (лен). The apparent final 7 in 034257 is a misreading of the pencil. No change to the Bureau’s key is proposed.

The clear routing text, stop and station footer in the reading follow station 5. Blockquotes mark text enciphered on the wire. Spacing, punctuation and capitals are editorial. The table uses е for э and и for й. We retain those spellings and безсрочныи. Brackets mark emendations and doubtful letters. The English supplies routine prepositions omitted in the telegraphic Russian.

## How much reads

**53 of 59 cipher words are secure (89.8%).** The two bracketed address words, two repaired body words, the disputed staff title and one possible word at the very end count as holes. A25 belongs to the incomplete address word. The extent of the final mark is unknown, counted conservatively as one word. Clear text is excluded. We count тчк, нр and сек as written, without expanding them into extra words.

The unannotated body on p. 55, rows 5–11 (B1–B65, 195 signs), gives **29 exact words, two emended and none unread**. The last пят is counted once. Its soft sign falls at B66 and completes the second пять in 2553. The period arithmetic becomes visible later, at B72 (165544, епо). The end of the row count is an editorial boundary. Stations 5, 11 and 14 all give the same two slips before correction. This suggests a common source for them.

The key replay finds three changed letters, no silent differences and four unmapped signs. It counts the bracketed а at B91 as mechanically exact and excludes the final pair without a value. The stricter figure above counts both uncertainties against the share. The reassembled ending reads неразборчиво, literally “illegible”. We do not infer another person’s name from it.

## The Bureau's decipherment (pp. 77–78), checked 15 December 2026

Page 77 was opened from the archived PDF. Its header gives 311/3549, 132 groups, 24/12 21:10; page 78 has four further groups without glosses and the station 14 footer. The interlinear hand agrees with the edition on the addressees, the order, orders 2480 and 2553, the number 3549/моб and the names Бузников and Гельман. For the places the edition marks:

- the address ends «Кавтрудовои», with no further word;
- the hand writes «примите» and «руководствуясь»;
- before the surname it writes «наштакавказ фронт Н. Бузников», an initial where the edition has «фронт[а]»;
- after «неразборчиво» a dash follows and no further letter;
- at Те[р]области the letters at the line end were not settled here.

The sheet was not collated word for word, and the counts below are unchanged: they measure what the received figures give with the rebuilt key.

## Transcription doubts

- Station 14 address (665/1, p. 74) - read: 226653 056671 at A12–A13. Checked: image, decode, transcription. The descending stroke and loop of the third digit at A12 match the 6 beside it. The catalogue sample has 220653. Stations 5 and 11 both give 226653 (бла). Crossed strokes before A5 supply no extra group. Red ink crosses 33528? at A5 and the second digit of 3?4652 at A17 is ambiguous. Neither doubtful digit is supplied from the other copies.
- Station 14 body (665/1, pp. 74–75) - read: 3857?5 at the fold in B3, 1?5361 at B57 and 03734? at B100. Checked: image, decode, transcription. The initial 3 in B3 supports station 11 against station 5. A faint stroke at B57 and a heavily retraced final digit at B100 remain open. Even with that last digit unknown the second digit at B100 differs from 027344 in all three other copies.

- Worked examples (pp. 5, 34, 40, 74) - read: 31564? and 0854?1 on p. 5, 355663 on p. 34 and 385774 on p. 40. Checked: image, decode, transcription. The two unclear p. 5 fields contribute no pairs. The last two readings rest on written remainders 340420 and 351523. The latter fixes an overstrike. Neither ц nor ж is inferred from the order.
- Additives (pp. 55–56, 74) - read: 034251 and 015243. Checked: image, decode, transcription. The pencilled remainders on p. 56 settle the apparent 7.
- Repeat (p. 55, rows 2–3) - read: 356267 through 187652 once. Checked: image, decode, transcription. The repeated last group is 187632. Station 11 has one run ending 187652.
- Address (pp. 55, 108) - read: 335286, 056671, 265358 and 345486 at A5, A13, A16 and A23. Checked: image, decode, transcription. The manuscript yields над, сти, вое, руд. A7 needs station 5’s 457261 for ьна. A21 uses 085455 opposite the manuscript’s 0855455.
- A11 and A25 (pp. 55, 108) - read: 187652 and 232222. Checked: image, decode, transcription. Both give ецо where еро would require 187352, hence Те[р]области. Neither gives a usable final group.
- B3 (pp. 36, 55, 109) - read: 385755 in the manuscript and its typed copy. Checked: image, decode, transcription. It gives дек against station 5’s 285755, век.
- B8 and B49 (pp. 55, 109–110) - read: 266745 and 345456. Checked: image, decode, transcription. Stations 5, 11 and 14 have примиве and румоводствуясь. We read Прими[т]е and ру[к]оводствуясь.
- B9–B13 (pp. 55, 57, 109) - read: the five station 5 groups after 266745. Checked: image, decode, transcription. Station 6 preserves the passage in damaged form, including 187394 and 365756.
- B22, B38, B41 and B46 (pp. 55, 57, 109–110) - read: 327247, 317284, 137356, 318563. Checked: image, decode, transcription. Station 5 has 357247, 3177284, 356, 313563. Station 6 supports the last three manuscript readings.
- B31 and interference (pp. 57–58) - read: 088489 then 028488, with ?34784 and 125??? retained elsewhere. Checked: image, decode, transcription. Station 5 and the manuscript both have a single 088481. The isolated stroke after 18772 is shown as a bar.
- B52, B60 and B61 (pp. 37, 55, 57, 110) - read: 266465, 215653, 144356. Checked: image, decode, transcription. Station 5 has 266456, 225653, 14356. Station 6 gives 21553 then 144356.
- B67–B68 and B83 (pp. 37, 55, 110–111) - read: 234466, 057688 and 256693. Checked: image, decode, transcription. The manuscript looks like 234406 then 057?88. The typed copy gives 234406 then 057088. The last digit overtyped at B83 is clear in the manuscript.
- B91 and B98 (pp. 56, 58, 111) - read: 136363 and 118273. Checked: image, decode, transcription. Station 5 gives 336363 and 118272. Station 6 supports the latter manuscript field. The а in абу probably ends the title before Бузников. An initial remains possible.
- B105–B107 (pp. 56, 58, 111) - read: 146352, 329763, 284421. Checked: image, decode, transcription. The manuscript supplies збо рчи against 136353 and the overstrike 329963. Its last group 284322 agrees with station 6 but gives only в··. Station 5 gives во·. The remaining sign stays open.

## Remaining gaps

- Те[р]области, Прими[т]е and ру[к]оводствуясь - blocker: needs-physical-access. The received figures share the slips. The Bureau's interlinear (p. 77) writes примите and руководствуясь; only a clear outgoing copy would show what was enciphered.
- Кавтрудово[…] - blocker: needs-physical-access. Stations 5, 11 and 14 agree on the unusable 232222. The Bureau wrote Кавтрудовои and nothing after it; a clear original would decide whether a word is lost.
- наштакавказфронт[а] - blocker: needs-physical-access. The Bureau took the letter as the initial Н. of Бузников; the figures give а. A clear copy would settle it.
- Last sign - blocker: too-short. One unassigned pair cannot identify padding or a further letter.

## Escalation

- [x] siblings. Compared 287/288, the other worked messages on pp. 34 and 40, all four 311 receptions, the station 11 typescript and pp. 59–60.
- [x] clear-pages. Checked the nearby clear versions including pp. 43, 47–48 and 51. They concern different traffic. No clear outgoing 311 was located. The Bureau's own decipherment of 311 is on pp. 77–78 of I.301.8.665/1 (see above).
- [x] known-keys. Checked the Bureau’s own additives and letter pairs against the closing calculations. The January workings on pp. 24 and 31 use other additives. No second applicable key surfaced in the catalogue or DECODE.
- [x] print. Checked the Polish and Russian material in [Prior art](PRIOR_ART.md). Access to both Nowik volumes was limited to indexed results and snippets.
- [x] key-rebuild. Reconstructed each pair from the other sheets. Reset the phase at the clear stop. The damaged final groups give no basis for extending the table.
- [x] retry. Enlarged the uncertain fields and compared their readings against the manuscript and other copies. Disagreements are preserved in the collation.

## Reproduction and credit

From the repository root, run the following commands.

```sh
python targets/kawalerja1920/replay.py
python docs/_replay.py kawalerja1920 --check
python targets/kawalerja1920/validate_ru.py
python targets/kawalerja1920/validate_ru.py --control
```

The first command rebuilds the table, checks the complete collation and the Cyrillic reading, and verifies the [hashes](SHA256SUMS.txt) after removing carriage returns. The shared replay retains only Latin letters, so its adapter encodes each assigned letter by the two digits of its key pair mapped from 0–5 to a–f.

The shared validator has no Russian model. The adapter supplies a Cyrillic scorer built with the repository’s DenseLM and the [Russian Wikipedia corpus](../stomoniakov1921/NOTES.md) assembled by tttzqw with Gemini 4 Carbon. Credit to the Wikipedia contributors under CC BY-SA 4.0. It runs the standard order-four test on [all 396 pairs](validation.tsv) before any editorial changes. The four unmapped positions are gaps. Of the 29 assigned values, 26 occur here. The table check covers all 29. The real text passed and the shuffled negative control scored weak. This checks language structure, without testing priority or individual repairs.

Daniel Bourdeau catalogued receipt 1020. The Polish radio operators preserved these receptions. The Polish Cipher Bureau supplied the original solution. CAW/WBH made the scans available. Grzegorz Nowik’s work on Polish radio intelligence supplied historical context.

**AI disclosure.** Craig Vander Galien directed this edition. OpenAI Codex transcribed the material, reconstructed the key, collated the copies and prepared the reading, translation and scripts. Codex also collated the two sheets of station 14 against the existing reading. Claude Opus 5.5 conducted an internal review of the earlier edition against the scans and corrected the station 11 reading and address. A maintainer’s reading review is pending.
