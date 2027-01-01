# No. 119/k.d., Slonim to the council of the 16th Army, 9 December 1920, sent three times, keyword КУЗНЕЦ

Status: read in part, open avenues. 55 of 67 cipher words read (82.1%), measured on `reading.md`, with the figures of
two sendings; 53 of 67 from the sheet of 11 December alone.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Page: docs/kosa1920.html (group page of seven small Soviet keys of 1920).

## The document

One message in several sendings, in two files of CAW-WBH, NDWP Division II.

- First sending: Slonim, 9 December 1920, 02.05, no. 119/k.d., and a third one of 13 December, 20.15 ("tretji raz"):
  I.301.8.665, part 1, [PDF pp. 19, 20, 22 and 24](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl
  /c/pages/atts/2020/6/I_301_8_665_1.pdf#page=19). Signed by the Soviet liaison delegate with the staff of the Polish
  4th Army (Kalinowski, assistant Dowbor). Pages 22 and 24 carry the Bureau's Russian in pencil, p. 23 its Polish
  translation.
- Sending of 11 December, headed as a repeat: I.301.8.664, part 4, folder "Kuzniec", Bureau no. 1138, [PDF pp. 51 and 
  52](https://web.archive.org/web/20200703144208id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=5
  1); cover p. 41, the Bureau's letter list p. 50. Signed "kal".

To "Comrade Molin" of the Revolutionary Military Council of the 16th Red Army, Mogilev. The contributor takes him for
Valentin Mulin, who held that post from March 1920 to April 1921 (generals.dk, not opened in the review). Major
Myslovsky is not identified.

`transcription.tsv` has the sheet of 11 December. In three groups it follows p. 20 of 665/1 and says so.
`collation.tsv` compares the last 32 groups of the two sendings: 24 are the same and 8 differ. The figures of p. 20
are those in the project's notes of 23 December (`research/hunt_2026-12-23/wbh_rest/build_records.py`); those notes do
not print the rest of the other sending.

The review did not see the sheets: on 31 December 2026 the archive's site answered with a bot check and the Internet
Archive refused the connection. What the Bureau wrote is given as the contributor reports it. No person has checked
the figures.

## Key

Subtract 245013 and 310542 in turn from the six-figure groups (whole numbers, modulo 1,000,000); the remainder is
three pairs 01-29, 00 is padding. Read the pairs in the table of `key.json`: the keyword with repeated letters
dropped, then the unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide
as the keyword; the columns are numbered in turn from the left downwards and from the right upwards. The rule is the
Polish cipher bureau's typed sheet, CAW-WBH I.301.8.631, part 1, PDF p. 80, already used in `targets/tula1921` and
`targets/izjum1920`.

The Bureau found the additives and the letters in 1920. The project's hunt of 23 December 2026 rebuilt 28 of the 29
values from 665/1 (05 was not seen); they are the values of this table. The keyword and the rule behind the table are
Tarruck Wheeler's observation.

`python decode.py` writes `decryption.txt`, the unedited output of the key.

## Control

The review (31 December 2026) built the table again from the keyword and decoded all groups of the sheet: every letter
is the contributor's. The project's reading of 23 December of the other sending has the same text.

## Earlier work

The message is not new. The Polish Cipher Bureau read all of it in 1920. The project's hunt found the sheets of 665/1,
rebuilt the key and read the text on 23 December 2026 (`research/hunt_2026-12-23/wbh_rest/held.json`). Tarruck
Wheeler, who had no easy way to see that note, solved the sending of 11 December independently.

The two readings, side by side:

| place | sending of 11 December (issue #5808) | note of 23 December (665/1) |
|---|---|---|
| after польской | бужяобы, not made out | будто бы |
| number of the army | четере | четыре |
| before о наших дивизиях | [сведении], one group spoilt | [сведений], in brackets |
| the officer's mood | [досадовал] | досадовал |
| about the major | [за]меняется, "is being replaced" | сменяется, "is being relieved" |
| the captain's helpers | вспомсоставом | помсоставом |
| end | строжайшую и ловкую слежку | строжайшую слежку |

The note does not say which of its words come from the Bureau's pencil and which from the figures, so they are not
counted here.

664/4 p. 45, in the same folder of the archive, is another message (January 1921) and is unread.

## Count

A word counts as read when the figures as they stand give every letter of it, in one copy or another of the same
message. A word with one wrong figure is a hole, because the table is the Bureau's or built from a keyword, not a key
of the sender that has survived (the same rule as in `targets/kinval1920` and `targets/kawalerja1920`). A word that
somebody wrote over the cipher at the time would count, but the issue does not quote the Bureau's letters for the
holes.

## Transcription doubts

- 340848 (before мен-яет-ся) - read: ииш; checked: transcription, decode, image by the contributor; заменяется or
  сменяется, open.
- 488942 (664/4) against 466942 (665/1) - read: 466942, мен; checked: transcription, decode, image by the contributor
  and by the hunt; two copies.
- 375640 against 357640 - read: 357640, бхо; checked: transcription, decode, image by the contributor and by the hunt;
  two copies.
- 375730 against 375740 - read: 375740, тро; checked: transcription, decode, image by the contributor and by the hunt;
  two copies.
- 4943263 (досадовал) - read: a hole; checked: transcription, decode, image by the contributor; seven figures.
- 435732 (четыре) - read: ере; checked: transcription, decode, image by the contributor; 485732 is needed.
- 286230, 463269, 501646, 317632, 296926, 318216, 335426, 415718 (словам, подвыпившего, имеется, сведений, тчк,
  крайне, шесть, причине) - read: as typed; checked: transcription, decode, image by the contributor; wrong figures.

The contributor looked at these places on the scan (issue); the review did not.

## Remaining gaps

- Twelve words of the sheet of 11 December - blocker: workable; Compare them group by group with 665/1 pp. 19-22 and
  24 and with the Bureau's pencil on pp. 22 and 24; most should close.

## Escalation

- [x] siblings - 665/1 pp. 19-24 is the same message; its last 32 groups are collated, the rest is not transcribed in
  the project.
- [x] clear-pages - the Bureau's Russian (665/1 pp. 22, 24) and Polish (p. 23) are known, not copied out.
- [x] known-keys - the table of 23 December is this one.
- [x] print - the contributor searched the web and found nothing.
- [x] key-rebuild - the table is complete.
- [ ] retry - full collation of the sendings.

## Credit

Polish Cipher Bureau, 1920: additives, table, complete decipherment. Daniel Bourdeau's hunt with AI agents, 23
December 2026: finding of 665/1 pp. 19-24, key and first reading in the project. Tarruck Wheeler (issue #5808, CC BY
4.0), with Claude (Anthropic): transcription, reading and translation of the sending of 11 December, keyword. CAW-WBH:
the scans, linked, not licensed with this folder.
