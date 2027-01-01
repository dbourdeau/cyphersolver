# Kalinovsky to Jordansky, no. 122/kd, Slonim, 9 December 1920, keyword КОСА

Status: read in part, open avenues. 55 of 60 cipher words read (91.7%), measured on `reading.md`. The contributor
counts 58, with three words that need one corrected figure.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Page: docs/kosa1920.html (group page of seven small Soviet keys of 1920).

## The document

CAW-WBH, NDWP Division II, I.301.8.664, part 5, folder "Kosa", Bureau no. 1160, relay no. 3425: cover on PDF p. 41,
telegram on [PDF pp. 42 to 44](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6
/I_301_8_664_5.pdf#page=42), with the additives, differences and letters of the Polish Cipher Bureau under the
figures. Slonim, 9 December 1920, 19.45, no. 122/kd, signed by Kalinovsky, Soviet liaison delegate with the staff of
the Polish 4th Army, and his assistant Dovkor. To Jordansky, chairman of the Russian and Ukrainian delegation of the
military armistice commission, Minsk; copy to the chief of staff of the 16th Red Army, Mogilev. The Polish 4th Army
sent it on for decipherment on 10 December (no. 3202).

The operator broke off after 426226 and sent the passage again from 276916; the first sending stands in
`transcription.tsv` with `use` = no. The words "toczka i tak" after 277633 are in clear. Three groups typed and struck
out on p. 42 (472156, 406833, 506533) and one cut short are left out.

The review did not see the sheets: on 31 December 2026 the archive's site answered with a bot check and the Internet
Archive refused the connection. What the Bureau wrote is given as the contributor reports it. No person has checked
the figures.

## Key

Subtract 245013 and 310542 in turn from the six-figure groups (whole numbers, modulo 1,000,000); the remainder is
three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped, then the
unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the keyword; the
columns are numbered in turn from the left downwards and from the right upwards. The rule is the Polish cipher
bureau's typed sheet, CAW-WBH I.301.8.631, part 1, PDF p. 80, already used in `targets/tula1921` and
`targets/izjum1920`.

The Bureau found the additives and all 29 letters. The keyword КОСА stands in clear in the message. The contributor
reports that the rule agrees with all 29 letters on the sheets.

`python decode.py` writes `decryption.txt`, the unedited output of the key.

## Control

The review (31 December 2026) built the table again from the keyword and decoded all 150 groups: every letter is the
contributor's.

Outside check: the page of the museum at Włodawa (https://rok1920.muzeumwlodawa.eu/wlodawa-w-drugiej-fazie-bitwy-
warszawskiej-1920-roku-rozkazodastwo-wydarzenia-przebieg-walk) prints, in Polish, a note signed by Jordansky, Minsk,
12 December 1920: the 1st Balakhovich division interned on 4 December, 1,640 soldiers disarmed, 426 horses, over 1,000
rifles, 6 guns, automatic rifles, lances, many cartridges, shells and machine-gun belts. The review opened the page;
it agrees with the reading, also at the doubtful words. It is another document, so it supports the sense and closes no
hole. The telegram adds the sixty machine guns. The document in Moscow was not seen. Talan Kelsha is not identified.

## Earlier work

The project's notes had the sheets as "glossed by the bureau" (`research/hunt_2026-12-23/wbh_x2/held.json`), without a
reading. If the Bureau's letters run through all three pages, the telegram was already deciphered in 1920; the
contributor has been asked.

## Count

A word counts as read when the figures as they stand give every letter of it, in one copy or another of the same
message. A word with one wrong figure is a hole, because the table is the Bureau's or built from a keyword, not a key
of the sender that has survived (the same rule as in `targets/kinval1920` and `targets/kawalerja1920`). A word that
somebody wrote over the cipher at the time would count, but the issue does not quote the Bureau's letters for the
holes.

## Transcription doubts

- 343450 (т[ы]сяча) - read: 343450; checked: transcription, decode, image by the contributor; 543450 is needed.
- 602571 (отобрано) - read: 602571, стс; checked: transcription, decode, image by the contributor; the Bureau also has
  ото here.
- 612871 ([т]ысячи) - read: 612871; checked: transcription, decode, image by the contributor; 512871 is needed.
- 471753 and 572150 (патронов) - read: as typed; checked: transcription, decode, image by the contributor; 471757 and
  572159 are needed.
- 500946 (п[у]ллент) - read: 500946; checked: transcription, decode, image by the contributor; 560946 is needed.

The contributor looked at these places on the scan (issue); the review did not.

## Remaining gaps

- тысяча, отобрано, тысячи, патронов, пуллент - blocker: workable; One or two wrong figures in each word on the only
  known copy. The letters that the Bureau wrote under these words should be quoted.

## Escalation

- [x] siblings - no second copy found by the contributor; the related telegrams are in `targets/kniga1920`,
  `targets/kuzniec1920` and `targets/xviarmy1921`.
- [x] clear-pages - the sheets carry the Bureau's letters; the five words are to be quoted.
- [x] known-keys - the keyword is on the sheet.
- [x] print - the museum's page prints Jordansky's note of 12 December.
- [x] key-rebuild - the table is complete.
- [ ] retry - the five holes against the Bureau's letters.

## Credit

Polish Cipher Bureau, 1920: additives and letter table. Tarruck Wheeler (issue #5799, CC BY 4.0 for the transcription,
reading and translation), with Claude (Anthropic): transcription, table rule for this key, reading, the printed note.
CAW-WBH: the scans, linked, not licensed with this folder.
