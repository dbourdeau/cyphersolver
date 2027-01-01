# Operational summary no. 317/op of the 41st Division, 14 December 1920, "Krym 3", keyword КРЫМ

Status: in progress. Read in part: 13 of 18 cipher words read as the figures stand (72.2%), measured on `reading.md`;
the contributor's count is the same.

Page: docs/kosa1920.html (group page of seven small Soviet keys of 1920).

## The document

CAW-WBH, NDWP Division II, I.301.8.664, part 4, folder "Krym", [PDF p. 115](https://web.archive.org/web/20200703144208
id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=115), typed at the Lwów radio station on 15
December 1920. Operational summary no. 317/op (last figure unclear) of the staff of the 41st Division, 14 December
1920, to the chief of staff of the 14th Army, copies to Divisions 60 and 45. Radio no. 4, 1DK to 6NN, heard at 13.38
with a weak signal; many groups were typed twice, and the notes give the other form. The contributor saw no work of
the Polish Cipher Bureau on the sheet.

Most of the message is in clear and badly garbled; the unit numbers and two villages are in cipher, in eight passages.

The review did not see the sheets: on 31 December 2026 the archive's site answered with a bot check and the Internet
Archive refused the connection. What the Bureau wrote is given as the contributor reports it. No person has checked
the figures.

## Key

Subtract 128732 and 237821 in turn from the six-figure groups, beginning again with 128732 at each passage; the
remainder is three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped,
then the unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the
keyword; the columns are numbered in turn from the left downwards and from the right upwards. The rule is the Polish
cipher bureau's typed sheet, CAW-WBH I.301.8.631, part 1, PDF p. 80, already used in `targets/tula1921` and
`targets/izjum1920`.

The keyword stands in clear ("Krym 3"). The additives are those of the Bureau's work on "Kursk 3" (same file, p. 62,
`targets/kursk1920`) and of `targets/moskva1920`.

`python decode.py` writes `decryption.txt`, the unedited output of the key.

## Control

The review (31 December 2026) built the table again from the keyword and decoded all eight passages: the letters are
the contributor's. The brigades 121, 122, 123 and the 364th Regiment are those of the summary three days later in
`targets/kursk1920`.

## Earlier work

The project's notes describe the folder "Krym" (pp. 85-118) as worked by the Bureau, with clear copies on pp. 92 and
113-118 (`research/hunt_2026-12-23/wbh_x2/held.json`). The contributor says that p. 115 has no such work. One of the
two is wrong, and pp. 113, 114 and 118 should be looked at for this message.

## Count

A word counts as read when the figures as they stand give every letter of it, in one copy or another of the same
message. A word with one wrong figure is a hole, because the table is the Bureau's or built from a keyword, not a key
of the sender that has survived (the same rule as in `targets/kinval1920` and `targets/kawalerja1920`). A word that
somebody wrote over the cipher at the time would count, but the issue does not quote the Bureau's letters for the
holes.

## Transcription doubts

- 27023 (два in 123) - read: a hole; checked: transcription, decode, image by the contributor; one figure lost.
- 161540 (два in 122) - read: двя; checked: transcription, decode, image by the contributor; 161534 is needed.
- 780336 309614 (first 364) - read: no letters; checked: transcription, decode, image by the contributor; passage 7
  has 380336 309641.
- 140443 (village) - read: кбу; checked: transcription, decode, image by the contributor; Краснянка would need 140334
  and is a guess.

The contributor looked at these places on the scan (issue); the review did not.

## Remaining gaps

- Five words: два, два, три, шесть and the village - blocker: workable; The neighbouring sheets (pp. 113, 114, 118)
  may have a clear copy by the Bureau.

## Escalation

- [x] siblings - no second copy found in the folders Krym and Kursk.
- [ ] clear-pages - pp. 113, 114 and 118 to be looked at again.
- [x] known-keys - additives of Kursk 3.
- [x] print - the contributor searched and found nothing on the message.
- [x] key-rebuild - the table is complete.
- [ ] retry - after the neighbouring sheets.

## Credit

Polish Cipher Bureau, 1920: table rule and additives. Tarruck Wheeler (issue #5819, CC BY 4.0), with Claude
(Anthropic): transcription, reading, translation. CAW-WBH: the scans, linked, not licensed with this folder.
