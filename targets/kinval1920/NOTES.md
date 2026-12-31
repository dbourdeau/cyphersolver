# Kinval II · Mogilev to a division staff, late November 1920

Status: read in part.

The report describes a brigade clearing Ozeryany, Chernichi and Turov after a short fight. It attributes the earlier departure of Polish troops from Turov to information from local residents. It ends with the positions of the brigade and a cavalry regiment. The probable date is 29 November 1920. The Polish relay is dated 2 December. The place, month and staff titles survive better than the written-out numbers.

[Russian](reading.md) · [English](translation.md) · [Group comparison](decryption.tsv) · [Word alignment](alignment.tsv) · [Key](key.json) · [Prior publications](PRIOR_ART.md)

## Sources and collation

[Catalogue 9539](https://cyphersolver.com/solve/9539.html), Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.665, part 1. Page numbers refer to the PDF. The three papers transmit one message.

- [A](A.txt), [pp. 59–60](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=59), no. 27. The platoon 8 manuscript has 77 groups on the first page and 102 on the second, matching the stated 179.
- [W2](W2.txt), [pp. 64–65](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=64), no. 31. The Hughes copy has 64 and 106 groups. After the first two groups of p. 65 it skips g66–74, counting from zero. Its platoon number and time agree with A. Agreement may reflect copying.
- [W3](W3.txt), [p. 63](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=63), no. 30. The Bieniakonie relay 38 says 41 groups. Only 37 numeric groups are visible after the dashes. They align to g142–178 and differ from A at four digits.

The first pass used W2 with nine groups restored from A and two readings shared by A and W3. That gave 38/85. A fresh transcription from the scans, made before consulting that pass, gives **45/85** on A. The seven gains are тысячу, оперативная, армии, короткаго, которые, оставлен and четвертаго. W3 gives **триста** at g152–154, hence **46/85** if that one variant is adopted. The edition counts A alone. The full table of 30 December raises the two figures to 54/85 and 55/85 (see below).

## Alphabet and additive

The Polish Cipher Bureau worked out a different message, Kinval I, on [pp. 66–67](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=66). The [selected complete glosses](glosses.tsv) establish all 26 values by subtraction. For instance 416547 less 164320 in pairs gives 25 22 27, юпр. The other half of that cycle is 023461. A second Bureau decipherment on [pp. 68–69](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=68) confirms the alphabet in October traffic with cancelled digits. The first group 20119 gives 20 19, на, after the marked digit is dropped. The Polish text on p. 69 mentions Mogilev and Army 16. It concerns radio 326.

The first additive leaves 44 69 19 as 28 26 −1. For Kinval II subtract **24 50 13 31 05 42** cyclically without wrap. The first two groups now yield 20 19 06 07 19 28, наштад. [Replay](replay.py) fits each phase by Russian letter frequency on g0–124 alone. It compares periods 1–6, 9 and 12. Twelve gains less than 0.23 log units by using 51 instead of 50 once per cycle. Beyond g124 this loses a valued pair and changes бригады to кригады and начоперупрарм to начвперупрарм.

The split is a diagnostic. No public freeze preceded the measurement. Beyond g124 the exact whole words are бригады, по, тире, Симоновичи, и, кавполк, д, тчк, нр, четыре, сек and начоперупрарм. W3 agrees throughout и, кавполк, д, тчк, нр, четыре and сек. The copies cannot verify the entire narrative or the personal names.

## The full table and the count

The worksheets of Kinval I leave 05, 13, 26 and 30 without a value. On 30 December 2026 Tarruck Wheeler (issue #5422)
pointed to the Bureau's own solved table "Kinżał" in its key book, CAW I.301.8.631/1 p. 39 (no. 13 in the list on p. 5).
It has all 29 letters, agrees with the 26 values here and adds **05 щ, 13 ф and 26 ц**. "Kinval" is the operators' spelling
of КИНЖАЛ, dagger. The review checked this without the sheet: the Bureau's rule (631/1 p. 80) with the keyword КИНЖАЛ gives
the same 26 values and the same three new ones (`replay.py`, `keyword_table`). The review did not see p. 39: on
30 December 2026 the archive's site did not resolve and the Internet Archive refused requests.

With 26 = ц nine more words of A are exact: семнадцать, двадцать (three times), двадцатого, двенадцатой, девятнадцатой and
балаховцев (twice). A alone goes from 45 to **54 of 85** (63.5%). The four other words with 26 (границу, ликвидации,
шестнадцать, Ржечицкий) have another wrong figure. With 13 = ф the gap in the serial gives инф, whose meaning is not
known; it is not counted. The last group 426133 ends in 33. If that is padding, as in other Soviet messages of these weeks,
the name is Носырев with nothing after it; this is not counted either.

The word alignment covers all 537 pairs. Clear service text is quoted separately. Spelled punctuation and abbreviations count. Every bracket costs a word. The bare ellipsis marks a grammatical break without cipher signs. Case, punctuation, spacing and и for й are editorial. The shared ASCII replay counts a matched prefix of the last name, and the unexplained инф, as exact (56 of 85). The strict Cyrillic comparison charges the whole word because the final н remains unexplained. Its 31 holes determine the profile. Clear service text is quoted separately.

## Kinval no. 2, radiogram no. 37 (30 November 1920)

Tarruck Wheeler with Claude (issue #5421): [reading](no37_1920-11-30/reading.md), [translation](no37_1920-11-30/translation.md),
[figures](no37_1920-11-30/transcription.tsv). [CAW I.301.8.664/2 p. 81](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=81), 77 groups, heading
`1gm ä 1ae`, `nr 37 r 77gr 3011 r 0410`, `Kinval nr 2`; platoon 8, 30 November, 18:05. Table and additives are those of
Kinval II; the last group, 353333, holds one letter and padding. The review decoded all groups
again with `key.json` and got the same letters. 34 of 45 cipher words are exact (75.6%). The 16th Army's staff tells
Division 17 to report its front at once by radio. Rzhechitsky comes out letter for letter, and ф stands in фронте: the
message was not used to find the three new values. The hunt of 23 December 2026 had listed the sheet as readable with this
key (`research/hunt_2026-12-23/wbh_rest/held.json`). The review did not see the scan.

Open there: теконт литер г, ноу and км, which the key gives and nobody has explained, and six words with a wrong figure.
Group 27 - read: 367032; checked: transcription, decode; first copied as 367022.

Over the two messages 88 of 130 cipher words are read (67.7%).

## Transcription doubts

- g14–17 (A, p. 59) - read: retain all four under the purple stroke; checked: image, decode, transcription; compared with W2. The stated count and the date sequence both include them. The stroke may be an analyst’s mark.
- Handwritten 6 or 7 and final digits (A against W2) - read: follow A at g16, 17, 26, 27, 42, 62, 81, 84, 105, 108, 114, 131 and 134; checked: image, decode, transcription; enlarged digits, the two transcriptions and the output in decryption.tsv. At g26–27 the short loops favour 516920 411662. W2 gives 517920 411762. The remaining differences at g145 and g158 agree with W3 on A’s readings 501664 and 516841.
- Relay differences (p. 63) - read: 267025, 412249, 406234 and 416733; checked: image, decode, transcription; against g142, 153, 164 and 168. Only g153 supplies a further whole word. The other variants disrupt Симоновичи, the staff title and the number.
- Incomplete groups 03980 and 35714. (p. 66) - read: unresolved; checked: image, decode, transcription; the enlarged type and pencil against both extractions. Neither fixes 26. Complete 395523 and 295284 give х for 23.
- Subscription (p. 60) - read: джечи?кии and носыревн; checked: image, decode, transcription; both relays. The first would need р for д as well as ц for 26. The office supports the suggested name. The last word and the Polish operator’s surname remain doubtful.

## Remaining gaps

- Results outside the alphabet (8 pairs) - blocker: illegible. The figures are wrong in the reception; the table itself is complete since 30 December 2026.
- no. 37: теконт литер г, ноу, км, and six words with a wrong figure - blocker: too-short. The abbreviations stand once each; no second copy of the message is known.
- Damaged ordinals, place names, wording before the border, serial and signatures - blocker: needs-physical-access. The copies share defects or disagree. No sending copy or Bureau text of this report was located. The preposition cannot be recovered from a separate group.

## Escalation

- [x] siblings — Compared all three witnesses and the April 1921 message on pp. 61–62. The latter uses a different additive.
- [x] clear-pages — Checked pp. 55–75. The neighbouring Bureau clear texts refer to other messages.
- [x] known-keys — Compared both Bureau examples in the file and the catalogue’s key search.
- [x] print — Checked Polish and Russian collections, including the report on the Mozyr district. The search limits are in PRIOR_ART.md.
- [x] key-rebuild — Required complete external subtractions and repeated the period fit. The Bureau's full table (631/1 p. 39) closed the open values on 30 December 2026.
- [x] retry — Replaced the relay composite with the full manuscript and compared the other copies sign by sign. An OCR screen of files 653, 660, 663 and 665 found no additional reading. Handwriting is poorly indexed.

## Reproduction and credit

Run from the repository root.

```
python targets/kinval1920/replay.py
python docs/_replay.py kinval1920 --check
python targets/kinval1920/validate_ru.py
python targets/kinval1920/validate_ru.py --control
```

The Russian adapter from kawalerja1920 supplies the missing Cyrillic model to docs/_validate.py. It uses the Russian Wikipedia extracts assembled by tttzqw with Gemini 4 Carbon for [Stomoniakov](../stomoniakov1921/NOTES.md), credit to Wikipedia contributors, CC BY-SA 4.0. The test covers all 537 pairs on A with 8 unknowns; it was run again on 30 December 2026 with the full table (28 of the 29 codes occur). The full text passed. The shuffled control was underdetermined. This tests language structure after subtraction.

Daniel Bourdeau catalogued the copies. The Polish radio staff preserved them and the Polish Cipher Bureau supplied the two related decipherments. Craig Vander Galien directed the work and reviewed the reading. Tarruck Wheeler, with Claude, found the Bureau's full table and read no. 37 (issues #5422 and #5421). AI disclosure: OpenAI Codex transcribed, fitted the additive and prepared the edition. Google Gemini supplied a blind transcription and an internal review of the readings, controls and printed parallels.
