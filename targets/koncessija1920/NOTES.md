# Soviet 6th Army, Kherson to Kiev, 30 and 31 December 1920, keyword КОНЦЕССИЯ

Status: read in part, open avenues. 38 of 44 cipher words read (86.4%), measured on `reading.md`: 24 of 27 in radio
860 and 14 of 17 in radio 862.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Page: docs/kosa1920.html (group page of seven small Soviet keys of 1920).

## The document

Two radiograms in the folder "Koncesja", CAW-WBH, NDWP Division II, I.301.8.664, part 5 (cover on PDF p. 87).

- Radio 1718/860: [PDF pp. 88, 89,
  90](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=8
  8) (folios 647 to 649), received by the station of the Polish 3rd Army; a second copy on p. 92 (folio 651), received
  at Lwów. Kherson, 30 December 1920, sent on 31 December at 21.30, to the commander of troops, Kiev, with a copy to
  the head of the 10th VNUS division. Signed Kork, a member of the army's council whose name is not settled ("ohlej",
  "ochlej"), and the chief of staff Kirpichnikov; enciphered by Beyer.
- Radio 1720/862: [PDF p.
  91](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=9
  1) (folio 650), one copy. Kherson, 31 December 1920, sent at 23.30, to Kiev and several VNUS units. It stops in the
  middle of a sentence in clear.

VNUS (войска внутренней службы) are the internal service troops. The station calls are RAK de SEW. Radio 862 was
mostly deciphered by the Polish Cipher Bureau in its own time; its additives, differences and letters stand under the
figures of p. 91.

Where the two copies of radio 860 differ, `transcription.tsv` follows the 3rd Army copy and names the Lwów form in the
note column; for перваго it follows Lwów (579268).

The review did not see the sheets: on 31 December 2026 the archive's site answered with a bot check and the Internet
Archive refused the connection. What the Bureau wrote is given as the contributor reports it. No person has checked
the figures.

## Key

Subtract 419045 and 540914 in turn from the six-figure groups (whole numbers, modulo 1,000,000), beginning again with
419045 after words in clear; the remainder is three pairs 01-30. The additives and 21 of the letters are the Bureau's
(p. 91).

Tarruck Wheeler found the rule of the table (issue #5728): the numbers 1 to 30 stand in five columns of seven rows;
КОНЦЕССИЯ with both letters с, then the unused letters in alphabet order, are written along the path in `key.json`.
The path uses every number once. It differs from the Bureau's usual rule for keywords. The contributor reports that it
gives all 21 letters of the Bureau. к, ц, ж, х, щ and ы come from the rule only and make sense in the text; ч, ю and
the second с (30) do not occur.

`python decode.py` writes `decryption.txt`, the unedited output of the key.

## Control

The review (31 December 2026) built the table again from the path and the keyword and decoded all groups of both
radiograms: every letter is the contributor's. It could not check the rule against the Bureau's 21 letters on the
sheet.

Two pages found by the contributor after the reading fit it (not opened in the review): a list of the Russian State
Military Archive has the 28th rifle brigade in the 10th rifle division of the VNUS troops from 19 October 1920 and the
63rd separate brigade becoming the 29th combined rifle regiment on 1 January 1921
(forum.vgd.ru/post/3299/114714/p4837126.htm).

## Earlier work

The project's notes had the folder "Koncesja" as worked by the Bureau (`research/hunt_2026-12-24/wbh_w1/held.json`),
without a reading. They also list another sheet that looks like the same traffic: CAW-WBH I.301.8.665, part 1, PDF p.
21, "Herson 30/12/1920, koncesiae nr czetwertyj", Sixth Army relay 180, with some pencil letters of the Bureau
(`research/hunt_2026-12-23/wbh_rest/held.json`, record Kuzniec). It has not been compared.

## Count

A word counts as read when the figures as they stand give every letter of it, in one copy or another of the same
message. A word with one wrong figure is a hole, because the table is the Bureau's or built from a keyword, not a key
of the sender that has survived (the same rule as in `targets/kinval1920` and `targets/kawalerja1920`). A word that
somebody wrote over the cipher at the time would count, but the issue does not quote the Bureau's letters for the
holes.

## Transcription doubts

- 562252 (860, both copies spoilt; Lwów 562262) - read: a hole in внус; checked: transcription, decode, image by the
  contributor; 562529 would fit.
- 561179 and 429830 (860, same in both copies) - read: a hole in стрелковый; checked: transcription, decode, image by
  the contributor; the clerk may have taken the end of the wrong additive.
- 499615 (860, same in both copies) - read: a hole in полк; checked: transcription, decode, image by the contributor.
- 832629 (860, fourth figure) - read: 6; checked: transcription, decode, image by the contributor; it could be 5 on p.
  89, the Lwów copy has a clear 6.
- 580832 711333 (862) - read: no word; checked: transcription, decode, image by the contributor.

The contributor looked at these places on the scan (issue); the review did not.

## Remaining gaps

- 860: внус, стрелковый, полк - blocker: workable; Both copies have wrong figures there. I.301.8.665/1 p. 21 looks
  like a third copy and has not been compared.
- 862: the word after стрдивизии and both words переформирования - blocker: workable; One copy with wrong or lost
  figures. The Bureau's letters on p. 91 should be quoted for these places.

## Escalation

- [x] siblings - both known copies of 860 used; a possible third (665/1 p. 21) is named above for comparison.
- [x] clear-pages - p. 91 has the Bureau's letters; pp. 88-90 and 92 have none for the holes.
- [x] known-keys - the usual keyword rule of the Bureau does not give this table; no other folder has it.
- [x] print - the contributor searched the web and found nothing on the messages.
- [x] key-rebuild - the rule gives all 30 places.
- [ ] retry - the six holes should be compared with 665/1 p. 21 and with the Bureau's letters.

## Credit

Tarruck Wheeler (issue #5728, CC BY 4.0 for the transcription, reading and translation), with Claude (Anthropic): rule
of the table, transcription, reading. Polish Cipher Bureau, 1920-21: additives, 21 letters, most of radio 862. CAW-
WBH: the scans, linked, not licensed with this folder.
