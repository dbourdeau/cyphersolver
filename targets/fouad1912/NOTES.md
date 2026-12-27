# Fouad in Paris to the Khedive Abbas Hilmi II in Vienna, 14 October 1912 (catalogue 2922)

Status: read. 136 of 143 code groups (95.1%) by the strict count; the seven holes are three codes that the users had added to the book by hand.
Key state: recovered. A printed code book and a page rule.

[Transcription](transcription.txt) · [key](key.tsv) · [script](decode.py) · [output](decryption.txt) · [reading](reading.md) · [English](translation.md)

## What it says

Fouad is back from Rome, where he went to learn the state of the peace talks between Italy and Turkey. Turkey has tried to change the last agreement. Unless its delegates sign by midnight on Tuesday, Italy will attack on Wednesday; the Balkan coalition is waiting for the result to declare war. He asks the Khedive to telegraph in favour of peace.

The talks at Ouchy ended in peace that same week.

- The three blank codes stand for persons or governments. By the sense 5737 is the Italian government, 5732 a leading man in Rome and 5731 the Turkish government. The contributor suggests Giolitti for 5732; this is a guess and stays out of the reading.
- The contributor takes Fouad for Prince Ahmad Fuad, later king of Egypt. That fits the journey to Rome, but the telegram does not say it. Two facts support it (contributor, 27 December 2026; not checked in the review): the telegram lies in the file "Crowned Heads" (HIL/57), beside letters of the king of Italy; and the Khedive's own code book HIL/155 has only two entries for the name, 3728 "Fouad" and 3816 "Fouad Pacha Prince". "Papa", to whom Saïd will telegraph, is not explained: Ahmad Fuad's own father had died in 1895, so perhaps the father of Saïd is meant. The book prints "61 Papa" between "Papauté" and "Papier", where one expects "Pape", and has no "Pape" (contributor). So "the Pope" cannot be excluded, but it gives little sense here.

## Key

F.-J. Sittler, *Dictionnaire abréviatif chiffré* (4th edition, 1879, [Google Books](https://books.google.com/books?id=lFZ9RQuvWCMC)): 100 tables of 100 numbered lines. The users number the tables as they like.

Rule: the last two figures are the line. The first two number the tables backwards: table = 100 minus the number (00 is table 100, 99 is table 1). 4101 is table 59, line 01, *mon*. The contributor found it by trying all simple page and line shifts.

## What was checked

- The rule gives the table and line of all 110 rows (`python decode.py --check`).
- This repository already had 969 lines of the same book, copied in another review (`research/belgium1900_sittler_reading/book_places.tsv`). 24 of the 110 codes stand on lines listed there, and all agree: *ce matin*, *mon*, *maintenant*, *demain*, *absurde*, *accorder*, *italien*, *que*, *pour* and others. The other words stand in the right alphabetical place.
- "Midnight tomorrow, Tuesday": 14 October 1912 was a Monday.
- The code books of the Khedive's office (HIL/150, 152, 154, 155) do not fit (issue #2748 and the sweep of November 2026).
- The transcription was not compared with the scans again in this review.

## Prior work

None found: catalogue search of 16 November 2026, and the 73 pictures of HIL/57 have no clear copy. No wider search in print was made.

## Transcription doubts

- none: two separate copies of the 143 groups agree.

## Remaining gaps

- 5731 (twice), 5732 (twice), 5737 (three times) - blocker: no-key-material (hand-made additions to the printed book; a copy with these lines filled in is not known)

## Escalation

- [x] siblings: HIL/57 screened; no second telegram in this code is known
- [x] clear-pages: no clear copy in HIL/57
- [x] known-keys: HIL/150-155 do not fit; Sittler does
- [x] print: not found; no wider search
- [x] key-rebuild: three codes from the sense only, not used
- [x] retry: two copies agree

## Provenance and licence

Transcription, identification of the book, rule, reading and translation: Vincent Johansson (OrjanLax345) with Google Gemini, issues #2748 and #4292, MIT licence. Catalogue entry: Daniel Bourdeau. No person has checked the reading.
