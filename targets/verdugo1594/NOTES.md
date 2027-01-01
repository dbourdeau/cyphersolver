# Francisco Verdugo's cipher: letters to Groningen, 1593-1594 (lead 1948)

Status: read in part. The passage of 17 June 1594 has 28 of 32 words whole; each of the other four has one lost sign, supplied from the sense. The five other pieces are read.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Jacob Houtrouw (TheLightningCount), with Claude (issues #3771 and #3800, CC BY 4.0). Brice Dudout first described inv. 1462.491 (issue #387). Scans: Groninger Archieven, toegang 2100.

## The pieces

| Folder | Inv. | Words | Decipherment of the time |
|---|---|---|---|
| `1594-06-17_verdugo` | 1462.491, scan 1 | 28/32 | none |
| `1594-06-17_vandenberg` | 1462.491, scan 3 | 165/166 | scan 5 |
| `1593-11-09_postscript` | 1463.220, scan 7 | 42/42 | none |
| `1593-11-06` | 1463.220, scans 3-4 | 137/137 | between the lines |
| `1593-11-08` | 1463.220, scan 5 | 113/113 | between the lines |
| `1593-11-09` | 1463.220, scans 6-7 | 152/152 | between the lines |

New here: the passage of 1594 and the postscript of 1593. The rest was known from the decipherments of the time and is counted on the key alone. J. van den Broek quotes part of the letter of 6 November 1593 in modern Dutch (*Voor God en mijn Koning*, 2009, p. 24 n. 86; 2017 article, pp. 67-68).

## The key

`key.tsv`. One sign for a letter; a point after a sign doubles it; six blanks. Nineteen letters come from the passage of 1594 alone. They agree with the sheet "cyffer van Verdugo" (The Hague, Koninklijk Huisarchief, A23-311, scan 040; see `targets/casimir1618/inventory.md`), which was opened afterwards and has two signs for most letters. k, p, x, z and five of the blanks come from the letters of November 1593.

In Van den Berg's letter the point doubles only u (for w); elsewhere it is punctuation. He writes w four times with a single u (gewisse, gewis, waren, werden).

## Checks

- Sealed run (RFC 3161 time stamps, not verified by the review) on 133 signs; 25 signs held back.
- `python replay.py` gives the letters printed in the issues, line for line, for all six pieces.
- Signs of the letters of 1593 against the clerk: 1,999 of 2,047 letters agree in order (contributor's count).
- The signs were not compared with the scans by the review: the archive's server refused the request.

## Transcription doubts

"Contributor" = the contributor's AI model on the enlarged image; no person has compared the signs with the scans.

- r, r, g, i (17 June 1594, lines 2, 2, 3 and 6: ove[r], [R]hin, eni[g]e, advert[i]ssement) - read: supplied; checked: image (contributor), decode; lost in a hole, the fold or a smear, counted as holes
- k (17 June 1594, line 3, schicken) - read: k; checked: image (contributor), decode; heavily inked, same shape as the k of the letters of 1593
- d (line 4, branden), r (line 5, Norch; line 6, advertissement), e and t (line 6, the last letters) - read: as given; checked: image (contributor), decode; in the fold or rubbed, what is left fits the sign, counted as read
- the sign No (line 3) - read: blank; checked: image (contributor), decode; by inference, it is not in the letters of 1593
- ai (Van den Berg, line 14, m[ai]esteit) - read: supplied; checked: image (contributor), decode, transcription (the clerk's decipherment, scan 5); lost in a hole, counted as a hole

## Remaining gaps

- 17 June 1594: ove[r], [R]hin, eni[g]e, advert[i]ssement - blocker: illegible (one sign each in a hole, a fold or a smear).
- Van den Berg: m[ai]esteit - blocker: illegible (hole in the paper).

## Escalation

- [x] siblings: inv. 1463.220 found and read.
- [x] clear-pages: scan 5 of inv. 1462.491 and the interlinear decipherments used.
- [x] known-keys: the key sheet in The Hague agrees.
- [x] print: van den Broek 2006, 2009, 2017 searched by the contributor; *Rondom de Reductie* (1994), Boeles 1864 and Register Feith not seen.
- [x] key-rebuild: complete for the letters used.
- [x] retry: two readings of the 1594 passage, three of the postscript.
