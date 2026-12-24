# Letter on a truce or peace, very probably Gian Filippo Fieschi to the Duke of Milan (ASMi cart. 1597 no. 157; DECODE R5457, catalogue 2413)

Status: read (112 of 117 cipher words, 95.7 %)

## Document

One leaf, 414 signs in 117 cipher words, 5 holes, with clear Italian words between the runs. The leaf carries no name, place or date; the 1450 of DECODE is a placeholder. The writer speaks to *la S.V.*, would not bind himself to a person whose sign is open (probably the King of Aragon), was told by the Doge of Genoa that there was no hope of a truce, and then saw it concluded all at once.

The cipher is the one the Milanese chancery registered on 21 May 1455 for Gian Filippo Fieschi (next section). So Fieschi is very probably the writer, the Duke of Milan, Francesco Sforza, very probably the reader, and the letter is later than 21 May 1455 unless the key was in use before it was registered.

## Cipher and key sheet

Letter signs, two or three for all but three of the letters; signs for *che*, *como*, *non*, *per*, *la S.V.* and for persons; and nulls.

- `key.tsv` is the first key, recovered from the ciphertext alone by Mikael Hammarlind and posted on 23 December 2026, before the sheet was found. Its values are unchanged.
- `key_sheet.tsv` has the values of the contemporary key sheet, which the contributor found and reported on 24 December 2026 (issue #3333): Cremona, Biblioteca Statale, ms. Albertoni 97 (DECODE R2853, image P72, left page), headed "1455 die 21 maij Mli / Cum M.co d. Johannephilippo de Flisco". `decode.py` uses this file. The text under the first key is kept in `r5457_decryption_first_key.txt`.

An AI agent for the maintainers compared the values with the image of the sheet (a copy of image P72 downloaded from DECODE on 17 December 2026 and still held; 1755 by 1196 pixels for two pages, not in this folder). Result:

- Of the 42 signs to which the first key gave a letter, 40 are on the sheet with the same letter. The triangle is h on the sheet, not l. The dotted pi, used once, is not there; the plain pi is, with the same value d.
- *che*, *como*, *non* and *per* agree, and so do the four nulls of the first key.
- New from the sheet: v with dots is q; ff, S and 22 are nulls (the first key took 22 as *et*); q with a raised a is *la S. V.ra*; barred q with a raised a is *Dux Janue*, the Doge of Genoa. The earlier proposals *quella*, *quale* and *quello* fall. The maintainers' proposal q for v with a dot is confirmed.
- Two signs stay open; see Remaining gaps.

The sheet was read with the first key already known, so this comparison is not blind.

## Test

`python docs/_validate.py r5457` with the values of the sheet (409 read signs, 56 types, it-cinquecento: key -2.091 a letter, random keys -4.433, z 10.1; key fitted to shuffled text -2.761 at best): **pass**. The first key gave -2.022 and also passed. `python targets/r5457/decode.py --check` reproduces the decryption, checks that every departure of the reading from the key is marked, and prints the counts.

The contributor's held-out test of the first key gives 312 of 357 letter signs in agreement (87 %), and none of 8,000 shuffled keys reached the real score. It was not run again here.

The count was 113 of 127 with the first key. The total fell because three signs taken as *et* and four unread signs are nulls, and because three single letters l became the h of *he* and *ho*. A sign for a name or for *la S.V.* counts as one word. The count depends on *la S.V.* for the four signs with a raised a; without them it would be 108 of 117 (92.3 %). One more hole would give 111 of 117 (94.9 %), under the bar; *stato* (row 9) and *intender* (row 5, the dotted pi) each rest on one doubtful sign.

## Transcription doubts

- `Cb` (row 4, *obligar*) - read: b; checked: image, decode; the contributor's first list had CT (u). Changed here on 23 December 2026; the contributor reported the same correction on 24 December.
- `.l` (row 9, *stato*) - read: t; checked: image, decode, key sheet; the first list had + (c). Enlarged, the short left arm is a dot run into the stem; the c in *cosa* (row 8) has two long arms. The contributor reports the same with medium confidence.
- `?` (row 8, *desidero*) - read: open; checked: image, decode; a blot covers all but a stem, a short bar and a dot. The word needs r, and the dotted T of the sheet would fit. Kept as a hole.
- `V.` (row 12, *quela*) - read: q; checked: image, decode, key sheet; v with dots on both.
- `qa` (rows 7, 9, 11, 12) - read: la S.V.; checked: image, decode, key sheet; no bar, and the raised mark is a clear a. On the sheet the mark over *la S. V.ra* is small and blurred, not a clear a like the one of *Dux Janue*. The value rests on the missing bar, on the flat mark of *vuy* (the only other unbarred q with a letter above), and on the words around it (*dia*, *suo*, *quela*).
- `q~` (rows 2, 13) - read: open; checked: image, decode, key sheet; no bar, and the raised mark is like an n. It may be a quick *la S. V.ra* or the sheet's *vuy*.
- `q"` (rows 2, 4) - read: open; checked: image, decode, key sheet; a barred q with a mark like n in row 2 and like two short strokes in row 4.

## Remaining gaps

- The person sign `q"`, 2 places - blocker: open-codes; the sheet has three such signs that differ only in a small raised mark: *Rex Aragonum*, *Veneti*, *Florentini*. *Rex Aragonum* is taken from the sense. A sharper image of the sheet could settle it.
- `q~`, 2 places - blocker: open-codes; *la S.V.* or *vuy*. Both address the reader, so the sense is the same.
- One letter under a blot (*desidero*) - blocker: illegible.

One AI-assisted reader made the sign list. A blind second copy has not been made.

## Escalation

- [x] siblings: the leaf stands alone in catalogue 2413; no other record of cart. 1597 in this hand was found when the box was sorted (targets/sforza1597).
- [x] clear-pages: no clear copy; the clear words between the runs agree with the reading.
- [x] known-keys: the key sheet is Albertoni 97, image P72, left page (contributor, 24 December 2026; checked here on the image). Before that, a quick look at the sheets of cart. 1597 (115) and cart. 1598 (93) showed no match.
- [x] print: no edition of the text found; see Prior art.
- [x] key-rebuild: every sign of the leaf looked up on the sheet; two stay open.
- [x] retry: the text was made again with the values of the sheet.

## Prior art

DECODE has the record without a decipherment (status N/A). No reading was found in this repository, in the AI Decipherment Register (HCPortal, copy of 23 December 2026) or, by the contributor's report, in Tomokiyo's Cryptiana and by phrase searches. Cerioni (1970), who edits Sforza keys, was not seen. The contributor found no earlier mention of the match with the key sheet in the issues of this repository.

## Provenance and licence

Transcription, key, reading, translation and the match with the key sheet are by Mikael Hammarlind (issue #3333, 23 and 24 December 2026), who gives them under CC BY 4.0. Claude was used for the work. An AI agent for the maintainers put the text into the files here, marked every place where the reading departs from the key, counted the words, looked at samples and at all the doubtful signs on the image, and compared the key with the sheet. No person is recorded as having compared the signs with the images. The images are DECODE's and none is in this folder.
