# filipinas1897civil: 22 telegrams of Spanish governors in the Philippines, 1888 and 1896 to 1898

Status: read in part (Andrew Beling, with AI agents, 2 January 2027). 19 telegrams are read, two in part, and one is decoded but not read.

**What is new and what is not.** 14 of the 22 telegrams have no clear text of the time that we could find (287 cipher words, 261 exact, 90.9%): f8662_im962, f8662_im926, f8662_im927, f8662_im929, f0170_im162, f0170_im185, f6208_im177, f6208_im182, f6208_im188, f9361_im664, f9361_im687, f9361_im692, f8780_im034, f6695_im564. **The other eight were already solved by the office**: letters over the numbers, or a clear copy beside them. For these we add the key and the exact wording of the numbers, not unknown news. All eight were compared with our text word by word. The clear copy contradicts one word: in f8662_im940 the numbers give *pudieran*, the clerk wrote *pudiera*. It is not counted.

| | Telegrams | Cipher words | Exact from the key | Without a doubtful number |
|---|---|---|---|---|
| All | 22 | 504 | 409 (81.2%) | 383 (76.0%) |
| On the disk | 19 | 417 | 358 (85.9%) | 334 (80.1%) |
| Disk, held back (Tests, 1) | 4 | 28 | 26 (92.9%) | 21 (75.0%) |
| Without clear text of the time | 14 | 287 | 261 (90.9%) | 244 (85.0%) |

**The count, one rule for everything.** A cipher word is a word between ⟦ ⟧ in `reading.md`. It is *exact* when every letter comes from the number as written, by the key file as it stands. A word with even one letter that the numbers do not give has a square bracket there and is not counted. "Without a doubtful number" leaves out, besides, every exact word with a number that carries a "?" in `transcription.txt`. A number carries one when the picture allows another shape or when our two copies differed there; the same numbers, and no others, stand in `doubts.tsv`. `verification/count.py` makes the count again from the texts and stops if they and the table disagree. The count covers all 22 telegrams, also the three that are not on the disk. One of them, f8662_im964, has 32 words and none exact, and pulls the figure down. The count of `docs/_replay.py` is a little higher (415 of 502), because it treats u and v, and i and j, as one letter, counts *pudieran* and leaves out two words.

No person has compared the readings with the scans.

[Spanish text](reading.md) · [English](translation.md) · [numbers](transcription.txt) · [unedited output of the keys](decryption.txt) · [one line for every telegram](telegrams.tsv)

The army used another system at the same time: [filipinas1897](../filipinas1897/NOTES.md).

## Two examples

**A night steamer** (f8662_im924, San Isidro, 20 August 1896, the days when the Katipunan was discovered). The governor of Nueva Ecija to the Governor General:
> Vapor que hace travesía Calumpit Cabiao otra vez sube aquí. Llegó ayer once noche sin aviso reglamentario, salió seguida igual forma marchando sin luces. Parecióme sospechosa llegada y salida silenciosa. Hoy subió también. Llamé patrón.

"The steamer that makes the crossing between Calumpit and Cabiao came up here again. It arrived yesterday at eleven at night without the notice the rules demand, and left at once in the same way, moving without lights. Its arrival and silent departure seemed suspicious to me. Today it came up again too. I called the master." Two clear words are taken from the clear copy: the form has "segund" for *seguida* and "hay" for *hoy*.

**Private business by official cipher** (f6208_im188, 28 August 1897). To the civil governor of Batangas, on a form dated at Manila. The form, as far as we could see it, names no sender:
> Invite hasta dos mil pesos en cartas pago Caja Depósitos que den hasta con un diez por ciento de bonificación.

"Put[?] up to two thousand pesos into letters of payment of the Caja de Depósitos, which are given with up to ten per cent discount." The numbers give *invite*; *invierta*, "invest", may be meant.

## The papers

The papers belong to the National Archives of the Philippines, Manila, Spanish documents, and were filmed by the Genealogical Society of Utah. They were read in the FamilySearch viewer, with a free account. No image is included here, only film and image numbers. In an id, `f0170_im447` is image 447 of image group 007920170. The catalogue names the National Library in Manila as the owner of the series Deportados when it was filmed.

