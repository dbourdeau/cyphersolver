# Soviet radiogram no. 10 of 22 April 1921, `kinval wtoraa`, keyword ТУЛА

Status: in progress. Decoded, not read: 18 of 29 cipher words come out exactly as the figures stand (62%), measured on
`reading.md`. The contributor counts 16 of 27, leaving out и and оп.

## The document

Two copies: a pencil sheet of Radio Platoon 7 (CAW-WBH, NDWP Division II, I.301.8.665, part 1, PDF p. 61, L.dz. 3982,
22 April, 23:45) and a Hughes relay (PDF p. 62, no. 3358, 23 April, 20:50), which stops after group 44. The pencil sheet
goes on for 12 groups after a note `(słabo słychać)`, weakly heard. The clear heading names `kinval wtoraa` and gives 112
groups; 56 stand on the two sheets, so about half of the message may be missing at that break. The Polish bureau's
worksheet for this message is I.301.8.664, part 2, PDF p. 77; it has the additive and the pairs, but not the table.
Where the copies differ, `transcription.tsv` follows the one that suits the sense and names it in the note column; both
readings stand there. A word is counted only as those groups give it.
Transcription by Tarruck Wheeler with Claude (Anthropic), checked by the contributor a second time at full size. The
review did not see the scan: on 30 December 2026 the archive's site did not resolve and the Internet Archive refused
requests.

## Key

Subtract the additive given for each group in `transcription.tsv` (whole six-figure numbers, modulo 1,000,000); the
remainder is three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped,
then the unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the
keyword; the columns are numbered in turn from the left downwards and from the right upwards. The rule is the Polish
cipher bureau's typed sheet, CAW-WBH I.301.8.631, part 1, PDF p. 80. `python decode.py` writes `decryption.txt`, the
unedited output of the key.

Additives 188797 and 334255 in turn, the bureau's own pair, written on its worksheets for this traffic and used in `targets/konsul1921`. Keyword ТУЛА. Tarruck Wheeler found the keyword by a word-list search (issue #5431, 30 December 2026). The project's hunt had listed the
message as unread (`research/hunt_2026-12-23/wbh_x2/attach.json`).

## Control

The review (30 December 2026) rebuilt the table from the rule and the keyword and decoded every group again: the letters
are the contributor's. It then tried the 17,650 or so tables that the Russian word forms of 4 to 12 letters in the
repository's Russian texts give, with the same additives, scored with a letter model from the same texts (this message
is not in them): ТУЛА ranks first (-2.818; mean -4.133, sd 0.217, z = 6.1; next тума -2.892). With the pairs shuffled five times the best keyword of all reached -3.416.

## Transcription doubts

- Groups where the copies differ (3, 4, 6, 9, 10, 12, 18-21, 23, 28, 33, 36, 41) - read: the copy named in the note column; checked: transcription, decode; the choice follows the sense and is not independent evidence.
- Group 3, pencil sheet, fifth figure - read: 7; checked: transcription, decode; 1 would give иру.
- Group 19, Hughes copy - read: 80011, one figure lost; checked: transcription, decode; the pencil sheet has 340011.

## Remaining gaps

- About 56 groups not received after group 44 - blocker: needs-physical-access; no other copy of the radiogram is known.
- Words with a wrong or lost figure (командиру, наштарм, распоряжения, дробь, Армадеров and others) - blocker: workable; both sheets can be read again.
- The word звод - blocker: too-short; the figures give it plainly and its sense is not known.

## Escalation

- [ ] siblings - both known copies used; the missing half not found.
- [x] clear-pages - the bureau's worksheet has pairs and a guess, no reading.
- [x] known-keys - the known additive pairs were tried; the tables held here do not fit.
- [ ] print - not searched.
- [x] key-rebuild - keyword search by the contributor over about two million tables; control by the review.
- [ ] retry - the doubtful figures should be looked at again on the scan.

## Credit

Tarruck Wheeler (issue #5431, CC BY 4.0 for the transcription, reading and translation): keyword, transcription and
reading, with Claude (Anthropic). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the scan
(not licensed with this folder).
