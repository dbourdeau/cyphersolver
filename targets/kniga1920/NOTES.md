# Koltunov to Kalinovsky, no. 28/D, Minsk, November 1920, keyword КНИГА

Status: in progress. Read in part: 38 of 60 cipher words read as the figures stand (63.3%), measured on `reading.md`.
The contributor counts 53, with 15 words that need one corrected figure.

Page: docs/kosa1920.html (group page of seven small Soviet keys of 1920).

## The document

CAW-WBH, NDWP Division II, I.301.8.664, part 5, folder "Kniga", Bureau no. 1095: cover on PDF p. 83, telegram on [PDF
pp. 84 and
86](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=84)
with the additives and differences of the Polish Cipher Bureau in ink; p. 85 has the Bureau's letters, with
corrections in red and blue. From Koltunov, a member of the Russian and Ukrainian delegation, Minsk, 23.00, the day
under a pencil mark (2?/11 1920), to Kalinovsky, Russian liaison delegate with the Polish 4th Army; copy or route:
chief of staff, 16th Army. The Polish 4th Army sent it on for decipherment on 27 November 1920 (no. 10413).

The group 2578 was broken off by the operator (nn) and 175666 sent again; both extra rows have `use` = no.

The review did not see the sheets: on 31 December 2026 the archive's site answered with a bot check and the Internet
Archive refused the connection. What the Bureau wrote is given as the contributor reports it. No person has checked
the figures.

## Key

Subtract 164320 and 023461 in turn from the six-figure groups (whole numbers, modulo 1,000,000); the remainder is
three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped, then the
unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the keyword; the
columns are numbered in turn from the left downwards and from the right upwards. The rule is the Polish cipher
bureau's typed sheet, CAW-WBH I.301.8.631, part 1, PDF p. 80, already used in `targets/tula1921` and
`targets/izjum1920`.

The Bureau's key book has the whole table with these additives, headed "Kniga" (I.301.8.631, part 1, PDF p. 30). The
contributor worked the table out from the worksheet first and reports that all 29 letters agree.

`python decode.py` writes `decryption.txt`, the unedited output of the key.

## Control

The review (31 December 2026) built the table again from the keyword and decoded all 121 groups: every letter is the
contributor's, and the additives alternate without a break.

## Earlier work

The Bureau solved the message in 1920; p. 85 is its work. Whether p. 85 gives the whole text is not reported. A Polish
translation under no. 1095 may stand in I.301.8.632, parts 8 and 9 (not checked). The project's notes had the folder
as "p. 84 glossed, 85 a worked sheet" (`research/hunt_2026-12-23/wbh_x2/held.json`).

Same correspondence, other keys: `targets/kosa1920`, `targets/kuzniec1920`, `targets/xviarmy1921`.

## Count

A word counts as read when the figures as they stand give every letter of it, in one copy or another of the same
message. A word with one wrong figure is a hole, because the table is the Bureau's or built from a keyword, not a key
of the sender that has survived (the same rule as in `targets/kinval1920` and `targets/kawalerja1920`). A word that
somebody wrote over the cipher at the time would count, but the issue does not quote the Bureau's letters for the
holes.

## Transcription doubts

- 274383, 356535, 476134, 265252, 286439, 034382, 474744, 335648, 296435, 314451, 253883, 265875, 186747, 303682,
  515631 - read: as typed; checked: transcription, decode, image by the contributor; each needs one other figure (note
  column of `transcription.tsv`), so the words are holes.
- The day in the heading - read: 2?; checked: transcription, image by the contributor, decode; before the 27th or
  early that night, since the answer was wanted by that morning.

The contributor looked at these places on the scan (issue); the review did not.

## Remaining gaps

- 22 words with one or two wrong figures - blocker: workable; The Bureau's corrected letters on p. 85 should be quoted
  word by word; a word written at the time counts.

## Escalation

- [x] siblings - no second copy found.
- [ ] clear-pages - p. 85 (the Bureau's letters) is not quoted yet; I.301.8.632 parts 8-9 not looked at.
- [x] known-keys - the Bureau's key page 631/1 p. 30.
- [x] print - the contributor searched and found nothing on the message.
- [x] key-rebuild - the table is complete.
- [ ] retry - after p. 85.

## Credit

Polish Cipher Bureau, 1920: key and solution. Tarruck Wheeler (issue #5773, CC BY 4.0), with Claude (Anthropic):
transcription, match with the key page, reading, translation. CAW-WBH: the scans, linked, not licensed with this
folder.
