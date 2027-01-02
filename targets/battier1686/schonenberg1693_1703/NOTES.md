# The States General to Schonenberg, 1693, 1700 and 1703: three enciphered orders in the code of `battier1686`

Status: **already solved**: the office of the States General kept all three orders in clear at the time, and those clear texts survive. Here the numbers were read again with the surviving code book, 1 January 2027: 521 of 535 words (97.4%); from the image alone, 499 (93.3%).

**The clear texts were known to us before this work.** For 1700 and 1703 the clear words stand on the cipher page and were in view while the numbers were copied. For 1693 and 1703 our own report of 25 December 2026 ("Unread Dutch cipher passages") already named a clear text in the register of resolutions (inv. 4600 scans 478-479, inv. 4614 scan 293). For 1693 only the full draft (inv. 4065 scans 210-211) was found after the reading had been hashed. We found no mention of these cipher pages in the archive's description, in the catalogue or in this repository.

| Letter | Cipher | Clear text of the time | Words read | Image alone |
|---|---|---|---|---|
| 13 August 1693, to Madrid | inv. 4065 scan 206 right, 299 groups | draft, same volume, scans 210-211; resolution in the register, inv. 4600 scan 479 | 150 of 155 (96.8%) | 145 |
| 22 December 1700, to Madrid | inv. 4103 scan 228 right, 516 groups | the words under the numbers; also scans 226-227, 229 | 281 of 290 (96.9%) | 265 |
| 17 May 1703, to Portugal | inv. 4123 scan 118 right, 129 groups | the minute beside the numbers; register inv. 4614 scan 293 | 90 of 90 | 89 |

All are Nationaal Archief, The Hague, 1.01.02 (States General). Images are on the archive's site; none is copied here.

## What the letters say

- **1693.** The French fleet is thought to be waiting off Spain for the silver fleet. Schonenberg is to press the court to warn it, to send vessels himself if the court does not, and to ask for orders to defend the Spanish harbours.
- **1700.** Seven weeks after the death of Charles II. Schonenberg is to find out secretly who has influence in Madrid, what the new government thinks, and whether it would enter a new alliance with England and the Republic.
- **1703.** On the treaty with Portugal: Schonenberg is to send the drafts, keep the talks going, not sign, and keep secret that he was told not to sign.

## Who the 1693 page is for

It stands behind the cover of another minute ("Secreet, Mercury den 12 Augusti 1693", to Colyer and Heemskerck), so it can be taken for a letter to them. It opens "Edele, Erentfeste, Wijse, Voorsigtige Heer", to one person. The register of secret resolutions for 13 August 1693 (inv. 4600 scan 479) has the same order in summary, "aen den heere Schonenbergh, geauthoriseert tot het waernemen vande affaires van Staat in Spaigne". The clear letter of the same day to the resident Wolfsen (scan 207) says that orders went also "aen den Heere Schonenbergh in Spaigne", and the draft has the same text as the cipher.

## Key

Code book Nationaal Archief 1.10.29 (Fagel family) inv. 1209, headed for Battier. Feyseel Nur first used it here (`..`), and KubaFracek showed in `../schonenberg1691` that Schonenberg used it in 1691. These three letters show the same book still in use in 1693, 1700 and, for Portugal, in 1703.

`key.tsv` has the values used: 103 words read on the scans of the book for these letters, the rest from `battier1686`. Of the latter all but ten were looked at again on the book. One was wrong: 857 with r is *ofte*, where `../key/dict` has "offe".

## Order of work (our own record)

1. All dense pages of numbers in the archive's machine text of 1.01.02 (5,226 pages) were decoded with the letter table of the book and scored against 60 shuffled tables each. Four pages stand out: the page of `../schonenberg1691` and these three (5.4 to 9.6 standard deviations; the next page has 3.5).
2. 1693: the page was copied by shape and hashed before any value was looked up (SHA-256 `5e263086...`). Key, decode and reading were hashed next. The full draft was found and looked at only after that. The register text was already on our list of 25 December, so this is not a reading of an unknown text.
3. 1700 and 1703: the clear words stand over or beside the numbers, so they were in view when the numbers were copied. These two are not blind readings. Copies hashed before the decode: `1796e084...` (1700), `f1cad352...` (1703).
4. A second agent, given only the images, copied all three pages. 1693: 297 of 299 groups agree. 1703: all 129. 1700: all but seven places. Each difference was settled on an enlarged image (`corrections.tsv`).

