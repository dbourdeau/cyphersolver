# lotti1486: Luigi Lotti, Rome, to Niccolò Michelozzi, 10 November 1486 (catalogue 11371, c. 33r)

Status: no write-up (record in results.json only: deciphered at the time) · read in part · 37 of 40 cipher words (92.5%), with the notes of the time between the lines.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Who read it before us.** Notes of the time between the lines give nearly every cipher word. What is new here: the copy of the signs, the key taken from the notes, and the English. All of it is by Tarruck Wheeler with Claude (Anthropic), issue #4782, CC BY 4.0. Not an independent solution.

## The letter

Florence, Biblioteca nazionale centrale, Ginori Conti 29.83, c. 33r; [BNCF Teca, image BNCF0003831633](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003831633). One leaf from Rome, dated 10 November 1486 and signed "Tuus L.". The other letters of this group carry the signature of Luigi di Andrea Lotti (`targets/lotti1485`). Lotti does not know what is being arranged with the pope. The friend says that he does not believe the understanding Lorenzo is working on with the pope will succeed, and that the pope says: if a plan inside does not succeed, he will not lack one with those outside.

## The cipher

139 signs: signs for letters, with two or three for most common letters, signs for ll, ss, tt, et and che, and three signs for whole names (pope, Lorenzo, Siena). It is not the key of `targets/lotti1485`: signs that look alike have other values. The key is in key.tsv; its sign names belong to this letter only.

## Count and test

`python targets/lotti1486/decode.py --test` writes decryption.txt, checks words.tsv and counts: 35 words as the key gives them, 2 completed by the note over them (Sanesi, *intelligentia* with a blot), 3 open. The contributor made the key from lines 5 and 6 and tried it on line 7: match with the notes 0.907, best of 1,000 shuffled keys 0.382. The contributor had seen the notes of line 7 while copying it. Eleven values rest on one place each.

The review saw the image of the whole leaf and the words of the notes, but did not compare the copy sign by sign. No person has checked it.

## Remaining gaps

- PI7 (barred pi with a 7) before *mettere* and QX (crossed Q) after *Siena*, line 6 - blocker: no-key-material; one occurrence each; the note over QX looks like "ce" and "ty" and is not explained.
- QP (plain q) with an o after *disegno*, line 7 - blocker: too-short; one occurrence; the note has "di" there.

## Escalation

- [x] siblings: the five other letters of the group (`targets/lotti1485/michelozzi`) use another key.
- [x] clear-pages: the clear text of the letter and the notes between the lines were used.
- [x] known-keys: the lotti1485 key tried by the contributor; no better than shuffled keys.
- [x] print: two web searches by the contributor found no printed text; Arrighi's study of Lotti (Interpres 15) and the notes of the *Lettere* of Lorenzo de' Medici were not seen.
- [x] key-rebuild: key made from the notes.
- [x] retry: the copy checked again by the contributor against the scan, 29 December 2026.

## Who

Tarruck Wheeler with Claude (Anthropic). The leaf was found in Daniel Bourdeau's paging of the Ginori Conti papers (catalogue 11371).
