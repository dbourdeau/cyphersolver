# psrbakunote1911: a note smuggled out of the prison of Baku, c. 1911, to A. A. Argunov

Status: read; key recovered from ciphertext-only (2 Jan 2027). 21 of 24 enciphered words (0.875). The recipient had solved the note; his pencilled solution is in the same file and had been seen before the solver was run (see Key). Contributed by Aliaksei Karatynski with Claude.

## The note

International Institute of Social History (IISG), Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 262](https://hdl.handle.net/10622/ARCH01038.262), image [164](https://access.iisg.amsterdam/iiif/image/14B93449-8B25-4191-AAFC-1EEC53E0A48E/full/full/0/default.jpg); the recipient's solution in pencil is image 163. The scans are linked, not copied. The inventory describes the group (inv. 259-264) as letters mostly from Russia, "a few in code", and does not name this note.

A man held in Baku under another man's name, or an invented one, writes to "Andrei Aleksandrovich Arg…", that is A. A. Argunov (1866-1939), one of the leaders of the Socialist Revolutionaries. He writes most of it in clear and enciphers what could harm him: where he is, that he has not been identified, the name he is held under, and an address for letters. Article 132 of the Criminal Code of 1903 concerned the making and keeping of forbidden writings meant to be spread. The signature is "малолѣтній" (the minor). His real name is not known to us.

The note has no date. The sheets beside it in the file are dated 13 December 1911 (image 162) and 17 September 1911 (image 165), and the whole file is 1909-1913; hence c. 1911.

It is another system than `../psrriga1912` and `../psrtransport1911` (pages of a book) and `../psrodessa1912` and `../psrletter1908` (poems).

## Key

A table of 12 rows. Each row is one alphabet of 28 letters (no ё, й, і, ъ, ь, э, ѣ, ѳ), begun at a letter of the key word and carried round. A fraction a/b is row a, place b: 7/5 is the fifth letter of the row that begins with ж, which is л. Down the first column stands ВОЗДЕРЖИВАЮС, that is *воздерживаюсь* ("I abstain") without its last letter, for which the alphabet has no sign. The writer may take any row for any letter, so the cipher is homophonic; the 129 signs have 70 different fractions. `key.tsv` has the table.

How it was found: the contributor's assistant (Claude) saw the pencilled solution on image 163 first and chose the note for that reason. It then ran a solver that was given the fractions only and was told neither the solution nor that the first letters make a word. The first run used seven trial alphabets and gave nearly the true key, with an error left in the text; the alphabet was corrected from that output, and with it the solver gives the key word by itself. So the method is ciphertext-only, but not by someone who had no idea of the text.

## Checks

- `python decode.py --check`: the output of the key, unedited, compared with the files, and the words of `words.tsv` compared with it. The reading departs from the key in two places, both marked (Transcription doubts).
- `python solve.py 200`: the search again, with a small language model made from the key book of `../psrriga1912` (66,878 letters), so that it runs inside the repository. From all signs it finds 11 of the 12 rows; row 9, used by 7 signs, comes out wrong, and a wrong key scores higher than the true one (-2.967 against -3.052): the model is small and of another kind of Russian. From stretches 6 to 10 alone, the address, it finds 9 of 12, and with these rows 39 of the 46 letters of stretches 1 to 5, which it was not given, come out right.
- The same search on the 129 signs in 200 random orders: mean -3.668, sd 0.098, best -3.442. The true order is 7.2 sd above the mean.
- The contributor's first run used a model of 30 Russian novels, which is not in the repository. There the true key itself had the best score, -2.35; 200 random orders gave mean -3.56, best -3.21 (9.9 sd).
- The recipient's pencilled solution (image 163) agrees with the reading. The hand was not identified.
- Two copies of the figures, the second made without the first, by the same model family: 129 signs each, two differences, both at struck-over figures.
- Nikolaevskaya and Persidskaya, now Istiglaliyyat and Murtuza Mukhtarov streets, do cross in Baku.
- No person has compared the figures with the scan or checked the reading.

## Transcription doubts

- Stretch 6, fifth sign (4/6) - read: к by the key, [у] in the reading; the word is угол, and 6/4 gives у, so the writer seems to have turned the two numbers round. Counted as a hole.
- Stretch 6, 4/# - read: [д] in Персидской; the lower number is under ink. Counted as a hole.
- Stretch 1, after 7/4 - read: nothing; the rest of the word after Бакинск is blotted out. "Prison" would fit and is a guess. Counted as a hole.
- Stretch 9, last sign (6/10) - read: щ; the second figure of the lower number is smudged, and the second copy has 6/19?, which the table does not have.
- Stretch 8, 9/7 and 2/15 - read: й and я; struck over. The second copy has 2/7? for 9/7.
- Stretch 6, 1/7, 1/13 and 2/8 - read: и, о and х; struck over or smudged, and the words they stand in are clear.

## Remaining gaps

- The blotted word after Бакинск and the blotted figure in Персидской - blocker: illegible.
- Who the writer was - blocker: no-key-material; the memorial lists of political prisoners of 1929 and 1934, in machine-recognised text, name nobody who fits. The papers of the Baku police would be the place to look.

## Escalation

- [x] siblings: no other letter in this table was found in the parts of inv. 160, 179 and 262 to 264 that the contributor looked at.
- [x] clear-pages: the clear part of the note and the recipient's solution read.
- [x] known-keys: the books and poems of the sister folders are other keys.
- [x] print: nothing found on the note, its names or its key word (web, this repository, 1 January 2027). Printed collections on the party's history were not read page by page.
- [x] key-rebuild: the whole table is known.
- [x] retry: the doubtful figures looked at again on the scan.