| FamilySearch image group | Microfilm | Series | Box or bundle on the film | Telegrams | Images gone through one by one |
|---|---|---|---|---|---|
| 007638662 | 1504261 | Deportados, 1849-1898 | Deportados 1886-1887 (the film also holds papers of 1888 and 1896-97) | 12 | 913-975 |
| 007918780 | 1681026 items 1-2 | Correos, 1800-1899 | B 354 (cont.) 1874-1898; B 355 1865-1898 | 1 | 1-157, 242-301 |
| 007920170 | 1627807 | Guerra, 1773-1898 | Box 61 (cont.) 1860-1898; Box 62 1860-1898 | 2 | 5-234, 388-533 |
| 007926208 | 1680999 items 1-2 | Correos, 1800-1899 | B 386 (cont.) 1872-1898; B 387 1871-1898 | 3 | 170-203 |
| 007926695 | 1680277 items 1-2 | Correos, 1800-1899 | B 148-149 1860-1898 | 1 | all |
| 007929361 | 1627806 | Guerra, 1773-1898 | Box 59 (cont.) 1846-1858; Box 60 1864-1897; Box 61 1897-1898 | 3 | 655-779 |

**Where a clear text was looked for.** The machine-made full text of FamilySearch was searched for the word "Clave" and for common openings of telegrams. The machine text misses many telegrams, so the bundles around the finds were then gone through image by image, in the ranges of the table. Every telegram lies inside one of these ranges, with the images before and after it. Clear copies and letters over the numbers were noted on the way. One agent did this, on page views, and nobody has repeated it. The other parts of the films were not seen. Of the print, five books and two articles were searched ([PRIOR_ART.md](PRIOR_ART.md)).

## How the cipher works

**The disk (19 telegrams).** Two rings. One carries 38 numbers in this order: 1, 2, 3 ... 21, then 38, 37, 36 ... 22. The other carries the letters. Counted from *a*, they stand at these steps:

a 0, b 1, c 2, d 4, e 5, f 6, g 7, h 9, i 10, j 12, l 14, ll 16, m 17, n 18, ñ 21, o 22, p 23, q 24, r 26, s 27, t 29, u 30, v 31, x 34, y 36, z 37. The other twelve steps never occur.

The heading sets the rings. "Clave 23" means that 23 stands three steps before *a*. Another form, "Clave A en 35", puts the letter A over the number 35.

**One passage by hand** (f6208_im177, 27 August 1897): "Clave A en 35 [...] 23 17 35 5 35".
1. A stands over 35. On the ring 35 is followed by 34, 33 ... 22, then 1, 2, 3 and so on.
2. From 35 to 23 is 12 steps: j. To 17 is 30 steps: u. 35 itself is a. To 5 is 18 steps: n. 35: a.
3. *Juana*. The telegram goes on in clear: "no va mañana porque aunque está de pie sigue", and the last numbers give *molesta*: "Juana does not go tomorrow, for although she is up she is still unwell".

**M en 17 (f6208_im188).** The numbers 1 to 28 stand each for one letter (`key_m17.tsv`); 24 is u and v. One telegram only.

**The table of 1888 (f8662_im962, f8662_im964).** Two-figure numbers, several for a letter (`key_1888.tsv`). The table was found from the telegram of 8 March. That of 7 March uses the same table with every letter moved on four places. It has many numbers that the other lacks. Their letters are known only from the office's clear copy and are not in our key file, so none of its words is whole from the key. It stays "decoded, not read" although its text is known.

## How it was found

- The disk: four telegrams (f0170_im162, f0170_im185, f6695_im564, f8662_im924) were solved one by one from the numbers, by simulated annealing with Spanish letter groups. The four solutions then proved to be one ring in four positions.
- The step of x (34) was found last, from f8662_im940 and f6208_im182, after the key had been stamped.
- f8662_im940 is headed 22 and needs 24. A clerk of the time noted the same on the sheet.

