# dioikitikon1922: two telegrams in the Greek Interior Ministry code, key "Διοικητικόν 1922" (Philatelic and Postal Museum, Athens)

Status: read. Both telegrams are read whole, 39 cipher words, because the ministry kept both in clear. This is not a first decipherment.
Key state: partial. The key is that of `dioikitikon1925` with other page labels: 41 groups, 24 labels, five form signs.

Catalogue 11880 (E17-166) and 11879 (E19-84).

## Who read these first
The offices themselves. E17-164 is the draft of the first telegram in clear, found by OrjanLax345 (issue #3479). E19-86 is the second one written out in clear; the
museum describes it without saying that it belongs to the cipher telegram. We found the link on 27 December 2026, after most words had come from the code. New here: the link, and the key.

## What the telegrams say
- **E17-166, 20 January 1922 (Julian).** P. Tsaldaris, Minister of Communications, asks the Governorate-General of Thrace at Adrianople to replace N. Kontos, head of the
  Soufli office, at once and to put him at the ministry's disposal, after a confidential paper of the Ministry of War. The dossier is described in issue #3479.
- **E19-84, 22 March 1922.** Zacharitsas, acting Governor-General at Kozani: K. Sfikas, former director of posts and telegraphs of Western Macedonia, was reduced in rank and went
  on leave; the telegraphist Kamvasinos took his place; now Sfikas is back and has taken over again. Both have the same rank. Who is to direct until the definitive director comes?
  The museum's records of the next papers fit: E19-82 (16 March), Kamvasinos takes over the direction; E19-85 (19 March) names K. Sfikas as telegraphist second class.

## How the code works
It is the code of `dioikitikon1925`: a printed dictionary, two figures for the page and two for the printed row, a fifth for the case, separate groups for verb forms. The rows are the
same in 1922, 1925 and 1930; only the page labels change.

| Pages of the 1937 printing | Labels of 1922 | Seen on |
|---|---|---|
| 1-10 | 90, 80 ... 00 (100 less ten times the page) | p. 1 = 90, p. 5 = 50, p. 8 = 20 |
| 11-18 | 88-81 | p. 11 = 88, p. 15 = 84, p. 18 = 81 |
| 20-21 | 68, 67 | both |
| 30-36 | 77-71 | p. 30 = 77, p. 35 = 72 |

Between the labels seen, the table is our inference. After page 35 the labels pair with those of 1925 as follows (1922/1925): 58/13, 57/12, 38/64, 34/99, 33/98, 31/96, 49/95, 48/94, 16/83, 13/80, 23/23, 21/21,
96/45, 94/43. The signs of form are 08 for 73 and 09 for 72, with the same rows (`key/forms.tsv`). **The case figures differ**: 1 nominative, 3 genitive, 5 accusative singular, 8 genitive plural; in 1925
they are 5, 6, 8 and 3. Βαθμοῦ has a 9, which we cannot explain.

## How it was tested
Four files were written before the step they speak of (`verification/`). Their order rests on our own clock; no outside time stamp was taken.

| Step | Written before | Result |
|---|---|---|
| PLAN1: words of the draft set against the rows of 1925 | the entries of 1925 were looked at | **mark not met**: 3 of 8 on the same row (4 and 60% were asked) |
| PLAN2: four words looked up in the 1937 printing | its pages were opened | met: 3 of 4 within two rows, all three exact |
| PLAN3: four words of E19-84 guessed from the context | pages 11, 15 and 30 were opened | met: 3 of 4 within one row |
| reading-frozen: E19-84 read from the code | the image of E19-86 was opened | the clear text agrees with all 15 words marked sure and all 12 marked probable (two of the 27 were given as stems, ὁμοι- and βαθμ-); the 28th, the given name, was open |

**What is not blind.** The alignment of PLAN1 was a judgement. Some of its misses were another word than the entry (διευθύνω against διευθυντής), one was a wrong split (λι for ι). The row of ου and the form
signs had been seen, and are not scored. PLAN2 was written after PLAN1 had failed. Before reading-frozen was written, the museum's summary of E19-86 had been read: ὑποβιβασθέντος, Σφήκα and προστριβῶν came after it.

All together, `decode.py`: 24 of the 41 groups have a row to compare, 22 are exact and two are two rows off (ὅς, ἀποφυγή). The best of 100,000 shuffles has 7. This count was made at the end, with the clear texts known.
The other 17 groups rest on the clear texts alone.

## Transcription doubts
- 72368 (E17-166, last line of groups) - read: 72368; checked: image, decode; the second figure could be 9. Page 35 of the dictionary has label 72, and ἡμῶν falls exactly on row 36. This closes the doubt left in #3479.
- 68635 (same line) - read: 68635; checked: image, decode; the fourth figure is written over another. Row 63 is διάθεσις exactly.
- Last words of the draft E17-164 - read: διάθεσίν μας; checked: image, decode; #3479 has διαθέσιμον. The code has two words, διάθεσιν ἡμῶν.
- 84569 (E19-84, second sheet) - read: 84569; checked: image, decode; the 9 is plain. The first four figures are βαθμός, as the clear text has it; the 9 after them is not explained.

## Remaining gaps
- none in the text. The key covers only the words of these two telegrams.

## Escalation
- [x] siblings: records E19-82 to E19-87 read, E17-164 and E19-86 opened; no third telegram in this key was seen. The museum's other files were not searched.
- [x] clear-pages: E17-164 and E19-86.
- [x] known-keys: the key of 1925 gives the rows.
- [x] print: pages 1, 5, 8, 9, 11, 15, 17, 20, 21, 30 and 35 of the 1937 printing were used; the edition of 1922 was not searched for.
- [x] key-rebuild: `key/entries.tsv`.
- [x] retry: not needed.

## Sources
- Philatelic and Postal Museum, Athens, Historical Archive: E17-166 (https://repository.ft-museum.gr/index.php/Detail/objects/43994), E17-164 (43992), E19-84 (45306), E19-86 (45308), E19-82 (45304), E19-85 (45307). CC BY-NC-ND 4.0; no image is included.
- Dictionary: *Ελληνικόν Κρυπτογραφικόν Λεξικόν*, 1937, Venizelos archive item 95422 (https://venizelosarchives.gr/show/95422).

## Credits
Draft E17-164, date and first copy of E17-166: Vincent Johansson (OrjanLax345), issue #3479. Rows, dictionary and form signs of the code: Andrew Beling (ajbeling), `dioikitikon1925`. Key of 1922, copy of E19-84 and the link with E19-86: Brice Dudout, with Claude agents.
No person has checked the copies, the readings or the key.
