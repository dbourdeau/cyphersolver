# psrodessa1912: letters from Odessa to the Socialist Revolutionary transport commission, 1912

Status: read in part; every gap is blocked (25 Dec 2026). 54 of 58 enciphered words (0.931) on the key alone. Method: key recovered based on adjacent plaintext. Contributed by Jacob Houtrouw with Claude (issue #3671, CC BY 4.0).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

International Institute of Social History (IISG), Amsterdam, ARCH01038, inv. 261: https://hdl.handle.net/10622/ARCH01038.261. The scans are linked, not copied.

| letter | images | words | holes | read |
|---|---|---|---|---|
| unsigned, 26 May 1912 | 82, 88 | 4 | 0 | 4 |
| M. Nadezhdin, the letter with page "6." | 48, 50 | 20 | 1 | 19 (floor for short texts) |
| M. Nadezhdin, 23 July 1912 | 58, 60 to 63 | 30 | 3 | 27 (0.900) |
| "N.T.", 15/28 August 1912 | 41 | 4 | 0 | 4 |

The contributor counts 55 of 58, with *Жоржъ* on image 63 as read. Its first figure is under a blot and only the recipients' letter gives it, so it is a hole here. *Кулика* on image 61 also has a blot, but the blind copy reads the figure (11/7), and the key gives л for it.

Image 33 (Nadezhdin, Petersburg, 20 August 1912) is left out of the count. The recipients struck its fractions through and wrote the solution below, so the text is theirs.

## Key

K. D. Balmont's poem «Межъ подводныхъ стеблей», 16 lines. A fraction is line over letter. Nadezhdin and the writer of 26 May count every letter; N.T. skips the hard sign. Line 6 is not the printed line ("Тонкоствольные стебли ростутъ"): the letters need "Неподвижно глядятъ и ростутъ", of which places 8 to 17 are not tested. The poem has no ф, щ or э; щ is written in clear.

The contributor put the recipients' letters back in their places and recognised the poem. Passages the recipients had left open and the key reads: Mark Slonim's address (image 61), most of image 63, images 58, 82, 88 and 41.

## Checks

- `python decode.py --check`: all fractions looked up again under the two rules; the same letters as in the issue.
- The review could not open the institute's image server (its certificate is not valid at present), so the figures were not compared with the scans.
- A sealed test of the contributor on images 137 and 141 missed: they are in other keys.
- Not checked: the poem in print, the slip on image 47.

## Transcription doubts

- Three figures with two copies - read: the first of each pair; checked: decode (image looked at by the contributor, not by the project); image 48, *Горц*: 1/2 or 7/2; image 48, *Жорж*: 4/3 or 4/8; image 60, *Базарная*: 3/3 or 3/9 (two copies differ).
- Second circled number on image 41 - read: 71, perhaps 41; checked: decode (image looked at by the contributor, not by the project); one copy only.
- Twelve figures changed after the key was known - read: as in the transcription; checked: decode (image looked at by the contributor, not by the project); the blind copy has all twelve as in the final copy (contributor).

## Remaining gaps

- Two words on image 61, "[?]илодоровская" street and "[?]отинато-сарло" house - blocker: illegible; both begin with a sign in clear that cannot be read.
- *Кулик[?]* on image 48 and *[Ж]оржъ* on image 63 - blocker: illegible; a figure under a blot.
- The fractions of image 33 - blocker: illegible; struck through by the recipients.

## Escalation

- [x] siblings: images 137 and 141 tried, other keys; `../psrtransport1911` and `../psrnotebook1907` are other keys.
- [x] clear-pages: the clear parts and the slip on image 47 used.
- [x] known-keys: no known key fits.
- [x] print: the names searched on the web by the contributor; Mark and Vladimir Slonim are known in Odessa, the identification is the contributor's.
- [x] key-rebuild: the poem is known; line 6 is a variant.
- [x] retry: the blots looked at in two copies.