**What was seen before decoding.** The clear pages beside f8662_im936, im940, im947 and im964, the letters over the numbers of im916 and im932, and the clear text on im951 had been on the screen before these telegrams were decoded. For these seven we do not claim a blind reading. The four telegrams that gave the disk were solved from the numbers alone. One of them, f8662_im924, has a clear copy on the next image: it was solved by 06:40 GMT, when the key was stamped, and the image of the copy was first saved at 07:11.

## Tests

1. The disk was hashed and the hash stamped by an outside time server on 2 January 2027 at 06:40:17 GMT. The images of four telegrams, f6208_im177, im182, f8662_im926 and im932, were first saved after that, between 07:08 and 07:20 GMT (they were drawn by lot later): 26 of 28 words are exact. Of these, *existe* in f6208_im182 needs the letter x, and the step of x was found later from this telegram and f8662_im940. So the stamped key gives 25 of 28. On f8662_im932 the clerk's letters stand over the numbers.
2. `verification/heading_test.py` tries all 38 positions on the 19 telegrams: the setting used is first in 19; above every shuffling in 19.
3. The clear texts of the office were compared word by word with all eight telegrams that have one: image 925 for f8662_im924 (its first line is cut off in our view), 935 for im936, 938-939 for im940, 949 for im947, the form itself for im951, 965-966 for im964, and the letters over the numbers of im916 and im932. They agree, but for *pudiera* in im940. Spellings such as Katipunan for *Catipunan* are not counted as differences. In f8662_im924 the clerk left gaps at the same two places where we fail. In f8662_im947 he wrote "causas ap orit pues o delito", which he underlined, for *causa por supuesto delito*.
4. f8662_im951: its first sheet (image 950) was worked only after everything else. With the heading "Clave 16" it gives *minuciosas pesquisas*, *visita domiciliaria*, *la logia masónica denunciada*, as the clear text on the same form has it. In the name Artacho the numbers give *artacio*.
5. `replay.py` decodes everything again with the key files. Every difference is marked in the text.

Every telegram was copied twice: once by the agent who worked on the key, before decoding, and once blind by a helper who saw only the pictures. Where two copies differed the place was looked at again in an enlarged view. The recorded comparisons cover 10,769 numbers, 539 of them twice; the first eight army telegrams were compared separately. In them 84 places differed. The first copy was wrong in 15 of them, the second in 3, and 66 stayed doubtful.

**Error rate.** At the end another agent of ours, who had not worked on the key, copied twelve telegrams blind, 1,551 numbers. 23 of them (1.5%) differ from ours. 18 stood at places that we had marked doubtful. The other five (0.3%) were not marked: nos. 3, 88 and 234 of f8780_im273, nos. 21 and 33 of f8780_im269. We looked at them again on the pictures, kept our number, which the checker also had as a possible shape, and marked all five. The same agent wrote its own program from the description in these notes: it decodes all 98 telegrams as `decryption.txt` has them.

## Transcription doubts

53 numbers are doubtful on the picture or were decided between the two copies. They stand in `doubts.tsv` with the other possible shapes, here in brackets.

