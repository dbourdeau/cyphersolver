# Christiaan Constantijn Rumpf to Gaspar Fagel, Stockholm, March and April 1676, and one letter of June 1675 (Nationaal Archief 3.01.18 inv. 368)

Status: in progress (25 December 2026: 72 of 108 cipher words sure; the code words can still be worked on).

**Three passages without decipherment read in part, a fourth decoded.** The key of [rumpf1675](../rumpf1675/NOTES.md) opens the letters of 1676; words deciphered at the time in a letter of April 1676 complete it. The numbers were copied and read by AI agents only; no person has checked them.

| letter | scan | cipher words | sure | probable | open |
|---|---|---|---|---|---|
| 1. 23 February / 4 March 1676 | 10 | 34 | 28 | 2 | 4 |
| 2. 8/18 March 1676 | 13 | 25 | 15 | 4 | 6 |
| 3. 22 March / 1 April 1676 | 17 | 34 | 24 | 1 | 9 |
| 4. 19/29 June 1675 | 33 | 15 | 5 | 6 | 4 |

A word is sure when the key gives it letter for letter without a value taken from the context. Nearly all the open words are code numbers for names and set terms. On scan 10 the day in February looks like 13; ten days before 4 March 1676 is 23 February. Letter 4 is dated 1675 and stands out of order in the volume.

## What the letters say

1. A Swedish minister ("Syne Extie") tells Rumpf in confidence of two different instructions he has drafted: one to be signed by [834] and all [836], the other by [834] and "the good party".
2. A minuted order of the King is reported, sent to [840], not to harm or attack [247].
3. Rumpf hopes that the general [1966] may be concluded in June or July.
4. Fears that one side only plays for time (June 1675).

## Key

- **One or more numbers per letter, 4 to 83, in alphabetical blocks.** Of 52 numbers in the table of `rumpf1675`, 47 are letters; all but one keep their value (77 was *t* there, called a likely slip; here it is *u*, from the context).
- New from the decipherments of scan 20: a 4-7, d 15, l 37-38, p 56, u/v 73-75, w 78, x 80; numbers from about 84 to 130 are empty and stand between words; 256 *London*, 342 *vrede*, 418 *soude*, 427 *werden*, 129 *cancelier*.
- New from scan 24, after the test: f 24, m 40, p 55, w 79. From the context of the passages: o 54, q 60, u 77.
- `key.tsv` gives the source of every value.
- **Letter 4 is in the other cipher**, the three runs of 24 found by Gustav Fagerlind in inv. 367 (issue #3244), here starting at h (60 = h). The key maker chose it among 24 starting letters.

## Tests

The first [protocol](verification/PROTOCOL.md) and the [second](verification/PROTOCOL-2.md) were hashed before the copies and the keys before each test (`verification/hashes.txt`; hashes made on our machine only).

- **First pass, copies 900 pixels wide: failed.** Two blind copies agreed on 44 % of the groups at best (limit 75 %). No passage was tested.
- **Second pass, images of 5,000 pixels.** Two new blind copies agree on 1,133 of 1,136 groups. The three differences were settled on the image before the key was used.
- **Letters written over the numbers on scan 24, never used for the key: 0.843 of 223 letters; best of 200 shuffled keys 0.332. The bar was 0.85, so this test was missed by 0.007.** The table of 1675 alone, with only the gaps inside its blocks filled and 77 taken out, gives 0.740 (best shuffled 0.323).
- Part of the loss came from the search window of the script, too short for three words of the last line. With a wider window, set after the score was seen, the same key gives 0.892 (best shuffled 0.381). This does not replace the test.
- **Passages without decipherment, once each, score of the letters as Dutch against 2,000 shuffled keys: none did as well**, on scan 10, 13 or 17 (`verification/RESULT-plain.txt`).
- Letter 4: the starting letter chosen scores -1.71, the next best -3.97.

Seen before the protocols: about 30 numbers of scan 10, compared by eye with the table of 1675, and one row of scan 20. The scripts of the tests need a Dutch text corpus that is not in this folder (letters of Johan de Witt, journals of Constantijn Huygens the younger, secret resolutions of Holland, from archive.org).

## Transcription doubts

- 4 (d13, line 5) - read: 4; checked: image; copy D had 9; both are *a*
- 36 (d10, line 9) - read: 36; checked: image, decode; the first figure looks like a 9; gives *k* in *geteckent*
- 85 (d13, line 1) - read: 85; checked: image; blotted; an empty number either way
- 24 (d13, line 3) - read: 24; checked: image; the sense wants an *e* (17-23), so a slip of the clerk
- 24 (d17, line 3) - read: 24; checked: image, decode; blot on the 4; gives *f* in *off*

## Prior art, 25 December 2026

- This repository, its issues and pull requests: nothing on these letters; inventory lines name the volume, and `research/hunt_2026-12-23/nordic2/README.md` lists it as not yet viewed. Issue #3244 (Gustav Fagerlind) is about inv. 367.
- **Not checked:** clear copies in the States General's registers of 1676 (1.01.02), printed editions, DECODE. We do not say that there is no clear copy.

Photographs: Nationaal Archief. No image is copied here.

## Remaining gaps

- The code words 247, 269, 367, 377, 834, 836, 840, 1392, 1823, 1875, 1966, 1978, 1985, 1989. The volume has a letter of 13/23 March 1676 (scan 16) with a long cipher passage deciphered at the time that uses numbers of the same kind; we have only a small image of it. It is the best next step.
- 71 37 (scan 13) and 82 (scan 17): no word found.
- Letter 4: 17, 41, 1490 and 1814; the words written over the other codes need a reader used to the hand.
