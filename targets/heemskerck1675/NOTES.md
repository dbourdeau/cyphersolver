# The Dutch envoys in Vienna: three pieces with cipher, 1673-1675

Nationaal Archief, NL-HaNA 3.01.18 (papers of Grand Pensionary Gaspar Fagel) inv. 279. Three pieces, with no decipherment on their pages:

- **Report of the conference of 15 February 1675**, in French, sent from Vienna on 17 February and signed by Count Waldeck, Heemskerck and Hamel Bruyninx (scans 0203-0205): 701 numbers. Read: 146 of 151 cipher words. **Already known: printed in clear in 1867.**
- **The Emperor to Count de Souches, Vienna, 20 July 1674**, extract in German (scans 0132-0134): 748 numbers. Read: 127 of 145. **Already known: a Dutch translation of the time lies next to it** (scans 0131-0132).
- **Heemskerck, Graz, dated 2 October 1673**, in Dutch (scans 0055-0057): 93 numbers. Read in part: 15 of 21.

The report sets out the allies' war plan for 1675: 155,000 men in five armies, three against France and two against Sweden. The count of what each ally had promised comes to 114,000, so 41,000 are missing, or 13,666 and a third for each of the three powers. The envoys think that neither the Emperor nor Spain can supply them.

The Emperor's letter orders de Souches to send 8,000 men, mostly infantry, to Bournonville's weak corps on the Rhine, and to stay with the allies with the rest.

Only the Graz letter has no known clear text; we found none, which does not prove that none exists. Neighbouring views opened on 23 December 2026: 0053, 0054, 0058 and 0059; none found. The key is not ours either: it comes from decipherments of the time in the same volume.

## The printed report

J. G. von Rauchbar, *Leben und Thaten des Fürsten Georg Friedrich von Waldeck*, vol. I (Arolsen, 1867), pp. 380-383, prints the whole report from Waldeck's papers (free text at archive.org, item 10020918bsb). We found it after our reading was finished and hashed. `verification/rauchbar_1867_p382-383.txt` copies the part that is in cipher here.

- Every figure agrees: 155, 30, 30, 45, 50, 114, 16, 5 and 41 thousand, and 13,666 1/3.
- It settles the clerk's slips *separie* (separés), *concq* (5), *quasante* (41) and *empreur* (Empereur). For *vinnent* it has another wording, "pourroient estre destinées".
- Small differences of wording: "formé" for *fournyes*, "pour continuer la guerre" for *pour la guerre*.

P. L. Müller, *Wilhelm III. von Oranien und Georg Friedrich von Waldeck*, vol. I (The Hague, 1873), pp. 36-37, only sums up the mission in a page. The report and its figures are not in his machine-read text (three scans at archive.org searched).

## System

One number per letter, 1 to 81, several numbers per letter, in alphabetical blocks: a 1-7, b 8-9, c 10-11, d 12-13, e 14-20, f 21-22, g 23-24, h 25, i 26-32, k 33, l 34-36, m 37-39, n 40-44, o 45-52, p 53-55, q 56, r 57-60, s 61-63, t 64-66, u/v 67-73, w 74-75, x 76, y 77-80, x or z 81. A point after most words. Numbers above 81 are names.

The clerk of the German extract uses only one or two numbers per letter (25 different numbers for the letters) and writes many word endings in clear: `23 14 25 7 36 66`en = gehalten.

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
- German extract, 145 cipher words, same key, unchanged: 127 read. The holes are 6 name codes, 4 words where 81 has to be z (the frozen key had x), 6 clerk's slips (such as *itehen* for stehen) and 2 doubtful words. This was not a blind test: the key was known while copying, and the Dutch translation had been read. The check is the translation, which follows the reading sentence by sentence as far as it goes (it stops at "uijt mancquement").
- The same translation gives four codes: 112 the Empire, 121 Lüneburg, 129 Münster, 201 Swedes. For 121 see "The same key in inv. 275". 120, a place or river, stays open.
- Graz letter, 21 cipher words: 15 read. The holes are the codes 121, 113 (twice), 108, 82 and 96. The word *partye*, with an overwritten number, was a hole until 24 December 2026: see "Transcription doubts". With the glosses of inv. 275 for 113 and 121 it would be 18 of 21; 108, 82 and 96 stay open, so the letter is still read in part.
- Second Claude agents transcribed all three pieces blind: all numbers the same (one deleted number on scan 0132 was read as valid).

## The same key in inv. 275

After the counts above were made, we looked for more letters in this key. Hamel Bruyninx, the resident in Vienna, uses it in four letters to Fagel in NL-HaNA 3.01.18 inv. 275: 7 April 1675 (the second letter of that day, scans 0011-0013), two of 16 February 1676 (0098-0102) and 20 February 1676 (0102-0103). He names it himself: a postscript on scan 0102 says that the cipher of Heemskerck, from when he was there, was used. All four are deciphered between the lines or in the margin by a hand of the time, so there is nothing new to read. They confirm the key and add names:

