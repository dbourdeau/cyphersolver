# The Duke of Gandía to Don John of Austria, Bosco, 26 October 1575 (BNE Mss/783, f. 612)

Status: read in part, open avenues. 190 of 208 words (91.3%); most holes are letters lost in the inner margin.
Key state: recovered for syllables; two signs from the sense, one unread.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11982, one letter of eight. Madrid, Biblioteca Nacional de España, Mss/783, f. 612r-v ([scan](https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2), images 530-531): 28 lines of cipher; the heading, the farewell and a postscript are in clear.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What it says

Philip II had sent the duke to make peace between the old and the new nobles of Genoa. They have left the city at last, with the King's authority kept, and brought the cardinal away, "which was no small thing". They will meet at Casale in six days to deal with the government of the republic. He asks Don John for quick orders, because agreement will be hard, and trusts that the truce will be settled.

## Key

- One sign gives the consonant and a mark gives the vowel; an angle above adds r or l; a dot above doubles the letter; a stroke above makes a null.
- Words have numbers with a bar above, or signs of their own (*tis* vuestra alteza).
- It is not the key of f. 597 (`targets/zuniga1575`) or of f. 324 (`targets/zuniga1573`).

## How it was found

Diego de Zúñiga's letter of 9 October 1575 (ff. 603r-604v, [signs](letter_9oct_transcription.txt)) has its text written out at the time on ff. 606r-607r ([text](letter_9oct_period_text.txt)). Carlos Ortega (coforfe), with Claude Code, built the table from the two, with the last 24 lines set aside: the frozen table gave 0.87 similarity there, the best of 200 shuffled tables 0.31 (his record). It then gave a value to 97.5% of the groups of the duke's letter. `7` = *o* (ten times) and `lis` = *su magestad* (twice) were added from the sense.

## What was checked

- The review applied the key to all 28 lines: 510 groups, 92 different, the same output as the contributor's.
- It tried his frozen table on the whole letter of 9 October: 0.93 similarity to the text of the time, best of 100 shuffled tables 0.16.
- The reading has the letters of the key output, but for *que* (the signs give *ve*) and one l in *qual*.
- The signs were not compared with the scan. No person has checked the signs or the reading.

## Prior work

No reading found by the contributor. The letter is not in Pacini, *Fonti spagnole sulla crisi genovese del 1575-1576*, which prints others of the same days with the same facts (nos. 222, 229, 234). Other editions and archives were not checked.

## Transcription doubts

- *servicio* (f. 612r.16) - read: 9-, first q-; checked: image, decode (by the contributor)
- *s[eñor]i[a]* (f. 612r.13) - read: s i; checked: image, decode (by the contributor); over a blot, doubtful
- the last signs of most lines of f. 612v - read: not read; checked: image, decode; lost in the inner margin, open

## Remaining gaps

- line ends lost in the inner margin, about 12 words - blocker: needs-physical-access (a photograph with the volume opened wider)
- *su magestad* twice, *señoria*, *que* - blocker: no-key-material

## Open avenues

Other letters of 1575 in this key, by Gandía or Zúñiga, could show the sign `lis` and the sign `7` with a text beside them.

## Escalation

- [x] siblings: the letter of 9 October, with its text of the time, gave the key
- [x] clear-pages: ff. 606-607 used
- [x] known-keys: not the key of f. 597 or f. 324
- [x] print: not in Pacini; other editions not checked
- [x] key-rebuild: all syllables have values
- [x] retry: doubtful signs looked at again on enlarged images (by the contributor)

## Provenance and licence

Transcriptions, key, reading and translation: Carlos Ortega (coforfe) with Claude Code, issue #4171, CC BY 4.0 (https://github.com/coforfe/carta-gandia-1575).
