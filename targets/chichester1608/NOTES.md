# Chichester to Salisbury, Howth, 7 April 1608 (catalogue 1040) - printed with its plain text in the calendar

Status: no write-up (the calendar of 1874 prints the plain phrases above their number runs: found already read by others;
this folder only recounts the 56 pairs. Outcome method: read from existing decipherment.)

TNA SP 63/223 no. 69, Sir Arthur Chichester (Lord Deputy of Ireland) to Robert Cecil, Earl of Salisbury, Howth, near
Dublin, "7th of April 1608" as printed (the context is the Earl of Tyrone's flight, so the year may be 1607: not
confirmed). Printed in the *Calendar of the State Papers relating to Ireland, James I, 1606-1608* (Russell and
Prendergast, 1874), no. 634, p. 464, with the closing line "To be expounded by the cipher your Lordship sent unto me."

## What the calendar prints

Four short runs of numbers (14, 16, 18 and 8 numbers, 56 in all, values 6 to 60), each with its plain phrase printed
above it, one number per letter ([texts/calendar_no634.txt](texts/calendar_no634.txt), from the Internet Archive OCR
`calendarofstatep02grea_0`, read on 13 Dec 2026):

- *The partie named* (14 letters)
- *to have had the Lord* (16)
- *Chancellors mony was* (18)
- *his weife* (8)

The catalogue entry (vetting of 29 Oct 2026) said the calendar "prints the numbers unread". That was wrong: the plain
phrases are printed with the numbers, so the passage is read in print. Found by Craig Vander Galien (CraigVG, issue
#1971, 12 Dec 2026), who also counted 53 of 56 positions fitting one table.

## Recount (`python targets/chichester1608/pairs.py`)

34 distinct numbers. Each phrase has exactly as many letters as numbers below it. A table from the 56 pairs gives
a 6-9, c 12, d 14-15, e 16-19, f 20, h 24-25, i 28-29, l 32-33, m 34, n 36-37, o 38-41, p 42, r 46-47, s 48-49,
t 50-51, v 52, w 56, y 60 (a 34-number [pairs.tsv](pairs.tsv)). Three numbers disagree with it: 14 (d once, h once), 26
(i once, e once) and 36 (n twice, h once); taking the most frequent letter per number, 53 of the 56 positions fit. The
three conflicts are probably slips in the calendar's print (or in the contemporary decipherment it follows), not a
different system; not resolved. The values run in runs of two or four per letter, as a nomenclator-free alphabet with
homophones: a 6-9 (four numbers), e 16-19, o 38-41.

## Where the plain text comes from, and what is not done

The plain phrases come from the contemporary decipherment on the original (SP 63/223 f. 69), which was not seen here
(the original is imaged only in Gale State Papers Online). So this is a reading from an existing decipherment (the
calendar of 1874), not a reading made here. Nothing was cryptanalysed: 56 letters. The second numerical passage the
finder mentions, in no. 388 of the same calendar ("600 ... 608 ... Christopher Cusacke"; 600 Lord Howth, 608 a priest),
was glanced at in the OCR and not counted. Other Irish calendar entries of 1606-1608 may print plain text with their
numbers in the same way; not swept.

## Transcription doubts

- none: the numbers are those of the 1874 print as OCR'd and were not compared with the page image; the three conflicts above may be OCR or print slips.

## Remaining gaps

- The three conflicting numbers (14, 26, 36) - blocker: needs-physical-access; only the original (TNA SP 63/223 f. 69, or Gale SPO) can show which is right.

## Escalation

- [x] siblings: no. 388 of the same calendar prints a further numbered passage (not counted).
- [n/a] clear-pages: the plain text is printed in the calendar.
- [n/a] known-keys: Salisbury's own cipher is not in print; the table is rebuilt from the printed pairs.
- [x] print: found in print (CSP Ireland 1606-08, no. 634).
- [n/a] key-rebuild, retry: the table is rebuilt from the printed pairs (above); nothing further to read.
