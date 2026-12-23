# The Dutch envoys in Vienna: two letters with cipher, 1673 and 1675

Nationaal Archief, NL-HaNA 3.01.18 (papers of Grand Pensionary Gaspar Fagel) inv. 279. Two pieces, with no decipherment on their pages:

- **Report of the conference of 15 February 1675**, in French, sent from Vienna on 17 February and signed by Count Waldeck, Heemskerck and Hamel Bruyninx (scans 0203-0205): 701 numbers. Read: 146 of 151 cipher words.
- **Heemskerck, Graz, dated 2 October 1673**, in Dutch (scans 0055-0057): 93 numbers. Read in part: 14 of 21.

The report sets out the allies' war plan for 1675: 155,000 men in five armies, three against France and two against Sweden. The count of what each ally had promised comes to 114,000, so 41,000 are missing, or 13,666 and a third for each of the three powers. The envoys think that neither the Emperor nor Spain can supply them.

We found no decipherment or clear copy of either passage. That does not prove that none exists. The key itself is not ours: it comes from decipherments of the time in the same volume.

## System

One number per letter, 1 to 81, several numbers per letter, in alphabetical blocks: a 1-7, b 8-9, c 10-11, d 12-13, e 14-20, f 21-22, g 23-24, h 25, i 26-32, k 33, l 34-36, m 37-39, n 40-44, o 45-52, p 53-55, q 56, r 57-60, s 61-63, t 64-66, u/v 67-73, w 74-75, x 76, y 77-80, z 81. A point after most words. Numbers above 81 are names.

This is not the cipher of `heemskerck1676` (pull request #3293), which Heemskerck used in Madrid a year later.

## Key

From words deciphered between the lines on scans 0127 and 0163 (July and September 1674). Thirteen numbers have no gloss there and were filled in from the order of the blocks: 6, 22, 29, 31, 32, 39, 48, 49, 54, 72, 76, 78, 79. The two pieces use all of them but 78.

Before the key was frozen, the pages of the report had been seen at reduced size and a few words recognised (such as "cent cincquante mille hommes", "former"); 76 = x rests on that and on the order.

## Test

Key and rule were hashed locally first; there is no public registration.

| scans 0129-0130, left pages, deciphered at the time | result |
|---|---|
| numbers in line with the gloss | 95.6% of 388 (bar 95%) |
| best of 200 shuffled keys | 41.5% |

The share is the longest common run of letters between decode and gloss, over the number of groups. Numbers and gloss were copied by an agent that did not know the key. The protocol also named scans 0126 and 0128; they were not used.

## Reading

- Report, 151 cipher words, frozen key, no correction. Five are slips of the cipher clerk and count as holes: *separie* (separée), *vinnent* (viennent), *concq* (cincq), *quasante* (quarante), *empreur* (empereur). *Susmantionés* counts as a spelling. The sums in the report agree with one another: 30 + 30 + 45 + 50 = 155 thousand; 155,000 less 114,000 (in clear in the table) is 41,000; a third of that is 13,666 1/3 (the third is in clear).
- Graz letter, 21 cipher words: 14 read. The holes are the codes 121, 113 (twice), 108, 82, 96 and the word *partye*, which has a blotted number.
- A second Claude agent transcribed both pieces blind: all numbers the same.

## The date of the Graz letter

The sheet says "2 october 1673". It must be 2 November. Heemskerck's letter to the Griffier, in clear in NL-HaNA 1.01.02 inv. 11671 (scans 0581-0582), is dated Graz, 2 November 1673, and tells the same things: the letters of Baron de Goes, the Rhine bridge near Bingen by letters of 25 October, the departure for Vienna.

That letter is not a clear copy, but it covers the same ground: Goes, the Emperor's minister at the court of Brandenburg, hopes that the Elector will come back to the Emperor's side if subsidies can be found. So 121 is probably the Elector of Brandenburg and 113 the Emperor. They stay holes in the count.

## Prior art, 23 December 2026

- This repository, its issues and pull requests: nothing on inv. 279.
- States General registers (1.01.02): inv. 11673, scan 0110, has the covering letter of 17 February 1675 and the start of the French report in clear. The copyist stops at "de fournir a tout", before the cipher passages. Searches of the machine transcriptions for other words of the report found nothing; they misread French often, so this is not conclusive.
- DECODE, public search: nothing for Heemskerck; Bruyninx gives one key of 1721 (record 2802).
- The inventory of Heemskerck's own papers (NL-HaNA 1.02.01) says that those of this mission are missing.
- Not consulted: Waldeck's papers, the archives in Vienna, and P. L. Müller's book on Waldeck, which may print or summarise the report.

## Transcription doubts

- 57 (scan 0055, "partye", overwritten) - read: 57; checked: image, transcription; the second reader hesitates with 87. Left as a hole.
- 4 (scan 0204, "dannemarcq", blotted) - read: 4; checked: image, decode, transcription.
- 56 (scan 0204, last number of "dannemarcq") - read: 56; checked: image, decode, transcription.
- 51 (scan 0204, "corps") - read: 51; checked: image, decode, transcription; 57 is possible.

## Remaining gaps

- Codes 82, 96 and 108 are open.
- The other cipher letters of inv. 279 mostly have decipherments of the time; only the pages named above are transcribed here.

No image is copied here.
