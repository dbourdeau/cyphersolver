# malcolm1800: Captain John Malcolm to Harford Jones, Shiraz, August 1800 (lead 3963)

Status: read in part, open avenues (25 Dec 2026). 115 of 136 cipher words (0.846) come out of the key as written. The other 21 have a reading but carry a slip of the copyist, and count as holes because the key was rebuilt here. Method: read after matching with key from external sources. Contributed by Jacob Houtrouw with Claude Opus 5.6 (issue #3659, CC BY 4.0).

## Document

British Library, India Office Records, IOR/L/PS/9/76/134, on the Qatar Digital Library: https://www.qdl.qa/archive/81055/vdc_100109378775.0x000001 (figures on images 2 to 7 of 8). Record: https://searcharchives.bl.uk/catalog/041-003711042.

1. One sentence of Malcolm's covering letter (image 2).
2. An abstract of a letter from Hajee Khuleel, signed by Malcolm (images 3 to 5), with names and some words in figures.
3. A second letter from Hajee Khullel, Yezd, 10 Rabi I (1 August 1800), nearly all in figures, signed by R. Strachey as assistant (images 5 to 7).

## Key

`key.tsv`: 55 figures. The family is that of `../morier1808` and `../malcolm1810` (Brice Dudout). Two rules from this letter shorten the table of 1810:

- The digits 1 and 2 are blinds. Struck out, they leave the real figure: 510 is 50, 1327 is 37. So 13, 14, 15, 18, 19, 41, 52 and 81 in the table of 1810 are 3, 4, 5, 8, 9, 4, 5 and 8 with a blind digit.
- A stroke over a figure doubles its letter. This rests on this letter alone; in the letter of 1810 a test of dots as doubling marks failed.

## Tests (contributor)

The letter was read while it was copied, so the reading is not a blind test. The key was then sealed and tested:

- On Malcolm's letter of 15 July 1810 it does as well as the table of `../malcolm1810` (80.9% against 81.7% of longer words in an English list). The bar was eight points better, so this test failed. Twenty shuffled keys reach 8.0% at most.
- On the first 40 cipher words of IOR/L/PS/9/67/91 (23 March 1810), which the clerk deciphered himself, 38 agree and two are abbreviations.

## Checks

- `python decode.py --check`: key and rules applied again give the text of the issue.
- Not checked in the review: the figures against the images (the library's site stops scripts), IOR/L/PS/9/67/91, the printed papers.

## Transcription doubts

Two copies by the same model agree in 748 of 749 figures. Four strokes were seen by the first reader only; the one in Zummaun is doubtful. Wakalah reads cleanly but was not found on a map. The 21 words with a slip:

| image | figures | word | what is wrong |
|---|---|---|---|
| 2 | 88, 43, 4, 37, 76 | Zemaun | 43 for 40 and 76 for 70: z-r-m-a-l; the name is Zemaun elsewhere in the paper |
| 3 | 65, 53, 68, 8~, 68 | Khuleel | 65 written for 6,5 (comma left out); Khullel on image 5 |
| 3 | 53, 43, 36, 4, 1 | from | 53 for 35, digits turned round |
| 3 | 6, 75, 70, 64, 14 | King | 14 (m) stands where a null is wanted |
| 3 | 5, 40, 43, 37, 43, 37, 53, 44 | Heraut | 43,37 written twice |
| 3 | 45, 8, 88, 30 | Yezd | 45 (w) for 46 (y) |
| 5 | 48, 66~, 5, 75, 30 | Messhid | 48 written for 4,8 (comma left out) |
| 5 | 55, 43, 5, 70, 3, 8 | Prince | 5 for 75 |
| 5 | 9, 53, 64, 53, 36, 44, 12 | August | 36 (o) for 39 (s) |
| 5 | 30, 39, 44, 82, 310, 22 | dated | 39 (s) for 37 (a) |
| 5 | 73, 8, 88, 3 | Yezd | 3 (c) for 30 (d) |
| 5 | 12, 46 | ye | 12 over 46; 82 or 8 is wanted for the e |
| 5 | 3, 36, 70, 35, 75, 30, 32, 70, 44, 87, 37, 93 | confidential | 32 (c) for 82 (e) |
| 6 | 4, 36, 43, 70, 75, 70, 66 | morning | 66 (s) for 64 (g) |
| 6 | 39, 53, 48, 39, 45, 37, 42, 3 | Subswar | 42,3 for 423 or 43: a comma too many |
| 6 | 44, 5, 36 | two | 5 (h) for 45 (w) |
| 6 | 44, 31 | th | raised, after 27; 31 (c) for 5 (h) |
| 6 | 12, 59, 43, 11, 31, 81 | force | the o is missing (null 11 in its place) |
| 6 | 65, 36, 43~, 36, 48, 79, 43, 9, 44, 82, 66 | corroborates | 43 (r) for 36 or 69 (o) |
| 6 | 6, 70, 95 | King | the i is missing |
| 7 | 55, 85, 53, 87, 66, 98, 36, 83, 11~, 97 | provisions | the o is missing: p-r-v-i-s-i-o-n-s |

## Remaining gaps

- 21 words with a slip of the copyist - blocker: workable; each has a reading, and a second copy of the packet would settle them. None has been looked for.

## Escalation

- [x] siblings: `../morier1808`, `../malcolm1810` and IOR/L/PS/9/67/91 used.
- [x] clear-pages: the clear words on the same pages give the frame of every sentence.
- [x] known-keys: the key of 1808/1810 fits.
- [ ] print: Malcolm's and Jones's printed papers not searched page by page.
- [x] key-rebuild: two rules added.
- [ ] retry: look for a second copy of the packet in the Baghdad and Bombay series.

## Open avenues

A second copy of the packet; the printed papers of Malcolm and Jones; IOR/L/PS/9/67/75 and 67/91 with the same key.