- no. 1 14 (11,4); no. 5 35 (38); no. 31 38 (58); no. 48 68 (58); no. 82 27 (24,21); no. 86 64 (69); no. 117 37 (39); no. 161 49 (f8662_im964) - read: as given; checked: image, blind second copy, decode
- no. 2 24; no. 72 26 (28,25,20) (f8662_im962) - read: as given; checked: image, blind second copy, decode
- no. 15 1; no. 27 27 (37); no. 35 1 (f8662_im932) - read: as given; checked: image, blind second copy, decode
- no. 84 21 (31); no. 92 37 (34,39); no. 165 5; no. 178 10 (1?) (f8662_im924) - read: as given; checked: image, blind second copy, decode
- no. 4 53 (5 3); no. 184 31 (21); no. 235 7; no. 298 31 (21); no. 304 3 (f8662_im947) - read: as given; checked: image, blind second copy, decode
- no. 95 22 (32); no. 116 23 (22,28) (f8662_im951) - read: as given; checked: image, blind second copy, decode
- no. 31 35 (36) (f8662_im926) - read: as given; checked: image, blind second copy, decode
- no. 21 15 (18); no. 30 16 (15); no. 35 23 (25,28,2?); no. 54 28 (27,2?); no. 86 22 (32); no. 102 15 (16) (f8662_im929) - read: as given; checked: image, blind second copy, decode
- no. 232 5; no. 234 27 (21); no. 238 22 (28) (f0170_im162) - read: as given; checked: image, blind second copy, decode
- no. 3 35 (75); no. 15 30 (90); no. 30 94 (24); no. 38 14 (12); no. 39 31 (91) (f6208_im182) - read: as given; checked: image, blind second copy, decode
- no. 25 03 (05); no. 30 11 (71) (f6208_im188) - read: as given; checked: image, blind second copy, decode
- no. 14 14 (12); no. 38 8; no. 81 28 (29) (f9361_im664) - read: as given; checked: image, blind second copy, decode
- no. 7 7; no. 71 19 (49); no. 72 28 (38,23,26); no. 76 24 (34) (f9361_im687) - read: as given; checked: image, blind second copy, decode
- no. 9 31 (34,39); no. 55 21 (24,20); no. 78 37 (39,34) (f9361_im692) - read: as given; checked: image, blind second copy, decode
- no. 28 7; no. 116 21 (24,28) (f6695_im564) - read: as given; checked: image, blind second copy, decode

## Limits

- No person has compared the readings with the scans. All copies are by AI agents, from page views and not from downloaded scans.
- The key of f6208_im188 rests on one telegram, and that of 1888 on one: the second of 1888 only uses it.
- *Habeño* (f8662_im924) is not understood. The clerk wrote the same and underlined it.
- f6208_im188 and f9361_im664 name no sender in the views that we had. f9361_im664 is marked "Cavite de Malacañang", the palace of the Captain General. That he wrote either of them is not proved.
- In f8662_im926 the first letter of "Santa Potenciana" is unclear; it could be "Punta". f8662_im927 has "Sta Potenciana".

## Remaining gaps

- 95 words with one or more letters that the numbers do not give, marked [ ] in `reading.md` - blocker: no-key-material; slips, or numbers without a value. The office's draft would settle those without a clear copy.
- f8662_im964, numbers without a value - blocker: too-short; only one telegram uses the table in this position. Another telegram of 1888 or the table itself would settle them.
- f8662_im929 breaks off at the foot of the sheet (*dicidese salires*) - blocker: needs-physical-access; the next sheet is not on the film.
- f8662_im947 and f8780_im034, read in part - blocker: no-key-material; 21 of 50 words and one of 3 have a slip or a missing letter. The office's clear copy gives the sense of the first.

## Escalation

- [x] siblings - all telegrams in these systems that we found on the twelve films are here; the army's are in [filipinas1897](../filipinas1897/NOTES.md)
- [x] clear-pages - found for eight telegrams, and compared
- [x] known-keys - no key in the repository has this ring of 38 numbers
- [x] print - five books and two articles searched ([PRIOR_ART.md](PRIOR_ART.md)); six works not seen
- [x] key-rebuild - 26 of 38 steps have a letter; the others never occur
- [x] retry - a blind second copy of every telegram and a third look at every difference

## Prior work

The offices of the time solved eight of these telegrams on the spot, as said above. No earlier reading of the others was found ([PRIOR_ART.md](PRIOR_ART.md)).

## Credit

Andrew Beling, with AI agents. The agents found the telegrams, copied the numbers, recovered the keys, tested them, searched the literature and wrote this folder. Andrew Beling set the task and the rules. The second copies were made by other agents of ours, who saw the pictures only. This makes the copy independent of the first, but not of the project. The clerks of the Governor General's office wrote the clear copies and the letters over the numbers.

## Files

`decode.py` prints `decryption.txt`. `replay.py` is the adapter for `docs/_replay.py`. `verification/README.md` lists the stamp and the tests.
