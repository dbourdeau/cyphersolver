# Christiaan Constantijn Rumpf to Gaspar Fagel, Stockholm, March and April 1676, and one letter of June 1675 (Nationaal Archief 3.01.18 inv. 368)

Status: in progress (25 December 2026: 78 of 108 cipher words sure; the code words can still be worked on).

**Three passages without decipherment read in part, a fourth decoded.** The key of [rumpf1675](../rumpf1675/NOTES.md) opens the letters of 1676; words deciphered at the time in letters of March to September 1676 complete it. The numbers were copied and read by AI agents only; no person has checked them.

| letter | scan | cipher words | sure | probable | open |
|---|---|---|---|---|---|
| 1. 23 February / 4 March 1676 | 10 | 34 | 31 | 1 | 2 |
| 2. 8/18 March 1676 | 13 | 25 | 15 | 4 | 6 |
| 3. 22 March / 1 April 1676 | 17 | 34 | 27 | 0 | 7 |
| 4. 19/29 June 1675 | 33 | 15 | 5 | 6 | 4 |

The count was 72 sure, 13 probable and 23 open before scan 16 was used, and 75, 11 and 22 after it; scans 41, 42 and 46 gave the rest. A fifth letter, 15/25 March 1676 (scan 16), was deciphered in large part at the time; it gives words to the key, stands in `reading_nl.md`, and is not in the count.

A word is sure when the key gives it letter for letter without a value taken from the context. Nearly all the open words are code numbers for names and set terms. On scan 10 the day in February looks like 13; ten days before 4 March 1676 is 23 February. Letter 4 is dated 1675 and stands out of order in the volume.

## What the letters say

1. A Swedish minister ("Syne Extie") tells Rumpf in confidence of two different instructions he has drafted: one to be signed by the King and all [836], the other by the King and "the good party".
2. A minuted order of the King is reported, sent to [840], not to harm or attack [247].
3. Rumpf hopes that the general [1966] may be concluded in June or July, if Olivencrantz (Johan Paulin Olivecrantz) accepts the commission and comes over. The letter names him in clear in the sentence before the cipher.
4. Fears that one side only plays for time (June 1675).
5. A well-meaning gentleman of the [837] tells Rumpf in confidence how the general [1966] could be hastened; the credit of the French party in Stockholm is said to be much lessened.

## Key

