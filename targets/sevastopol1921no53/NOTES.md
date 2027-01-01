# Sevastopol radiogram no. 53, 21 February 1921 (catalogue 7004)

Status: read in part (15 Dec 2026), from an external key newly matched: the table "Niemiedlenno" of the Polish book of solved keys, submitted by ragEWHeG (issue #2457). Scan and both key sheets checked for the write-up, 15 Dec 2026.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

CAW-WBH, NDWP Division II, I.301.8.658 part 2, PDF p. 100 (leaf number 238; https://web.archive.org/web/20200703143237id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_658_2.pdf#page=100): Polish intercept of a radiogram addressed in clear routing (AS? to RAR) to the Black Sea Fleet cipher office in Sevastopol, heading in clear `rar de as nr 53 79 gr 1500 ... sewastopolx kowyoeki nemedlenno kowyoeki`. A red interlinear in Russian letters stands over the first 15 six-digit groups; the 33 groups that follow carry none. Five-digit groups follow (14 on this page) and belong to another system: under the table they give values at about chance at every column phase. PDF pp. 99 and 101 are other messages.

## The key

The word in the clear heading, "Nemedlenno" between quotation marks (`kowyoeki`), names the key. The table is on CAW I.301.8.631 part 2, sheet 200 (PDF p. 100, https://web.archive.org/web/20200704062805id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_2.pdf#page=100); a copy is on part 3, sheet 202 (PDF p. 2, https://web.archive.org/web/20200703141720id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_3.pdf#page=2), one code lower in columns 1, 2, 4 and 5 and the same in columns 3 and 6. 29 letters in six columns; `key.tsv` (sheet 200) and `key202.tsv` (sheet 202) give column 1, the other columns are fixed offsets. Sheet 202 column 3 writes 34 for р, a slip (34 is also ю). Pair n of the text, three to a group, uses column ((n-1) mod 6)+1.

## What was checked (15 Dec 2026)

- Scan: all 48 six-digit groups agree with the transcription of the issue.
- Key sheets: both opened; column 1 of sheet 200 agrees with `key.tsv`, and the other five columns of both sheets follow the stated offsets (except the slip above).
- `replay.py`: of 144 pairs, 132 have a value in sheet 200 (the issue says 134), 126 in sheet 202, 141 in one or the other. Pair by pair the reading takes the copy that gives the word: 139 pairs give the reading's letter in one copy or the other (115 agree with sheet 200, 24 only with sheet 202), 2 have no value, 3 are one digit off a supplied letter. `python docs/_replay.py sevastopol1921no53` reproduces with every difference marked. Choosing between two copies is a degree of freedom; the evidence is that the result is continuous Russian and agrees with the period interlinear.
- The issue's blind column-constant fit was not reproduced (three columns differ by about 10 where two table positions tie). The sheet constants give the reading.
- The three supplied letters each stand where the pair on the sheet is one digit off the table: 92 for 98 (м, Немедленно), 97 for 96 (с, Преступление), 94 for 95 (с, Посланный). They are counted as holes here; the README one-digit rule was not applied, the table being the codebreakers' and not the sender's.

## Reading

`reading_ru.md`, `translation_en.md`, pair by pair in `decryption.txt`. The notice states which keys are in force: "Avangard" with the indicator "Nemedlenno", "Barrikada" with "Prestuplenie", and that the cipher "Rekord" sent is [...]. The first 15 groups carry the period Polish interlinear (read on the scan: `на один пять | мскоба, шво х ка настоящее времядействи`), so the opening is partly a confirmation of that gloss; nothing earlier was found for the continuation.

Word count of the reading: 18 of 24 cipher words (75%). Holes: the stretch after "пять", the letters "х ка" after "што", the three words with a supplied letter, and the cut-off last word.

## Transcription doubts

- 48 six-digit groups - read: as in ciphertext.txt; checked: image, decode, transcription; PDF p. 100 compared group by group with the issue's transcription, all agree.
- 462292 pairs 22 and 92 (group 4) - read: 22, 92; checked: image, decode; the digits are plain on the scan and have no value in either copy of the table; the interlinear has м there.
- 370892 pair 92, 189720 pair 97, 099594 pair 94 - read: as printed; checked: image, decode; plain on the scan, one digit off the code the word needs.
- key column 1 of sheets 200 and 202 - read: as in key.tsv and key202.tsv; checked: image, decode; read on the sheets.

## Remaining gaps

- the stretch after "пять" (group 4 pairs 2 and 3 and the following pair) - blocker: too-short; two isolated pairs with no value in either table and no second reception of the message
- "х ка" after "што" (group 8) - blocker: too-short; the letters are given by both copies but make no word, and there is no parallel
- the word after "зап" - blocker: needs-physical-access; the six-digit text stops at group 48, the heading announces 79 groups, and the rest is not on this page
- the supplied letters in Немедленно, Преступление, Посланный - blocker: too-short; each pair is one digit off on a plain scan, and only a second reception could settle it
- the five-digit groups lower on the page - blocker: no-key-material; a different system, not in this table and not counted

## Escalation

- [x] siblings: the two other ragEWHeG readings of the same file (CAW I.301.8.655 part 4: bandit1920, radioservice1920) use the same book of keys; PDF pp. 99 and 101 of 658 part 2 looked at, other messages
- [x] clear-pages: the red Polish interlinear over the opening 15 groups is the only contemporary reading found
- [x] known-keys: the Niemiedlenno table is the key, named in the heading; both copies applied
- [x] print: Grajek (HistoCrypt) and the UNESCO list are linked from catalogue 7004; no reading of the continuation found
- [n/a] key-rebuild: the table is complete for the 29 letters on two period sheets; no value is missing that context could rebuild
- [x] retry: every pair outside sheet 200 tried against sheet 202 and compared on the scan (15 Dec 2026)

## Credit

Maksym Sniezhko (@ragEWHeG, issue #2457): the 48-group transcription, the table, the reading, with Grok (xAI) for finding the key and Claude for the reading. Replay and recount by the integration agent for the maintainers, scan and key-sheet check in the write-up session (both AI agents; no person has checked a sign against the scan). The red interlinear is the period Polish one.
