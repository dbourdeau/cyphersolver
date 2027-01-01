# Message no. 6247 of the 1st Cavalry Corps, Manachin, 22 November 1920, keyword ГРОЗА ("Korpus", "Groza 5")

Status: in progress. Read in part: 17 of 26 cipher words read as the figures stand (65.4%), measured on `reading.md`;
16 if the broken repeat in the second Маначин is not accepted. The contributor counts 20, with three words that need
one corrected figure.

Page: docs/kosa1920.html (group page of seven small Soviet keys of 1920).

## The document

CAW-WBH, NDWP Division II, I.301.8.664, part 5, folder "Korpus", Bureau no. 1116: cover on PDF p. 45, message on [PDF
p. 46](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=
46), with letters of the Polish Cipher Bureau in red, blue and pencil over it. From the village of Manachin, 18.00 on
22 November 1920, no. 6247, signed by Turovsky, chief of staff of the corps; to the army's chief of staff and the
staffs of the divisions. Overheard at Podwołoczyska and passed on by the Polish 6th Army on 24 November.

"Groza" is the name of the table, "Korpus" that of the traffic. In the second Маначин the group 29103 is taken as a
bad repeat of 28?03, and 12104 was sent twice; both extra rows have `use` = no.

The review did not see the sheets: on 31 December 2026 the archive's site answered with a bot check and the Internet
Archive refused the connection. What the Bureau wrote is given as the contributor reports it. No person has checked
the figures.

## Key

The groups have five figures: figures 1-2 and 4-5 are two letters, figure 3 is a dummy, 00 is padding. There is no
additive. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped, then the unused
letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the keyword; the
columns are numbered in turn from the left downwards and from the right upwards. The rule is the Polish cipher
bureau's typed sheet, CAW-WBH I.301.8.631, part 1, PDF p. 80, already used in `targets/tula1921` and
`targets/izjum1920`.

The Bureau's key book has the table twice and does not connect the two pages: "Korpus" (I.301.8.631, part 1, PDF p.
42, 22 letters) and "Groza 5" (PDF p. 17, 26 letters, with the note that every third figure is wild). Tarruck Wheeler
joined them and found the keyword. ф and щ come from the rule only and do not occur.

`python decode.py` writes `decryption.txt`, the unedited output of the key.

## Control

The review (31 December 2026) built the table again from the keyword and decoded all 103 groups: every letter is the
contributor's. It could not compare the two key pages.

The contributor names two sources found after the reading (not opened in the review): the 1st Cavalry Corps was formed
on 26 October 1920 from the 8th and 17th Cavalry Divisions (ru.wikipedia.org), and a memoir names Semyon Turovsky as
its chief of staff (biography.wikireading.ru/144444).

## Earlier work

The Bureau wrote letters over the text, so there is a partial decipherment of 1920. The project's notes had "p. 46
glossed by the bureau" (`research/hunt_2026-12-23/wbh_x2/held.json`). `targets/poezd1920` has another table.

## Count

A word counts as read when the figures as they stand give every letter of it, in one copy or another of the same
message. A word with one wrong figure is a hole, because the table is the Bureau's or built from a keyword, not a key
of the sender that has survived (the same rule as in `targets/kinval1920` and `targets/kawalerja1920`). A word that
somebody wrote over the cipher at the time would count, but the issue does not quote the Bureau's letters for the
holes.

## Transcription doubts

- 12?12, 03261, 19824 - read: as they stand; checked: transcription, decode, image by the contributor; 22?12, 03201
  and 19827 are needed (червказдив, бриг, штак).
- 27201 27?14 27709 14?04 14329 12493 92613 16?13 - read: as they stand; checked: transcription, decode, image by the
  contributor; wrong figures in Первого, конкорпуса, Куриловка, Янушевцы.
- Гарншевка - read: every group good, no letter between н and ш; checked: transcription, decode, image by the
  contributor; Гарнышевка is a guess and the village was not found on a map.
- 29103 - read: a bad repeat of 28?03; checked: transcription, decode, image by the contributor.

The contributor looked at these places on the scan (issue); the review did not.

## Remaining gaps

- Nine words: Первого, конкорпуса, червказдив, бриг, Гарнышевка, Куриловка, Янушевцы, штакор, штак - blocker:
  workable; The Bureau's letters over p. 46 should be quoted for these words; a translation under no. 1116 may stand
  in I.301.8.632.

## Escalation

- [x] siblings - no second copy found.
- [ ] clear-pages - the Bureau's letters on p. 46 not quoted yet; I.301.8.632 not looked at.
- [x] known-keys - the two key pages 631/1 pp. 17 and 42.
- [x] print - the contributor searched and found nothing on the message.
- [x] key-rebuild - the table is complete.
- [ ] retry - the villages on a map of the time.

## Credit

Polish Cipher Bureau, 1920: key pages and letters on the sheet. Tarruck Wheeler (issue #5778, CC BY 4.0), with Claude
(Anthropic): link of the two key pages, keyword, transcription, reading, translation. CAW-WBH: the scans, linked, not
licensed with this folder.
