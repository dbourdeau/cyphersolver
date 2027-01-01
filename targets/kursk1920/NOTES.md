# Operational summary no. 322/op of the 41st Division, 17 December 1920, "Kursk 3", keyword КУРСК

Status: read. 14 of 15 cipher words (93.3%), measured on `reading.md`; under 40 cipher words one or two holes are
allowed (`floor_used`).

Page: docs/kosa1920.html (group page of seven small Soviet keys of 1920).

## The document

CAW-WBH, NDWP Division II, I.301.8.664, part 4, folder "Kursk". Three Polish stations took the message down: [PDF p.
57](https://web.archive.org/web/20200703144208id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=57)
(copy A, handwritten, station no. 11), [p.
62](https://web.archive.org/web/20200703144208id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=62)
(copy B, typed, station no. 5, with the work of the Polish Cipher Bureau) and [p.
64](https://web.archive.org/web/20200703144208id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=64)
(copy C, typed, Lwów). Operational summary no. 322/op (copy B has 323) of the staff of the 41st Division, 07.30 on 17
December 1920, signed Malinin; to the chief of staff of the 14th Army, copies to Divisions 60, 45 and 12. Radio no. 7,
1DK to 6NN.

Most of the message is in clear; the unit numbers and one village are in cipher, in seven passages.
`transcription.tsv` takes each group from a copy that has it whole and names the copies. The clear text in
`translation.md` is pieced together from the three garbled copies; small words in it may be wrong.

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

The Bureau found the additives and wrote most of the letters on p. 62. "Kursk 3" stands in clear.

`python decode.py` writes `decryption.txt`, the unedited output of the key.

## Control

The review (31 December 2026) built the table again from the keyword and decoded every group of the three copies: the
letters are the contributor's. The village comes out as Шпиковка both times.

## Earlier work

The Bureau wrote out passages 1, 2, 3, 4 and 7 and parts of the village name (pp. 62 and 64). The project's notes had
the folder "Kursk" (pp. 53-60) as worked by the Bureau (`research/hunt_2026-12-23/wbh_x2/held.json`).

Two messages of 8 December 1920 on pp. 54 and 59 and pp. 58 and 60 have the same table with the additives 245013 and
310542. The Bureau read both and translated them on pp. 55 and 61; they are prior readings and are not transcribed
here. Page 56 (no. 15 of 16 December) has the same key and has not been sent yet. The sheet 665/1 p. 71 does not use
this table (`targets/gubernija1920`).

## Count

A word counts as read when the figures as they stand give every letter of it, in one copy or another of the same
message. A word with one wrong figure is a hole, because the table is the Bureau's or built from a keyword, not a key
of the sender that has survived (the same rule as in `targets/kinval1920` and `targets/kawalerja1920`). A word that
somebody wrote over the cipher at the time would count, but the issue does not quote the Bureau's letters for the
holes.

## Transcription doubts

- 179037 (passage 3, один) - read: a hole; checked: transcription, decode, image by the contributor; 179036 is needed,
  copy A has 17936 and copy B 179037.
- 230736 (passages 5 and 6, first group) - read: шпи; checked: transcription, decode, image by the contributor; whole
  in copy C (5) and copy B (6).

The contributor looked at these places on the scan (issue); the review did not.

## Remaining gaps

- один in passage 3 - blocker: illegible; No copy has the group whole: copy A lacks a figure, copy B has one wrong,
  copy C lacks the group.

## Escalation

- [x] siblings - three copies compared; p. 56 with the same key has been asked for.
- [x] clear-pages - the Bureau's letters on pp. 62 and 64 used by the contributor.
- [x] known-keys - the Bureau's Kursk table.
- [x] print - the contributor searched the web and found nothing.
- [x] key-rebuild - the table is complete.
- [x] retry - all copies decoded again in the review.

## Credit

Polish Cipher Bureau, 1920: additives, most letters, five of the seven passages. Tarruck Wheeler (issue #5812, CC BY
4.0), with Claude (Anthropic): collation of the three copies, reading, village name, translation. CAW-WBH: the scans,
linked, not licensed with this folder.