| number | gloss | scan |
|---|---|---|
| 81 | z (Creytz, Windisgratz, Magasyn) | 0012, 0013, 0101 |
| 39, 76 | m, x (moeste; executie, perplexiteyt), two of the numbers we had filled in | 0011, 0012, 0013 |
| 113 | the Emperor | 0102 |
| 121 | the Elector of Brandenburg | 0012, 0013 |
| 123, 124, 125, 126, 127 | Lüneburg, Celle, Hanover, Wolfenbüttel, Osnabrück | 0011-0013 |
| 135 | Their High Mightinesses | 0013, 0102, 0103 |
| 145, 193, 201, 206 | France, Spain, Sweden, Denmark | 0011-0013, 0103 |

So the Graz letter speaks of the Elector of Brandenburg coming back to the side of the Emperor. In the extract of 1674, "[121]ische und Braunsweigische succurs" should then be the help from Brandenburg and Brunswick. The Dutch translator wrote Lüneburg, which is 123 in this key; whether the slip is the translator's or the cipher clerk's, we cannot tell. The counts are left as they were. One agent read these glosses; the four letters are not transcribed here.

## The date of the Graz letter

The sheet says "2 october 1673". It must be 2 November. Heemskerck's letter to the Griffier, in clear in NL-HaNA 1.01.02 inv. 11671 (scans 0581-0582), is dated Graz, 2 November 1673, and tells the same things: the letters of Baron de Goes, the Rhine bridge near Bingen by letters of 25 October, the departure for Vienna.

That letter is not a clear copy, but it covers the same ground: Goes, the Emperor's minister at the court of Brandenburg, hopes that the Elector will come back to the Emperor's side if subsidies can be found. This agrees with the glosses of inv. 275: 113 the Emperor, 121 the Elector of Brandenburg. Both codes stay holes in the count, which was made before.

One detail does not fit well, and we leave it open: the neighbouring scans 0058-0059 hold the back of a letter endorsed at the time "uyt Graets, 2. October 1673", and a small note in clear signed by Heemskerck, dated Graz, 5 October 1673. If those dates are right, he was in Graz in early October too.

## Prior art, 23 December 2026

- This repository: the harvest of 11 November 2026 has the inventory line of inv. 279 as a raw hit (`research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`, line 4067). It was never made a lead. No issue or pull request on inv. 279. The `new cipher` credit is asked under the rule in issue #2630.
- Printed: the report of 1675, in Rauchbar 1867 (see above).
- States General registers (1.01.02): inv. 11673, scan 0110, has the covering letter of 17 February 1675 and the start of the French report in clear. The copyist stops at "de fournir a tout", before the cipher passages. Searches of the machine transcriptions for other words of the report found nothing; they misread French often, so this is not conclusive.
- DECODE, public search: nothing for Heemskerck; Bruyninx gives one key of 1721 (record 2802).
- The inventory of Heemskerck's own papers (NL-HaNA 1.02.01) says that those of this mission are missing.
- Not consulted: Waldeck's papers, the archives in Vienna, and editions for the Emperor's letter of 20 July 1674.

## Transcription doubts

- 57 (scan 0055, "partye", overwritten) - read: 57; checked: image, transcription; the second reader hesitates with 87. On 24 December 2026 two more Claude agents, without the key or any text, read this strip of the 5000 px image: both give 57 first (60 and 65%) and 87 second. The rule, hashed before (locally), was to accept 57 if both chose it. 87 is also above the letters of this key, which stop at 81. Now counted as read. Their copies, and the same check for `wolfsen1673` and `wijngaerden1673`, are in `verification/blind_2026-12-24/`.
- 4 (scan 0204, "dannemarcq", blotted) - read: 4; checked: image, decode, transcription.
- 56 (scan 0204, last number of "dannemarcq") - read: 56; checked: image, decode, transcription.
- 51 (scan 0204, "corps") - read: 51; checked: image, decode, transcription; 57 is possible.

## Remaining gaps

- Codes 82, 96, 108 and 120 are open. For 121 the Dutch translation of 1674 disagrees with the glosses of inv. 275.
- Scan 0131-0132: the Dutch translation has been copied by one reader only.
- The other cipher letters of inv. 279 mostly have decipherments of the time; only the pages named above are transcribed here.
- Looked at in reduced images, for more letters in this key: inv. 274 (Vienna, 1672-73, 132 scans) and inv. 275 (Vienna, 1675-78, 163 scans). Every cipher passage seen has a decipherment of the time; those of inv. 274 and the first letter of 7 April 1675 look like other ciphers (most numbers from 3 to 31). A single cipher word in a clear page could have been missed. Inv. 276 was not looked at.

No image is copied here.