After the freeze the 1700 copy was changed in five places (7 15 for 715; 231 with the second figure struck; 294 for 284; 935 for 835; the margin insertion on the alliance moved to its mark), and the 1693 page in one (450 has two figures struck, not one; done in `decode.py`).

## Checks

- `compare_draft.py`: share of the decoded letters in runs of three or more shared with the clear text: 0.920, 0.944, 0.960. With 200 shuffled keys the best are 0.173, 0.173, 0.213.
- `python docs/_replay.py battier1686/schonenberg1693_1703`: every difference between key output and reading is marked.
- Independent check of 1 January 2027, by another AI agent that did not build this package: a new blind copy of all three pages (548 groups), 102 entries of key.tsv and the letter table read again on the photographs of the book, and the count made again. No key entry was wrong; 521 of 535 holds. It differs at one sign, 534 in the letter of 1700 (see below).
- `count.py`: words in [brackets] were put right from the clear text and are not counted. Words in {braces} rest on a sign that the two copies read differently or that one of them marked as doubtful; the image allows few shapes and only one makes sense. They are counted, and left out of the figure for the image alone. Two of them, *Spaigne* (1693 L09, 450) and *gestelt* (1693 L21, 35), carry a "?" for the place of the stroke in our first copy. The checker finds both plain; they are left out of the 499 all the same (with them it would be 501).

Transcription, readings and translations are by AI agents, directed by Andrew Beling. The checks were also made by AI agents. No person has compared the readings with the scans.

## Transcription doubts

- 1693 L04 783 (first figure struck, written over a blot) - read: *den Coningh*; checked: image, decoded text, second copy.
- 1693 L09 450 (struck through 4 and 5) - read: *Spaigne*; checked: enlarged image, second copy.
- 1693 L16 4?3 (middle figure closed up: 6 or 0) - read: 463 *te* (403 is *swichten*); checked: enlarged image, second copy has 403.
- 1693 L21 35 (stroke through the second figure, marked "?") - read: *gestelt*; checked: image, decoded text, second copy, independent check.
- 1700 M03 534 or 584 - the middle figure can be 3 or 8 under the stroke, and the image does not settle it. 534 is *tegenwoordighlijk*, 584 is *teijkenen* (to sign); only 534 makes sense in the sentence. Read: 534; checked: image, decoded text, independent check.
- 1700 M05 18 or 48, M08 231, M10 95, M11 246, M14 96 or 90, M16 46, M18 90, M19 893, M21 694 and 278, M23 24, M25a 294 or 284, M32 935, I01 981, I04 738, I08 987 and 547: each marked as doubtful in one copy or read differently - read as in `transcription_1700.txt`; checked: image, decoded text, second copy. All these words are in {braces}.
- 1703 L12 blot before 85 - read: a struck-out sign; checked: image, second copy.

`docs/_check_reading.py` marks the readings down (13 to 22 words in 100 not in its Dutch word list). The words are those of the code book in its spelling of about 1686; the sense was checked against the clear texts.

## Remaining gaps

- 1693, L09: the cipher has "by hae Spaigne" where the draft has "bij het hof van Spaigne". The clerk struck out a group there and left words out. Only the letter as received in Madrid could show more.
- The other bracketed words are single slips of the clerk, listed in `corrections.tsv`.
- Schonenberg's own letters in this code, if they survive, were not found in the machine text of 1.01.02. His papers and the Fagel archive were not searched page by page.
- Printed editions of the resolutions were not searched.
- The register pages (inv. 4600 scan 479 and inv. 4614 scan 293) were read in the archive's machine text only, not on the image.
