# Sir Thomas Roe and Secretary Calvert, November 1622 to April 1623: three letters with cipher (Roe's *Negotiations*, 1740)

Status: read in part, open avenues (2 Jan 2027). Three letters under one key. November 1622 is read (3 of 4 words and codes, 75.0%). February 1622/3 (13 of 33, 39.4%) and April 1623 (5 of 26, 19.2%) are decoded, not read: most of their number codes are open. Strict count. The cipher words alone: 15 of 23. Key state: letters known, most name codes open.

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5958](https://github.com/dbourdeau/cyphersolver/issues/5958). Not a catalogue entry. The key is not the contributor's: it was found by "tonybaloney" and printed by S. Tomokiyo.

## The letters

*The Negotiations of Sir Thomas Roe, in his Embassy to the Ottoman Porte* (London, 1740), [archive.org](https://archive.org/details/bim_eighteenth-century_the-negotiations-of-sir-_roe-sir-thomas_1740). The letters are in clear English with a few words in cipher and numbers for names. The edition prints the cipher without a decipherment.

| Letter | Page | Cipher words | Codes | Holes | Read |
|---|---|---|---|---|---|
| Calvert to Roe, November 1622 (postscript 6 December) | 105 (image n187) | 3 | 1 | 1 | 3 of 4 |
| Roe to Calvert, 10/20 February 1622/3 | 129 (n211) | 18 | 15 | 20 | 13 of 33 |
| Roe to Calvert, 5 April 1623 (date as in Tomokiyo) | 141-143 (n223) | 2 | 24 | 21 | 5 of 26 |

The manuscripts were not seen.

## Earlier work

S. Tomokiyo, "Calvert-Roe(-Buckingham) Cipher", [Cryptiana, strafford.htm](https://cryptiana.web.fc2.com/code/strafford.htm), prints the key and credits "tonybaloney" for the letter table. The article reads pp. 57 and 107-108 and most of p. 129. It leaves one phrase of p. 129 with question marks ("ALt AtepFLo???"), calls p. 141 apparently garbled and does not mention p. 105. Our review found that the copy of p. 141 in the article differs from the print.

So in this folder:

- **from S. Tomokiyo**: the key, and 16 of the 18 cipher words of p. 129;
- **from Alex4DB**: *fowle conspiracy against* (p. 105), *S[ai]nt Steph[a]n[o]* (p. 129), *bass[a]* and *Agria* (p. 141), and the list of all words and codes.

`reading.tsv` marks each word with T or new.

## The key

Each letter is a pair: row, then column. Row n stands twice, so each pair with n has two values and the sense chooses (`key.tsv`).

| | u | a | r | e | s |
|---|---|---|---|---|---|
| **n** | A | F | L | Q | W |
| **u** | B | G | M | R | X |
| **n** | C | H | N | S | Y |
| **c** | D | I | O | T | Z |
| **t** | E | K | P | U | |

Numbers stand for persons and places. 151 *the Grand Signor* and 179 *(Venetian) ambassador* have their value from the decipherment printed on pp. 292-293 of the volume (1 October 1624). The word "Venetian" is Tomokiyo's addition. The article also names 89 (King of Spain) and 156 (Constantinople), which do not occur here.

## The two new places

- **P. 129.** The agent "pretends some ouerture of a commerce"; "but wee know that the foundation of the order of S[ai]nt Steph[a]n[o] will, nor can admitt it". The cipher has *S-n-t* and *S-t-e-p-h-n-?*: one pair is missing and the last is printed "er" for "cr". The contributor notes that the Order of Santo Stefano was the Tuscan naval order, founded to fight the Turks, and that the agent comes with presents from a grand duchess.
- **P. 141.** "his commission to his generall the bass[a] of Agria; and whatsoeuer it showes, the force cannott exceed 20000". The cipher has *b-a-s-s-b*. In the same volume a dispatch in clear of about the same weeks has "a commission to the bassa of Agria as generall, to take the army of the border, in name 20000" (our review; long s in the print). The same commission and the same number support the reading. Agria is Eger in Hungary.

## Count

A cipher word with a corrected or added letter is a hole. A number without a printed value is a hole too, each time it stands (README Conventions). *Napley* on p. 129 is a hole like the second *presenty*: both have *ns* where *ne* is needed.

## Guesses, not in the count

They are the contributor's, from the context: 136 the King of Poland; 202 the Grand Duke of Tuscany; 119 the prince of Transylvania (Bethlen Gabor); 50 the King of Bohemia; 102 the Emperor; 88 Spain; 116 Hungary; 181 the envoys of 119; 152 the vizier. There is none for 180, 183, 210, 213 and 214.

## Transcription doubts

- nuçr (p. 105, "conspiracy") - read: ç as c; checked: image, decode; the print has "ç" for "c". Not counted as a hole.
- te, ec (p. 129, "agent") - read: te, ec; checked: image, decode; *tu* and *ce* are needed. Hole.
- ur (p. 129, "captayne") - read: ur; checked: image, decode; *nr* is needed. Hole.
- nt (p. 129, "secular") - read: nt; checked: image, decode; not a pair of the key. Hole.
- er (p. 129, "Stephano") - read: er; checked: image, decode; *cr* is needed, and *nu* is missing before it. Hole.
- ns (p. 129, "presents", "Naples") - read: ns; checked: image, decode; *ne* is needed. Two holes.
- uu (p. 141, "bassa") - read: uu; checked: image, decode; *nu* is needed. Hole.

"Image" is the page image of the print of 1740, compared in the review of 1 January 2027. The codes of p. 143 were checked only in the OCR text, by the contributor.

## Verification

- `python docs/_replay.py calvertroe1622 --check` reproduces: 15 of 23 words are the output of the key (the second value of a pair counts as its output), 8 differ and are marked. The number codes are not in this test.
- Not checked: the manuscripts; the other pages in this key. No person has checked the reading.

Images opened in the review: archive.org, the 1740 volume, images n187, n211, n223. No image is in the folder.

## Remaining gaps

- the codes 102, 88, 119, 50, 116, 136, 181, 152, 202 - blocker: workable; the editor's summaries at the front of the volume name persons, and its clear dispatches give context; neither was searched for these codes
- the codes 180, 183, 210, 213, 214 - blocker: open-codes; no printed value and no suggestion
- agent, captayne, secular, Saint, Stephano, the second presents, Naples, bassa - blocker: needs-physical-access; the sense is clear, the slip is the writer's or the printer's

## Open avenues

1. Search the editor's summaries and the clear dispatches of 1622-1624 for the persons behind 102, 88, 119, 50 and 116. With proof for these five, the letter of February 1622/3 would pass the 40% line.
2. Pages 57, 107-108, 113 and 292-293 have the same key. They belong in this folder, with S. Tomokiyo's readings credited.

## Escalation

- [x] known-keys: the published table and its codes used
- [x] clear-pages: the decipherment on pp. 292-293 gives 151 and 179
- [x] print: the edition of 1740 gives no decipherment for these three letters
- [x] siblings: pp. 57, 107-108, 113 and 292-293 have the same key; the values of 151 and 179 come from pp. 292-293
- [ ] key-rebuild: the open codes, see Open avenues
- [ ] retry: after new code values
