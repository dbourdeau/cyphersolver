# malcolm1800: Captain John Malcolm to Harford Jones, Shiraz, August 1800 (lead 3963)

Status: read in part, open avenues (25 Dec 2026). 115 of 136 cipher words (0.846) come out of the key as written. The other 21 have a reading but carry a slip of the copyist, and count as holes because the key was rebuilt here. Method: read after matching with key from external sources. Contributed by Jacob Houtrouw with Claude Opus 5.6 (issue #3659, CC BY 4.0).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Document

British Library, India Office Records, IOR/L/PS/9/76/134, on the Qatar Digital Library: https://www.qdl.qa/archive/81055/vdc_100109378775.0x000001 (figures on images 2 to 7 of 8). Record: https://searcharchives.bl.uk/catalog/041-003711042.

1. One sentence of Malcolm's covering letter (image 2).
2. An abstract of a letter from Hajee Khuleel, signed by Malcolm (images 3 to 5), with names and some words in figures.
3. A second letter from Hajee Khullel, Yezd, 10 Rabi I (1 August 1800), nearly all in figures, signed by R. Strachey as assistant (images 5 to 7).

## Key

`key.tsv`: 55 figures. The family is that of `../morier1808` and `../malcolm1810` (Brice Dudout). Two rules from this letter shorten the table of 1810:

- The digits 1 and 2 are blinds. Struck out, they leave the real figure: 510 is 50, 1327 is 37. So 13, 14, 15, 18, 19, 41, 52 and 81 in the table of 1810 are 3, 4, 5, 8, 9, 4, 5 and 8 with a blind digit.
- A stroke over a figure doubles its letter. In the letter of 1810 a dot does the same: 107 of its 108 dots double a letter that the word needs (issue #4218, `../malcolm1810`).

## Tests (contributor)

The letter was read while it was copied, so the reading is not a blind test. The key was then sealed and tested:

- On Malcolm's letter of 15 July 1810 it does as well as the table of `../malcolm1810` (80.9% against 81.7% of longer words in an English list). The bar was eight points better, so this test failed. Twenty shuffled keys reach 8.0% at most.
- On the first 40 cipher words of IOR/L/PS/9/67/91 (23 March 1810), which the clerk deciphered himself, 38 agree and two are abbreviations.

## Checks

- `python decode.py --check`: key and rules applied again give the text of the issue.
- Not checked in the review: the figures against the images (the library's site stops scripts), IOR/L/PS/9/67/91, the printed papers.

## Transcription doubts

Two copies by the same model agree in 748 of 749 figures. "Contributor" = the contributor's AI model; the project could not open the images. The 21 words with a slip of the copyist, all holes in the count:

- image 2, figures 88, 43, 4, 37, 76 - read: Zemaun; checked: image (contributor), decode; 43 for 40 and 76 for 70: z-r-m-a-l; the name is Zemaun elsewhere in the paper
- image 3, figures 65, 53, 68, 8~, 68 - read: Khuleel; checked: image (contributor), decode; 65 written for 6,5 (comma left out); Khullel on image 5
- image 3, figures 53, 43, 36, 4, 1 - read: from; checked: image (contributor), decode; 53 for 35, digits turned round
- image 3, figures 6, 75, 70, 64, 14 - read: King; checked: image (contributor), decode; 14 (m) stands where a null is wanted
- image 3, figures 5, 40, 43, 37, 43, 37, 53, 44 - read: Heraut; checked: image (contributor), decode; 43,37 written twice
- image 3, figures 45, 8, 88, 30 - read: Yezd; checked: image (contributor), decode; 45 (w) for 46 (y)
- image 5, figures 48, 66~, 5, 75, 30 - read: Messhid; checked: image (contributor), decode; 48 written for 4,8 (comma left out)
- image 5, figures 55, 43, 5, 70, 3, 8 - read: Prince; checked: image (contributor), decode; 5 for 75
- image 5, figures 9, 53, 64, 53, 36, 44, 12 - read: August; checked: image (contributor), decode; 36 (o) for 39 (s)
- image 5, figures 30, 39, 44, 82, 310, 22 - read: dated; checked: image (contributor), decode; 39 (s) for 37 (a)
- image 5, figures 73, 8, 88, 3 - read: Yezd; checked: image (contributor), decode; 3 (c) for 30 (d)
- image 5, figures 12, 46 - read: ye; checked: image (contributor), decode; 12 over 46; 82 or 8 is wanted for the e
- image 5, figures 3, 36, 70, 35, 75, 30, 32, 70, 44, 87, 37, 93 - read: confidential; checked: image (contributor), decode; 32 (c) for 82 (e)
- image 6, figures 4, 36, 43, 70, 75, 70, 66 - read: morning; checked: image (contributor), decode; 66 (s) for 64 (g)
- image 6, figures 39, 53, 48, 39, 45, 37, 42, 3 - read: Subswar; checked: image (contributor), decode; 42,3 for 423 or 43: a comma too many
- image 6, figures 44, 5, 36 - read: two; checked: image (contributor), decode; 5 (h) for 45 (w)
- image 6, figures 44, 31 - read: th; checked: image (contributor), decode; raised, after 27; 31 (c) for 5 (h)
- image 6, figures 12, 59, 43, 11, 31, 81 - read: force; checked: image (contributor), decode; the o is missing (null 11 in its place)
- image 6, figures 65, 36, 43~, 36, 48, 79, 43, 9, 44, 82, 66 - read: corroborates; checked: image (contributor), decode; 43 (r) for 36 or 69 (o)
- image 6, figures 6, 70, 95 - read: King; checked: image (contributor), decode; the i is missing
- image 7, figures 55, 85, 53, 87, 66, 98, 36, 83, 11~, 97 - read: provisions; checked: image (contributor), decode; the o is missing: p-r-v-i-s-i-o-n-s
- the stroke in Zummaun (image 6) - read: mm; checked: image (contributor), decode; seen by the first reader only
- Wakalah (image 6) - read: Wakalah; checked: image (contributor), decode; clean from the key, the place was not found on a map

## Remaining gaps

- 21 words with a slip of the copyist - blocker: workable; each has a reading, and a second copy of the packet would settle them. None has been looked for.

## Escalation

- [x] siblings: `../morier1808`, `../malcolm1810` and IOR/L/PS/9/67/91 used.
- [x] clear-pages: the clear words on the same pages give the frame of every sentence.
- [x] known-keys: the key of 1808/1810 fits.
- [x] print: Kaye, *The Life and Correspondence of Major-General Sir John Malcolm*, vol. 1 (Internet Archive, lifecorresponden01kaye), searched in its machine-read text on 25 December 2026 for the names of the letter (Khuleel, Subzawar, Nishapur, Yezd, Zemaun Shah, cypher): it has neither letter. Harford Jones Brydges's printed account is of the mission of 1807-11. A web search found no print either.
- [x] key-rebuild: two rules added.
- [ ] retry: look for a second copy of the packet in the Baghdad and Bombay series.

## Open avenues

A second copy of the packet; IOR/L/PS/9/67/43, Malcolm to the Secret Committee, 10 August 1800, which the library lists with news of the same campaign in Khorasan (opened in part by Joshua Farrow, issue #4258: the figures are blotted out; 67/41 of 16 June 1800 has single words in the same figures under the clerk's words: `transcription_67-41.txt`, 24 of 29 agree with the table of `../malcolm1810`, six of them with a double letter written once; it is not counted here); the printed papers of Malcolm and Jones; IOR/L/PS/9/67/75 and 67/91 with the same key.
