# nassauionas1583: Four trial pieces with the key word IONAS, about 1583

Status: **read in part**
Key state: recovered
Method: read with known key.

Not in the catalogue. Somebody designs a cipher and tries it on the openings of a letter: a table of alphabets with four short pieces under it. It is not a message. Scan: [100](https://digitalisate-he.arcinsys.de/hhstaw/171/k_569/00100.jpg). "About 1583" rests on the contributor's reading of a year on the back of the leaf.

- Piece A, Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 171 Nr. K 569, scan 100 right: 2 of 2 cipher words, read
- Piece B, Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 171 Nr. K 569, scan 100 right: 2 of 2 cipher words, read
- Piece C, Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 171 Nr. K 569, scan 100 right: 9 of 10 cipher words, read (rule for short texts)
- Piece D, Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 171 Nr. K 569, scan 100 right: 0 of 1 cipher words, decoded, not read

13 of 15 cipher words (86.7%), 81 signs. Pieces A, B and C read. Piece D gives no sense with this key, so the entry as a whole is read in part.

## The key

`key.tsv`. Alphabets of 24 letters that start at I, O, N, A and S.

## Piece D

*Reuaf dra* gives *iqhanudn*. The contributor also started the key at each of its letters, ran it backwards and tried AGNES, GEBHART, GOBHART, CARL, NASSAU, DILLENBURG, LOSUNG and TRUCHSES.

## Checked in the review (31 December 2026)

The four pieces were put through the key word: A, B and C come out as printed, D gives "iqhanudn". Scan 100 was opened: the table and the pieces A, B and D are as given. "bruder" has a letter f too many, so it is a hole: 13 of 15 and not 14. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: scans 101, 228 and 229, the year and the link with Karl Truchsess. Not checked in any item of this author: the time stamps and seals, the solver runs, and whether the second copies were blind. No person has checked the signs or the reading.

## Transcription doubts

- f in *ornmsfe* (C) - read: a letter too many; checked: image (contributor), decode; evidence: the rest of the piece fits only without it
- signs between the words of C - read: not copied; checked: image (contributor), decode; evidence: the key steps on without them

## Remaining gaps

- piece D - blocker: too-short; eight letters, no sense with this key

## Escalation

- [x] siblings: scan 228 has a table of the same kind (contributor)
- [n/a] clear-pages: none
- [x] known-keys: the table on the page
- [x] print: nothing found
- [n/a] key-rebuild: the table is complete
- [x] retry: every sign was put through the key again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent: transcription, the use of the table, reading and translation. Issue [#5748](https://github.com/dbourdeau/cyphersolver/issues/5748), CC BY 4.0.
