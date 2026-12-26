# Numbered list of army addresses of the Socialist Revolutionary Party, c. 1907, page 1

Status: in progress. Page 1 of 15 is deciphered in part: 26 of 29 enciphered words (89.7%).
Method: key recovered from ciphertext-only.
Catalogue: 11846 (stays open).

International Institute of Social History (IISG), Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 743](https://hdl.handle.net/10622/ARCH01038.743), images 6-20. The scans are linked, not copied. The year is inferred from dated papers of the folder.

Files: [numbers](transcription.txt), [key](key.tsv), [output](decryption.txt), [reading](reading.md), [English](translation.md). `python verify.py --check` looks up every number again.

## What it is

A list of addresses in the army: a town, a unit, one or more surnames, mostly in the dative. Page 1 has Tiflis, Baku and Kutais. "Кз." is the Caucasus. What "пе" and "(1)" in the headings mean is not known.

## Cipher and key

A book cipher, line/letter on a printed page, as in [psrnotebook1907](../psrnotebook1907/NOTES.md) from the same folder. The hard sign is not counted. Company and regiment numbers stand in clear. The first row of a page and its first number are not text.

`key.tsv` has 144 places: 108 from the contributor's solver (images 6-9) and 36 read by hand from the words. Three hand-read places carry one word each on page 1 (19/1, 12/3, 18/8); without them the count is 23 of 29.

**The key page is printed.** João Costa (issue #3871) found that the key pages of psrnotebook1907 come from the *Sbornik* of the publishers "Znanie", book XIII (St Petersburg, 1906). In the review of 25 December 2026 the page of this list was found in the same book: Maxim Gorky, *Мои интервью*, "Один из королей республики", from "сот штук по праздникам" to the hands that embrace the globe. Line 4 begins "нельзя же одеваться", line 5 "карман миллионера", line 10 "существа", line 12 "если он жует". Against [the text on Wikisource](https://ru.wikisource.org/wiki/Мои_интервью_(Горький)) (a later edition without the old line breaks) 100 of the 144 places agree when each line is slid to its best place; the best other passage of the same work gives a score of 44 against 90, and so does the same key with its letters shuffled. The printed page itself was not seen.

## Checked in the review of issue #3745 (25 Dec 2026, an AI agent)

- Every number looked up again: the same letters as printed by the contributor.
- The strict count agrees: 26 of 29. The holes are юнк. (17/2 gives в), Гарпагри (?) and Орудаобку (?).
- 9 of the 29 words are surnames; the sense cannot confirm them.
- Not checked: the scans, the seal and its time stamp, the solver runs, the regiments and their garrisons.

## Transcription doubts

- 12, 13 and 18 against each other, 3 against 8, 4 against 7 and 9 - read: as given; checked: image (contributor), decode
- Eight numbers changed after the key was known: 12/4, 18/8, 18/1, 19/1, 12/3, 27/2 and two doubt marks; listed in issue #3745 - read: as given; checked: image (contributor), decode

## Remaining gaps

- Images 7-20 (pages 2-15) - blocker: not-attempted; the contributor posts further pages when they read as well
- юнк. (17/2), Гарпагри, Орудаобку - blocker: workable; the printed key page can settle every letter

## Escalation

- [ ] siblings: the other pages; catalogue 11847 has the same key book
- [ ] clear-pages: the clear address lists on images 119-127 and 143-179 are not compared yet
- [x] known-keys: the two books of catalogue 11853 tried by the contributor; neither fits
- [ ] print: the key page in the "Znanie" book of 1906, with its own line breaks
- [ ] key-rebuild: 144 places; the printed page gives them all
- [ ] retry: after the printed page

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.5: transcription, key, reading and translation, issue #3745, CC BY 4.0. João Costa (joaocpst-code), issue #3871: the key book. No person has compared the numbers with the scans.
