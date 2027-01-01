# Numbered list of army addresses of the Socialist Revolutionary Party, c. 1907, page 1

Status: in progress. Page 1 of 15 is deciphered in part: 24 of 29 enciphered words (82.8%; 26 before the correction of 25 Dec 2026).
Method: key recovered from ciphertext-only.
Catalogue: 11846 (stays open).

International Institute of Social History (IISG), Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 743](https://hdl.handle.net/10622/ARCH01038.743), images 6-20. The scans are linked, not copied. The year is inferred from dated papers of the folder.

Files: [numbers](transcription.txt), [key](key.tsv), [output](decryption.txt), [reading](reading.md), [English](translation.md). `python verify.py --check` looks up every number again.

## What it is

A list of addresses in the army: a town, a unit, one or more surnames, mostly in the dative. Page 1 has Tiflis, Baku and Kutais. "Кз." is the Caucasus. "пе (1)" in the headings should be read "пс (1)", parcels, one each: the address book in the same notebook begins "адреса для посылокъ, писемъ и накладныхъ" (addresses for parcels, letters and waybills). By Jacob Houtrouw, issue #3611, 31 December 2026.

## Cipher and key

A book cipher, line/letter on a printed page, as in [psrnotebook1907](../psrnotebook1907/NOTES.md) from the same folder. The hard sign is counted on the key page, but the writer leaves it out in the text (corrected by the contributor on 25 Dec 2026; the first post said that it is not counted). Company and regiment numbers stand in clear. The first row of a page and its first number are not text.

`key.tsv` has 144 places: 108 from the contributor's solver (images 6-9) and 36 read by hand from the words. Six places were changed on 25 Dec 2026 to the letter of the printed text (marked "book"); the old letter stands in the note.

**What the printed text changes on page 1** (Jacob Houtrouw, correction of 25 Dec 2026, 23:26 UTC). The contributor fitted the 144 places to the text on Wikisource, with the old final hard signs put back and the line breaks inferred. With the hard sign counted 120 places agree, without it 111. This fit was not repeated in the review; the review's own fit below did not count the hard sign.

| place | before | now | effect |
|---|---|---|---|
| 7/1, 21/1 | д, а | ч, с | "подп. Орудаобку (?)" becomes "подпоруч. Собку": Second Lieutenant Sobko. 21/1 rests on the line lengths and on the name |
| 3/13 | р | ѣ | "Гарпагри (?)" becomes "Гарпаге (?) и" |
| 19/1 | п | с | "полк" beside 130 Херсонский has a wrong letter |
| 18/8, 18/2 | г, и | в, н | Игнатенко and Арутинову have a wrong letter, if line 18 begins "онъ, сидя" |

The slip in юнк. stands: 17/2 is в, and ю is 18/12. The contributor looked at 19/1 and 18/8 on the scan again: they are not 16/1 and 16/8, which would give the right letters.

**The key page is printed.** João Costa (issue #3871) found that the key pages of psrnotebook1907 come from the *Sbornik* of the publishers "Znanie", book XIII (St Petersburg, 1906). In the review of 25 December 2026 the page of this list was found in the same book: Maxim Gorky, *Мои интервью*, "Один из королей республики", from "сот штук по праздникам" to the hands that embrace the globe. Line 4 begins "нельзя же одеваться", line 5 "карман миллионера", line 10 "существа", line 12 "если он жует". Against [the text on Wikisource](https://ru.wikisource.org/wiki/Мои_интервью_(Горький)) (a later edition without the old line breaks) 100 of the 144 places agree when each line is slid to its best place; the best other passage of the same work gives a score of 44 against 90, and so does the same key with its letters shuffled. The printed page of 1906 was not seen, by the contributor or in the review.

## Checked in the review of issue #3745 (25 Dec 2026, an AI agent)

- Every number looked up again: the same letters as printed by the contributor.
- The strict count agreed with the first post: 26 of 29. With the corrected key it is 24 of 29 (26 Dec 2026): the holes are юнк., Гарпаге (?), полк (130 Херсонский), Игнатенко and Арутинову.
- 9 of the 29 words are surnames; the sense cannot confirm them.
- Not checked: the scans, the seal and its time stamp, the solver runs, the regiments and their garrisons.

## Transcription doubts

- 12, 13 and 18 against each other, 3 against 8, 4 against 7 and 9 - read: as given; checked: image (contributor), decode
- Eight numbers changed after the key was known: 12/4, 18/8, 18/1, 19/1, 12/3, 27/2 and two doubt marks; listed in issue #3745 - read: as given; checked: image (contributor), decode

## Remaining gaps

- Images 7-20 (pages 2-15) - blocker: not-attempted; the contributor posts further pages when they read as well
- юнк. (17/2), Гарпаге (?), полк (19/1), Игнатенко (18/8), Арутинову (18/2) - blocker: workable; the printed page of 1906 with its own line breaks can settle every letter, above all line 18

## Escalation

- [ ] siblings: the other pages; catalogue 11847 has the same key book
- [ ] clear-pages: the clear address lists on images 119-127 and 143-179 are not compared yet
- [x] known-keys: the two books of catalogue 11853 tried by the contributor; neither fits
- [ ] print: the key page in the "Znanie" book of 1906, with its own line breaks
- [ ] key-rebuild: the 144 places fitted to a later edition by the contributor (120 agree); the printed page gives them all
- [ ] retry: after the printed page

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.5: transcription, key, reading and translation, issue #3745, CC BY 4.0. João Costa (joaocpst-code), issue #3871: the key book. No person has compared the numbers with the scans.
