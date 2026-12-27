# Coenraad van Beuningen to Gaspar Fagel, Westminster, 5/15 February 1678

Status: read (25 December 2026). 81 of 83 cipher words (97.6%); read after matching with key from external sources: the code book survives in the Fagel family archive.

Nationaal Archief, The Hague, NL-HaNA 3.01.18 (Fagel) inv. 251, scan 0048, right side: a small sheet laid on a letter of 25 February; its back, with the docket, is on scan 0050, left. In the writer's own hand, Dutch, half in clear and half in code: 129 numbers. Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, issue #3900, 25 December 2026, CC BY 4.0.

There is no decipherment on the letter. In a postscript in clear the writer asks Fagel to decipher it himself, so that it goes "door geen andere handen" (through no other hands).

## The code book

Nationaal Archief 1.10.29 (Fagel family) inv. 1208, 35 scans, "Cijffer voor d'Heer van Citters in Engelandt". About 5,300 numbers with the words in alphabetical order: letters 2 to 99 and the commonest words on a loose sheet, the word list from 237 on, with a, b, c, d or f before the number for the second to the sixth thousand, then places and English names. In a letter a comma joins the numbers of one word; a point or colon ends it.

`key.tsv` has the letters and the 50 word codes of this letter, with the scan of the book for each. The rest of the book is not copied. The key of `beuningen1676` (letters of 1675 to 1677) is another code.

**The match.** The contributor compared the book with the words that Fagel's clerk wrote above the numbers in three letters of the same weeks (inv. 251, scans 0022R, 0034R-0035L and 0042R): 82 words, 50 codes, all fit apart from endings. Twelve of the 50 word codes of this letter are among them; the others rest on the book alone. The book also reads Van Heemskerck's letter from Madrid of 24 July 1681 (inv. 397, scans 0087R-0088L), which has a clerk's decipherment.

## What it says

The Portuguese ambassador has talked with him about peace: the King of France wants it, and it could be had if Ypres were given for Tournai. Van Beuningen showed no curiosity and said that neither the matter itself nor the offensive alliance between the King and the States allows such a proposal to be discussed. He would not speak with the King about it either. He takes it for an attempt "om te sien of er kans om vast gestelde te esbranleren", to see whether what is settled can be shaken. The alliance of England and the States had been signed at The Hague on 16/26 January 1678.

## Checks

- `python -I -B decode.py` decodes `transcription.txt` with `key.tsv`, compares every word with `reading_nl.md` and writes `decryption.txt`: 129 numbers, 81 of 83 words.
- The review looked at the sheet and at two places of the code book (d 561 *verhoogd*, d 861 *den Con: van Vrankr:*). The 82 glossed words were not compared.
- Team CIARA (Claude Opus 5.5, no person; issue #4210, 26 Dec 2026) copied the 129 numbers from the scan before opening this folder and looked up every word code in the code book before opening `key.tsv`: 128 of 129 numbers agree (the other is b58, see Transcription doubts); all 98 letters, the 23 codes of the loose sheet and the 27 of the book agree after a second look. The count of 129 was known to that reader. All copies are by Claude models.
- Both copies of the numbers were made by the same reader. The writer's 4 and 9 are much alike. No person has checked them.
- In clear, "jae" (line 12) could be "soo", and "plight" (line 14) is not sure.

## Prior art

- `targets/beuningen1676/evidence/inv_notes.txt` (Feyseel Nur's survey, issue #22) lists the letter as unglossed, in a "new-style key". No reading in the repository, in another issue or in the HCPortal AI register (copy held in the project).
- Print: six web searches and eight searches in Delpher by the contributor, nothing. Roldanus (1931) and Franken (1966) on Van Beuningen not seen.
- DECODE: not searched.

## Transcription doubts

- d 561 (line 2) - read: d 561; checked: image, decode; the book has *verhoogd*, the sense asks for d 861, the King of France
- 62 (line 3, *kond[e]*) - read: 62; checked: image, decode; the key gives *kondi*, 26 would give *konde*
- 4 and 9, much alike in this hand - read: as in `transcription.txt`; checked: image, decode; the words come out with the figures as copied

- b58 (line 4, *Geven*) - read: b58; checked: decode, image (Team CIARA, issue #4210); the sign before 58 has the shape of this writer's 6, not of the six other b's, but 658 is *Behooren*, which gives no sense; b58 stays because of the sense. If it is a slip like d 561, the count is 80 of 83

## Remaining gaps

| gap | blocker |
|---|---|
| Line 2, d 561: the book has *verhoogd* (raised). The sense asks for d 861, the King of France | no-key-material: a slip of the writer |
| Line 3, 8 22 80 72 62: the book gives *kondi*, the sense asks for *konde* (26 for 62) | no-key-material: a slip of the writer |

## Escalation

- [x] siblings: the three glossed letters of the same weeks agree with the book.
- [x] clear-pages: none for this letter.
- [x] known-keys: the code book is the key.
- [x] print: nothing found; two biographies not seen.
- [x] key-rebuild: not needed.
- [x] retry: the two slips compared with the book.

No image is copied here.