- **One or more numbers per letter, 4 to 83, in alphabetical blocks.** Of 52 numbers in the table of `rumpf1675`, 47 are letters; all but one keep their value (77 was *t* there, called a likely slip; here it is *u*, from the context).
- New from the decipherments of scan 20: a 4-7, d 15, l 37-38, p 56, u/v 73-75, w 78, x 80; numbers from about 84 to 130 are empty and stand between words; 256 *London*, 342 *vrede*, 418 *soude*, 427 *werden*, 129 *cancelier*.
- New from scan 24, after the test: f 24, m 40, p 55, w 79. From the context of the passages: o 54, q 60, u 77.
- New from scan 16: **1989 *werden***, the only code number there with a word of the time over it. 54 and 77 stand there under *hooge* and *selver*, so they no longer rest on the context.
- New from the letters of 11/21 August and September 1676 (scans 41, 42, 46), [rules](verification/PROTOCOL-4.md) hashed first: **834 *Co:*, the King** (six places, both copies), **1875 *sal*** (one place) and 1868 *syn* (not in our passages). 1989 *werden* stands there three times more.
- **Where the numbers come from.** In a note after the letter of August 1676 (scan 42) Rumpf tells Fagel that they are taken from the common cipher of the Generality and from the great alphabet of the Province of Holland, whose first word is *Duytslandt* and whose last words are *Reciprocatie* and *Voorslaegen*. We have not found that list.
- `key.tsv` gives the source of every value.
- **Letter 4 is in the other cipher**, the three runs of 24 found by Gustav Fagerlind in inv. 367 (issue #3244), here starting at h (60 = h). The key maker chose it among 24 starting letters.

## Tests

The first [protocol](verification/PROTOCOL.md) and the [second](verification/PROTOCOL-2.md) were hashed before the copies and the keys before each test (`verification/hashes.txt`; hashes made on our machine only).

- **First pass, copies 900 pixels wide: failed.** Two blind copies agreed on 44 % of the groups at best (limit 75 %). No passage was tested.
- **Second pass, images of 5,000 pixels.** Two new blind copies agree on 1,133 of 1,136 groups. The three differences were settled on the image before the key was used.
- **Letters written over the numbers on scan 24, never used for the key: 0.843 of 223 letters; best of 200 shuffled keys 0.332. The bar was 0.85, so this test was missed by 0.007.** The table of 1675 alone, with only the gaps inside its blocks filled and 77 taken out, gives 0.740 (best shuffled 0.323).
- Part of the loss came from the search window of the script, too short for three words of the last line. With a wider window, set after the score was seen, the same key gives 0.892 (best shuffled 0.381). This does not replace the test.
- **Passages without decipherment, once each, score of the letters as Dutch against 2,000 shuffled keys: none did as well**, on scan 10, 13 or 17 (`verification/RESULT-plain.txt`).
- **Scan 16, a second test of the last key as it stood, [rules](verification/PROTOCOL-3.md) hashed first: 0.933 of 164 letters in 34 words; best of 200 shuffled keys 0.360; bar 0.85: passed.** Two new blind copies agree on 459 of 463 numbers. The search window was fixed in advance, wider than on scan 24, and doubtful words over the numbers were left out, so the two scores are not strictly comparable. The miss on scan 24 stands.
- Scan 17 was measured before scan 16 was used. It shares code words with scan 16 and can no longer serve as a test; nor can 10, 13, 16 or 24. The words from scans 41, 42 and 46 are read off the page; they are not a test.
- Letter 4: the starting letter chosen scores -1.71, the next best -3.97.

Seen before the protocols: about 30 numbers of scan 10, compared by eye with the table of 1675, and one row of scan 20. The scripts of the tests need a Dutch text corpus that is not in this folder (letters of Johan de Witt, journals of Constantijn Huygens the younger, secret resolutions of Holland, from archive.org).

## Transcription doubts

- 4 (d13, line 5) - read: 4; checked: image; copy D had 9; both are *a*
- 36 (d10, line 9) - read: 36; checked: image, decode; the first figure looks like a 9; gives *k* in *geteckent*
- 85 (d13, line 1) - read: 85; checked: image; blotted; an empty number either way
- 24 (d13, line 3) - read: 24; checked: image; the sense wants an *e* (17-23), so a slip of the clerk
- 24 (d17, line 3) - read: 24; checked: image, decode; blot on the 4; gives *f* in *off*
- 19 (d16a, line 2, 17th; line 16, 10th; d16b, line 1, 13th; line 3, 14th) - read: 19; checked: image; one copy had 29
- 76 (d16a, line 8) - read: 76; checked: image; no value; the margin has *beliefde*
- *Olivencrantz* and the word before *dheer Senateur* (scan 17, in clear, just before the cipher) - read: Olivencrantz, sure; [Sael.?], doubtful, perhaps *Saeliger*, the late; checked: image (one reader)

## Prior art, 25 December 2026

- This repository, its issues and pull requests: nothing on these letters; inventory lines name the volume, and `research/hunt_2026-12-23/nordic2/README.md` lists it as not yet viewed. Issue #3244 (Gustav Fagerlind) is about inv. 367.
- **Not checked:** clear copies in the States General's registers of 1676 (1.01.02), printed editions, DECODE. We do not say that there is no clear copy.

Photographs: Nationaal Archief. No image is copied here.

## Remaining gaps

- The code words 247, 269, 367, 377, 836, 840, 1392, 1823, 1966, 1978, 1985. Scan 16 has 836 and 1966 again, but whoever deciphered it left them as numbers, also in the margin ("den Generael 1966"). On scans 41 and 42 many code numbers are also left without a word.
- Guesses from the sentences, not in the key and not counted: 836 the senators, 1966 the peace, 1985 the work, 1979 and 1980 *was* and *waren*; 377 and 378 the States General or the State.
- Best next step: the code list Rumpf names, the great alphabet of the Province of Holland, or other letters of the 1670s written with it. Scans 34 to 42, 46, 53 and 77 have now been looked at in full size; none has the open numbers. The rest of the volume was seen in small images only.
- 71 37 (scan 13) and 82 (scan 17): no word found.
- Letter 4: 17, 41, 1490 and 1814; the words written over the other codes need a reader used to the hand.
