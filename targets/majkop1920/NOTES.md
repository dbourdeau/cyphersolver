# MAJKOP radiogram no. 1, 22 November 1920, catalogue 7094

Status: in progress. Key recovered (table from the key word MAJKOP, additive 164320 / 023461), message decoded and read in part: 13 exact words of 27 cipher words (48.1%); the opening, the place name, the second half and one name are open. The words нр and Журов were added by Tarruck Wheeler with Claude ([issue #4634](https://github.com/dbourdeau/cyphersolver/issues/4634), 28 Dec 2026). The table, the additive and the first reading are by ragEWHeG (Maksym Sniezhko), issue #2169, 13 Dec 2026.

Central Military Archive of the Military Historical Bureau (CAW), Division II NDWP, I.301.8.655 part 4, PDF p. 75 (folio 434): Polish Second Army relay 3026 of 22 November 1920, 14:50, of a Soviet radiogram, heading in clear `9- ao do 1.- ac ur 1.- 38 gr 22 11 2211 1415 = majkop` (MAJKOP circled in red), Polish intercept no. 1668. 38 groups are announced and 37 printed, two of them with five digits. [Scan](https://web.archive.org/web/20200703143502id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_4.pdf#page=75) · [sources.tsv](sources.tsv) · [ciphertext.tsv](ciphertext.tsv) · catalogue [7094](https://cyphersolver.com/solve/7094.html)

## The key

Six-digit groups, each three digit pairs. A pair is the code (01-29) of a letter plus an additive: plain code = (cipher pair - key pair) mod 100, with the key digits 164320 for the first group and 023461 for the second, alternating, from the first digit of the message. This is the additive of the book of solved Red Army keys (CAW I.301.8.631 part 1) that the 13 Dec 2026 audit of the relays in I.301.8.655 parts 4 and 5 records on p. 45 of part 5 (the Slonim to Minsk relay of 29 November). The 3x10 table is rebuilt from the key word of the heading:

`01м 02б 03з 04у 05щ 06ш 07т 08ж 09п 10а 11в 12л 13ф 14ь 15я 16ч 17с 18е 19о 20и 21г 22н 23х 24ы 25ю 26ц 27р 28д 29к` ([table.tsv](table.tsv))

Rule (ragEWHeG, from the typed sheet "Zatwor", I.301.8.631 part 1 PDF p. 80): the key word (МАИКОП, й written и), then the rest of a 29-letter alphabet (ь before ы), written in rows of width N = 6; each column is written into the codes from a fixed start, ascending for the first three columns and descending for the last three (01, 10, 20 / 29, 19, 09). `replay.py` rebuilds the table from the key word this way and gets the table above. On the sheet the line for N = 6 is typed `01 - 10 - 20 - 20 /19 - 09/` (the fourth start is typed 20; 29 is needed and read by the contributor). That the rule gives 13 tables of the book cell for cell, as the contributor says, was not checked here. The MAJKOP table itself is not in the book volume checked (part 1).

## Evidence

Run `python replay.py`. All 109 readable pairs land in 01-29 (a random pair does so 29% of the time). The other phase of the two-line additive gives 48, and shifting the additive by one to five digits gives 14 to 45. Digit-wise subtraction would put codes 36-39 where the additive carried; the contributor reports this, not rechecked. The letters are Russian: шесть рация, три семь семь, прибыла, один три часов, девять, нач радио, военком.

## Transcription doubts

- Row 1 group 3, `267.22` - read: 267?22 with the fourth digit lost (the dot); checked: image (PDF p. 75), decode; the pair after 26 is left unread.
- Rows 1 and 3, `2J5168` and `385J47` - read: 205168 and 385047, the typed J a broken zero; checked: image, decode (естьра and нтр read as letters with 0).
- Row 4, `44489` and `24489`, five digits each - read: ?44489 (first digit lost) and 294489 (a 9 lost); checked: image, decode; both are the contributor's conjectures, made on one group each, and the decode of the other pairs of each group gives ад and ра. The repaired 294489 carries the end of рад|иоп: the word радио depends on it.
- The decode's `воснком` for военком - read: pair 17 where 18 is meant; checked: decode; a one-digit slip by the sender or the operator, not corrected in decryption.tsv.

## Readings added 28 Dec 2026 (issue #4634)

- Groups 21 to 24 give мчк нрд евя тьд: *нр* (номер, "number") stands before девять, as in the headings of these radiograms. *мчк* stays open.
- The last group, 355433, gives ов and then ф (pair 13) under 164320; it is the only group of the message that ends in 33. Read as о, в and a filler, the signature is Журов. Under this additive 33 can also be a letter, so the figures do not settle the ф: Журов rests on the name after военком, not on a rule. The ф is counted as one hole. (Brice Dudout's test in the same issue found no general rule that a final group in 33 holds two letters and a filler.)
- Four one-figure changes the contributor proposes (287027 > 387027 нрт, 035090 > 095090 тчк, 065589 > 065389 уод, 266531 > 366531 инв) are not taken into the reading: the typing is clear on the scan, and each group has 21 to 32 other triples one figure away.
- Count by the rule above (mean word 4.31 letters): 13 words read; holes 3, 1, 2, 1, 2, 4 and 1 for the ф, 14 in all; 13 of 27 (48.1%).

## Remaining gaps

- The opening ткацада?бугдин, лр, тарканы, мчк, д?адробфцп, пронан, the ф after журов (14 holes) - blocker: too-short; names, abbreviations and numbers in a 111-letter message; the table is fixed and gives no other values, so only parallel traffic of the same key (the other MAJKOP messages, if they exist) could settle them.
- The two five-digit groups and the lost digit of group 3 - blocker: illegible; no other copy of the radiogram is known; the Polish relay on p. 75 is the only witness found.
- The rule of the table: the book's 13-table claim and the typo in the N = 6 line - blocker: workable; open CAW I.301.8.631 part 1 pp. 78-81 and compare tables with the rule.
- Other MAJKOP-keyed traffic in the I.301.8.655 volumes - blocker: not-attempted.

## Escalation

- [x] siblings: the same alternating additive is recorded for the Slonim to Minsk relay of 29 November (part 5 p. 45, audit of 13 Dec 2026); that relay and the Zvezda II relays (a different subtraction) are not read here.
- [x] clear-pages: the heading is the only clear text; no interlinear or pencil decipherment on p. 75.
- [x] known-keys: the table follows from the key word by the book's rule (start codes seen on p. 80 of I.301.8.631 part 1); the additive is the book's zmiennik.
- [x] print: Polish and Soviet source indexes searched in the catalogue vetting (open); Polish translation folders not searched.
- [x] key-rebuild: the 29 codes are all valued by the rule; no value is fitted to this text.
- [ ] retry: a second reading of the two five-digit groups and the digits of group 3 with another scan of the page, if one exists.

## Source and credit

Polish radio-intelligence staff intercepted the message; the Warsaw archive keeps it. Daniel Bourdeau catalogued and vetted it. The key matching, the additive and the first reading are by Maksym Sniezhko (@ragEWHeG) with Claude (Anthropic) as assistant, who also sent the reading by e-mail on 12 Dec 2026. The maintainers' review of issue #2169 (13 Dec 2026, an AI agent, not a person) downloaded the PDF (hash in sources.tsv), compared the 37 groups with the scan and replayed the decode; this write-up repeated it with `replay.py`.
