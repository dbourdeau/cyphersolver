# Kawalerja · Caucasus Front, 23 December 1920

Catalogue 8532 is the [station 14 reception](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=74) of the same telegram. The header gives 311/3549 and 132 groups. The footer dates receipt to 27 December at 21:10.

**Key recovered based on adjacent plaintext · read in part.** Mobilization telegram 3549/моб (relay serial 311) orders the recipients to expedite Front order 2480/сек on releasing Red Army men on indefinite leave, following the procedure in order 2553/сек. It asks them to acknowledge receipt. It does not establish that anyone was released.

[Russian reading](reading.md) · [English translation](translation.md) · [Group-by-group decryption](decryption.tsv) · [Key](key.json) · [Prior work and searches](PRIOR_ART.md)

The Polish Cipher Bureau broke the Soviet field cipher it called **Kawalerja** in 1920. **The Bureau had already deciphered this telegram.** A typed copy of the station 14 reception, [I.301.8.665/1, pp. 77–78](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=77), carries a Russian interlinear decipherment of the address, the order and the signatures. Craig Vander Galien reported it after the merge (PR #2166, issue #2328; Google Gemini located the copy). The edition below was made before it was seen, with the key rebuilt from the Bureau's other workings. No first decipherment is claimed.

The address names the chiefs of staff of the 11th Army and the troops of Te[r]ek oblast, the Dagestan oblast military commissar and probably the chief of staff of the Caucasian Labour Army. The address ends with «Кавтрудовои». The date in cipher is 23 December. The clear header gives 24 December at 21:10 for transmission. The year follows from the file and the Caucasus Front heading in the signature block. Station and relay dates on the forms are later.

## The four receptions

CAW/WBH, Division II NDWP. Page numbers refer to the archived PDFs. Unless specified otherwise they refer to I.301.8.664, part 1.

- [Station 5, pp. 55–56](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=55), ink folios 54–55. [Typescript](transcription.txt), relay 642. The Bureau marked the repeated address run. Keeping the first occurrence gives the header count of 132 groups.
- [Station 11, pp. 108–111](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=108). [Manuscript](station11.txt). The [typescript, pp. 36–38](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=36), copies the same reception, including the jump from 266745 to 168376. It introduces further slips such as 3267247 for 327247. It has no separate vote.
- [Station 6, pp. 57–58](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=57). [Partial reception](station6.txt). The operator marks interference with *przeszkoda*. The parallel headed station 7 on pp. 59–60 repeats the operator’s name, time and many damaged groups. We used it for comparison only.
- [Station 14, I.301.8.665/1, pp. 74–75](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=74). [Manuscript, receipt 1020](station14.txt). The [catalogue](https://cyphersolver.com/solve/8532.html) sample belongs to A12–A13. The opening is 335291 256274. The stop after A25 and the turn from B65 to B66 fix the alignment.

The [collation](decryption.tsv) labels the 25 address groups A1–A25 and the 107 groups after *toczka* B1–B107. Each row gives the witnesses, their full-width subtractions before any padding is removed, the reception used, the selected group, additive, pairs and unedited letters. A dash means absent or set aside. A dot means no assignment. A field with an unclear digit or the wrong width gives ···. The six repeat rows and the alternative at B31 stay visible outside the count. The short fields of station 6 are aligned by the intact runs on either side. Their placement is approximate and no field depends on that reception alone.

Station 5 supplies the base text. We use whole station 11 groups where station 5 is damaged or the other reading fits the Russian word. For example, B22 gives цик against рик in приказа. These are editorial choices, not a majority rule. The four transcriptions retain the figures as received.

### Station 14 against the reading

All 132 groups align in order, without a gap or repeat. Of these, 120 match the adopted groups exactly, seven differ and five have a doubtful digit. The [collation](decryption.tsv) gives the figures and the unedited output of each reception. Station 14 preserves the five groups B9–B13 missing from station 11. It agrees with station 11 at B22 (рик in приказа) and with station 5 at B67–B68 (исе ктч). At B91 it supports the а before Бузников. The signature below helps decide the word boundary.

| Slot | Station 14 | Adopted | Evidence |
|---|---|---|---|
| B33 | 387353 | 387352 | Stations 5, 6 and 11 give дро in дробь. |
| B51 | 384485 | 384475 | Stations 5 and 11 give дст in руководствуясь. |
| B59 | 084082 | 084582 | Stations 5, 6 and 11 give мпр across the word boundary. |
| B71 | 187171 | 187271 | Stations 5 and 11 give ени in получение. |
| B75 | 237666 | 236666 | Stations 5 and 11 give ите in подтвердите. |
| B77 | 337357 | 337375 | Stations 5 and 11 give нрт at the start of the number. |
| B95 | 334654 | 334652 | Stations 5 and 11 give нко in военком. |

### The ends of the two sections

The last groups at both boundaries end with pairs of 2s in three receptions. Trying to subtract from those pairs borrows from the letter on their left. The [Bureau’s figures](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=5) in other dispatches show where it stopped.

- On p. 5, 287 has 218288 186684 326722 before the clear comma. Subtracting from 3267 only gives 3115, or ре, and completes четыре. The full subtraction gives рл and an impossible pair. Page 7 confirms the figures.
- On p. 34, at the end of 320, the Bureau wrote 25 45 under 288722. This is 2887 less 0342. A full subtraction gives 25 44 71.
- On p. 41, the final 022222 after 436265 has 01 written under its first pair. Subtracting just 01 gives о after шил. The full subtraction leaves no valid pair.

Here A25 gives 23 minus 03, or 20 (и), ending Кавтрудовои. At B107 the 284322 of stations 6, 11 and 14 gives 2843 minus 0342, or 25 01 (во), ending неразборчиво. Station 5 has 284421, giving the same two letters before an impossible pair. None of the other 130 selected groups ends in 22. The last columns of the collation use the shortened additives. The station columns keep the full subtractions for comparison. This interpretation was checked with the Bureau’s decipherment of 311 already known.

### The signature

B91 in the two manuscripts (664/1 p. 111 and 665/1 p. 75) gives 136363 − 034251 = 10 21 12, or абу. That completes the title and begins Бузников. Station 5 has 336363 (нбу), consistent with the initial Н. in the Bureau gloss. The typist on that very sheet, 665/1 p. 77, wrote 136363. The [damaged reception](station6.txt) has 13633, which can be obtained from 136363 by dropping a 6. No one-digit omission from 336363 works. The same loss occurs at B92 and B94. The [related copy on p. 60](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=60) also has 136363. It shares the operator and time with station 6 and is not counted independently. The reading uses station 11 in full.

Three days before this telegram, a [Caucasus Front report of 20 December 1920](https://docs.historyrussia.org/ru/nodes/465415-donesenie-shtaba-kavkazskogo-fronta-v-polevoy-shtab-o-nachale-vosstaniya-v-ust-medveditskom-okruge-20-dekabrya-1920-g) carries the signature Наштакавказфронта Пугачев (RGVA 33988/1/278, f. 222). A [notice of 21 January 1921](https://docs.historyrussia.org/ru/nodes/465420-uvedomlenie-shtaba-kavkazskogo-fronta-f-k-mironovu-ob-osvobozhdenii-ego-ot-komandovaniya-korpusom-21-yanvarya-1921-g) names a Бузников as head of the administrative and mobilization office (TsA FSB, Н217, vol. 2, p. 29). See the [transcribed texts, nos. 343 and 348](https://filipp-mironov.blogspot.com/2008/07/13.html?m=0), and the [glossary](https://filipp-mironov.blogspot.com/2008/07/15_30.html?m=0) under наштакавказфронта. These are parallels. Neither is a copy of 3549 or evidence for a personal initial.

## Reading the Bureau’s key

The [interlinear extracts](glosses.tsv) from 287 and 288 on pp. 5 and 74 supply most of the table. Those dispatches concern cipher procedure. The glosses on pp. 34 and 40 supply ц and ж respectively. These are the Bureau’s earlier decipherments and serve only as key evidence. The table has 29 assignments, grade C from contemporary plaintext. A question mark in the extracts withholds that value. In the start column A means 034251 and B means 015243.

Subtract alternately as six-place integers, shortening both numbers at the two boundaries as above. Begin with **034251** at A1 and again at B1. Take the remainder in pairs from the left. Thus 386761 − 034251 gives 35 25 10, or два. The pencil calculations on p. 56 fix both additives. 236481 − 034251 gives 20 22 30 (иян), and 156773 − 015243 gives 14 15 30 (лен). The apparent final 7 in 034257 is a misreading of the pencil. No change to the Bureau’s key is proposed.

The clear routing text, stop and station footer in the reading follow station 5. Blockquotes mark text enciphered on the wire. Spacing, punctuation and capitals are editorial. The table uses е for э and и for й. We retain those spellings and безсрочныи. Brackets mark emendations and doubtful letters. The English supplies routine prepositions omitted in the telegraphic Russian.

## How much reads

**55 of 58 cipher words are secure (94.8%).** Withhold the three emendations. The last pairs are filler. Clear text is excluded. We count тчк, нр and сек as written.

The unannotated body on p. 55, rows 5–11 (B1–B65, 195 signs), gives **29 exact words, two emended and none unread**. The last пят is counted once. Its soft sign falls at B66 and completes the second пять in 2553. The period arithmetic becomes visible later, at B72 (165544, епо). The end of the row count is an editorial boundary. Stations 5, 11 and 14 all give the same two slips before correction. This suggests a common source for them.

The shared replay withholds all three marked words. The reassembled ending reads неразборчиво, literally “illegible”. We do not infer another person’s name from it.

## The Bureau's decipherment (pp. 77–78), checked 15 December 2026

Page 77 was opened from the archived PDF. Its header gives 311/3549, 132 groups, 24/12 21:10; page 78 has four further groups without glosses and the station 14 footer. The interlinear hand agrees with the edition on the addressees, the order, orders 2480 and 2553, the number 3549/моб and the names Бузников and Гельман. For the places the edition marks:

- the address ends «Кавтрудовои», with no further word;
- the hand writes «примите» and «руководствуясь»;
- before the surname it writes «наштакавказ фронт Н. Бузников», an initial where we read the final а of the title;
- after «неразборчиво» a dash follows and no further letter;
- at Те[р]области the letters at the line end were not settled here.

The sheet was checked at the disputed places. The count above uses the figures on the wire.

## Two more messages with the same key (30 December 2026)

Tarruck Wheeler sent both, with Claude (issues #5420 and #5402). Files: [more_2026-12](more_2026-12/reading.md). The key is
unchanged. The additives start again at 034251 at every cipher passage, whether or not a stop stands before it. The review
decoded every group again and got the same letters. It did not see the scans: on 30 December 2026 the archive's site did
not resolve and the Internet Archive refused requests.

**Catalogue 8531, Arkhangelsk to the Solovetsky Islands, no. 380/op, 23 December 1920.** 95 groups in five passages on
[665/1 p. 73](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=73) (station 14, receipt 1008); a Hughes relay of the same reception is on
[664/1 p. 52](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=52), with the Bureau's Russian reading in pencil between the lines, and its Polish
translation on p. 51. The key alone gives 36 of 44 cipher words (81.8%). Seven of the other eight have wrong figures on the
sheet and stand in the Bureau's reading of the same message, as the contributor read it on the scan: ратификациями,
состоялся, эвакуации, о, введению, переходящей, границей. By the maintainers' rule of 28 December 2026 a word spoilt in
the cipher counts when a clear text of the same message from the time gives it, so 43 of 44 words are read (97.7%). The
hole is широта. The message was deciphered in 1920; no first decipherment is claimed. The contributor points out that the
point 69 57, 31 58 and a half and chart 1279 agree with article 2 of the peace treaty of Tartu (14 October 1920), and that
the ratifications were exchanged on 31 December 1920; the review did not open the treaty text.

**UKR to SEW, no. 6/42, 17 December 1920.** 36 groups in eight passages between clear words on [664/2 p. 27](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=27)
(station A6). The sheet names the key in clear. 11 of 16 cipher words come out exactly (69%), three of them in the
clerk's own spelling (палучим, заводав, маршута); the contributor, who leaves those out, counts 8. Decoded, not read, and
not in the total. The Naval yard has no coal and asks for extreme measures.

Transcription doubts of the two sheets - read: as in the note column of `more_2026-12/transcription.tsv`; checked:
transcription, decode. Groups 10 and 30 of 8531 are short in both copies.

Over the two counted messages 98 of 102 cipher words are read (96.1%); with radiogram no. 320 (below) it is 131 of
144 (91.0%). The class stays read in part: telegram
3549 is at 94.8% and radiogram no. 320 at 78.6%.

## The sheets with the Bureau's numbers 143 and 143a (issue #5475, 30 December 2026)

Tarruck Wheeler, with Claude, found that two loose sheets are one message: [665/1 p. 72](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=72) (radio platoon 7,
L.dz. 3263, 127 groups announced, from station 5nc, received 26 December 1920 at 04.05, "początek brakuje", the beginning is
missing) and [664/1 p. 137](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=137). Sheet 1 ends in р асп; the next group must be оря, which is 047373 in the additive that is due, and sheet 2
begins with 047373. The additives go on in turn over both sheets. It is not telegram 3549. Files: `more_2026-12/`.

The review decoded all 126 groups again with the unchanged key and got the contributor's letters in every one. 29 of 54
cipher words come out exactly (53.7%). The contributor counts 39 (72%), with ten words that need one corrected figure, under
the one-digit rule. That rule asks for the surviving key of the period; the table here was rebuilt from the Bureau's
workings, and in telegram 3549 of this folder such words are holes. So it is decoded, not read, and not in the total. The
two sheets were not seen by the review: on 30 December 2026 the archive's site answered with a bot check.

An officer (Vedenyaev) and the commissar Bogdanov, probably of the 11th Army, report typhus in the troop trains, blame weak
control at the quarantine points and ask for orders. The addressee is not on the sheets.

- 665/1 p. 72 and 664/1 p. 137 - read: as in the note column of `more_2026-12/transcription.tsv`. Checked: transcription, decode. A ? is a figure cut off at the edge.
- 664/1 p. 96, groups 3, 5, 7, 9, 21, 47, 55, 62, 63, 74 - read: as in the note column of `more_2026-12/transcription.tsv`. Checked: transcription, decode, image by the contributor. The ? in group 21 is a figure the station missed.

## Radiogram no. 320 to the chief of naval forces (issue #5718, 31 December 2026)

Tarruck Wheeler, with Claude, sent one more message in this key: [664/1 p. 96](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=96) (folio 95), a typed Hughes copy of the
Lwów station (no. 1683, 31 December, 05.39). Radio no. 320, 30 December 1920, 00.20, "out of turn", RAR to REG, to the
chief of naval forces of the Black and Azov Seas. The Bureau did not work on this sheet. The heading gives 73 groups; the
sheet has 74, because group 23 (386353) is a false start of the next one. With 034251 it gives дбс, three letters without
sense, and it stands outside the turn of the two additives.

The review (31 December 2026) decoded all groups again with the unchanged key and got the contributor's letters in every
one. 33 of 42 cipher words come out exactly (78.6%), the contributor's own count: read in part. The scan was not seen by the
review (bot check at the archive's site, Internet Archive refused). The clear "nr 374" after the cipher is service text, so
номер stays a hole.

Khvitsky asks from Mariupol for answers to telegrams 228, 2282 and 2524; signed by the naval specialist Levgovd. The
contributor takes Khvitsky for S. A. Khvitsky, who commanded the Azov flotilla in autumn 1920, and Levgovd for Roman Levgovd
of the headquarters of the Caucasus Front (pages at militera.lib.ru and 1937god.info, not opened in the review). No. 319 of the same
station (664/1 pp. 91 and 97) has the same address and signature; it is another message and closes no hole.

## Transcription doubts

- Station 14 address (665/1, p. 74) - read: 226653 056671 at A12–A13. Checked: image, decode, transcription. The descending stroke and loop of the third digit at A12 match the 6 beside it. The catalogue sample has 220653. Stations 5 and 11 both give 226653 (бла). Crossed strokes before A5 supply no extra group. Red ink crosses 33528? at A5 and the second digit of 3?4652 at A17 is ambiguous. Neither doubtful digit is supplied from the other copies.
- Station 14 body (665/1, pp. 74–75) - read: 3857?5 at the fold in B3, 1?5361 at B57 and 03734? at B100. Checked: image, decode, transcription. The initial 3 in B3 supports station 11 against station 5. A faint stroke at B57 and a heavily retraced final digit at B100 remain open. Even with that last digit unknown the second digit at B100 differs from 027344 in all three other copies.

- Worked examples (pp. 5, 34, 40, 74) - read: 31564? and 0854?1 on p. 5, 355663 on p. 34 and 385774 on p. 40. Checked: image, decode, transcription. The two unclear p. 5 fields contribute no pairs. The last two readings rest on written remainders 340420 and 351523. The latter fixes an overstrike. Neither ц nor ж is inferred from the order.
- Additives (pp. 55–56, 74) - read: 034251 and 015243. Checked: image, decode, transcription. The pencilled remainders on p. 56 settle the apparent 7.
- Repeat (p. 55, rows 2–3) - read: 356267 through 187652 once. Checked: image, decode, transcription. The repeated last group is 187632. Station 11 has one run ending 187652.
- Address (pp. 55, 108) - read: 335286, 056671, 265358 and 345486 at A5, A13, A16 and A23. Checked: image, decode, transcription. The manuscript yields над, сти, вое, руд. A7 needs station 5’s 457261 for ьна. A21 uses 085455 opposite the manuscript’s 0855455.
- A11 and A25 (pp. 55, 108) - read: 187652 and 232222. Checked: image, decode, transcription. Both give ецо where еро would require 187352, hence Те[р]области. At A25 the two copies agree on the figures before the divider.
- B3 (pp. 36, 55, 109) - read: 385755 in the manuscript and its typed copy. Checked: image, decode, transcription. It gives дек against station 5’s 285755, век.
- B8 and B49 (pp. 55, 109–110) - read: 266745 and 345456. Checked: image, decode, transcription. Stations 5, 11 and 14 have примиве and румоводствуясь. We read Прими[т]е and ру[к]оводствуясь.
- B9–B13 (pp. 55, 57, 109) - read: the five station 5 groups after 266745. Checked: image, decode, transcription. Station 6 preserves the passage in damaged form, including 187394 and 365756.
- B22, B38, B41 and B46 (pp. 55, 57, 109–110) - read: 327247, 317284, 137356, 318563. Checked: image, decode, transcription. Station 5 has 357247, 3177284, 356, 313563. Station 6 supports the last three manuscript readings.
- B31 and interference (pp. 57–58) - read: 088489 then 028488, with ?34784 and 125??? retained elsewhere. Checked: image, decode, transcription. Station 5 and the manuscript both have a single 088481. The isolated stroke after 18772 is shown as a bar.
- B52, B60 and B61 (pp. 37, 55, 57, 110) - read: 266465, 215653, 144356. Checked: image, decode, transcription. Station 5 has 266456, 225653, 14356. Station 6 gives 21553 then 144356.
- B67–B68 and B83 (pp. 37, 55, 110–111) - read: 234466, 057688 and 256693. Checked: image, decode, transcription. The manuscript looks like 234406 then 057?88. The typed copy gives 234406 then 057088. The last digit overtyped at B83 is clear in the manuscript.
- B91 and B98 (pp. 56, 58, 111) - read: 136363 and 118273. Checked: image, decode, transcription. Station 5 gives 336363 and 118272. Station 6 supports the latter manuscript field. The two manuscripts agree. See the signature comparison above for the initial in the interlinear.
- B105–B107 (pp. 56, 58, 111) - read: 146352, 329763, 284322. Checked: image, decode, transcription. The manuscript supplies збо рчи against 136353 and the overstrike 329963. Its last group agrees with stations 6 and 14.

## Remaining gaps

- Те[р]области, Прими[т]е and ру[к]оводствуясь - blocker: needs-physical-access. The received figures share the slips. The Bureau's interlinear (p. 77) writes примите and руководствуясь; only a clear outgoing copy would show what was enciphered.
- 8531, the word широта - blocker: illegible; two figures are wrong and the contributor could not read the Bureau's letters there.
- 664/2 p. 27, five words with one wrong or lost figure - blocker: illegible; the contributor checked every group twice, the slips are in the reception, and no second copy is known.
- 665/1 p. 72 and 664/1 p. 137, 25 words - blocker: illegible; figures are wrong, lost or cut off at the edge on the only copy, and the beginning is missing. A second reception or a new scan of the right margin would help.
- 664/1 p. 96, nine words (Севастополь, Наморси, Хвицкий, из, номера, четыре, декабря, номер, Левговд) - blocker: illegible; wrong or lost figures on the only known copy. The contributor looked for a second one in 664 parts 1-5 and 665 parts 1-4.

## Escalation

- [x] siblings. Compared 287/288, the other worked messages on pp. 34 and 40, all four 311 receptions, the station 11 typescript and pp. 59–60.
- [x] clear-pages. Checked the nearby clear versions including pp. 43, 47–48 and 51. They concern different traffic. No clear outgoing 311 was located. The Bureau's own decipherment of 311 is on pp. 77–78 of I.301.8.665/1 (see above).
- [x] known-keys. Checked the Bureau’s own additives and letter pairs against the closing calculations. The January workings on pp. 24 and 31 use other additives. No second applicable key surfaced in the catalogue or DECODE.
- [x] print. Checked the Polish and Russian material in [Prior art](PRIOR_ART.md). Access to both Nowik volumes was limited to indexed results and snippets.
- [x] key-rebuild. Reconstructed each pair from the other sheets. Reset the phase at the clear stop. Compared terminal arithmetic on pp. 5, 34 and 41. No extension of the table is needed.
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

The shared validator has no Russian model. The adapter supplies a Cyrillic scorer built with the repository’s DenseLM and the [Russian Wikipedia corpus](../stomoniakov1921/NOTES.md) assembled by tttzqw with Gemini 4 Carbon. Credit to the Wikipedia contributors under CC BY-SA 4.0. It runs the standard order-four test on [all 393 letter pairs](validation.tsv) before any editorial changes. Of the 29 assigned values, 26 occur here. The table check covers all 29. The text passed. The shuffled negative control was underdetermined. This checks language structure, without testing priority or individual repairs.

Daniel Bourdeau catalogued receipt 1020. The Polish radio operators preserved these receptions. The Polish Cipher Bureau supplied the original solution. CAW/WBH made the scans available. Grzegorz Nowik’s work on Polish radio intelligence supplied historical context.

**AI disclosure.** Craig Vander Galien directed this edition. OpenAI Codex transcribed the material, reconstructed the key, collated the copies and prepared the reading, translation and scripts. Codex also collated the two sheets of station 14 against the existing reading. Claude Opus 5.5 conducted an internal review of the earlier edition against the scans and corrected the station 11 reading and address. The earlier review concerned the 53 of 59 edition. OpenAI Codex checked the terminal subtraction and signature and revised the replay and counts.
