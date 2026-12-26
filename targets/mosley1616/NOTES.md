# The fees "in cipher" in Oswald Mosley's sessions notes, Manchester, 1616-1622 (`mosley1616`)

Status: read in part. A list of sums, not a text. 199 of 312 marks with letters (64%) need only G = 1 and O = 2, which are proved; 217 (70%) with the sign for nought and a late sign for g.
Key state: partial. Two figures certain, two signs likely, the other seven letters probable only, from the phrase GOD HELP US.

[Marks, page by page](marks.tsv) · [key](key.tsv) · [script](decode.py) · [all sums](decryption.txt) · [examples](reading.md)

## Document

Ernest Axon (ed.), *Manchester Sessions*, vol. I, Record Society of Lancashire and Cheshire 42 (1901), pp. 1-160 ([scan](https://archive.org/details/recordsociety42recouoft); printed page p is leaf n(p+35)). In 1901 the manuscript was in the Reference Library, Manchester; its present place and shelfmark were not found. The introduction (p. xiii) says that the marks are fees in cipher, that "no key to the cipher has been found", and that the italic letters in print only come near the shape of the signs.

Small marks such as g^s, o^s, g^s L^d stand in the margin beside precepts and recognizances. Raised s = shillings, raised d = pence.

## Key

- **Certain:** G = 1, O = 2. Page 18, 8 November 1616: "gg^s o^d gotten for recognis: for Alehouses Novem: viij^th xj^s ij^d". The same sum stands twice on one line, 11s 2d. It is the only such line in pp. 1-187 (contributor).
- **Very likely:** the sign printed b = 0. In g^s gb^d the pence must be 10 or 11, and 11 would be gg. The mark g^s 10^d stands on p. 145.
- **Likely:** a 6 printed from May 1621 where g is expected = g.
- **Probable:** the phrase GOD HELP US for 1 to 9 (D 3, H 4, E 5, L 6, P 7, U or V 8, S 9). Shopkeepers used it later; the earliest printed example known to the contributor is of 1877.

### For and against the phrase

| | GOD HELP US | GOD LOVETH US |
|---|---|---|
| sums under 2s that also stand in plain figures | 45 of 67 | 49 of 67 |
| s^d alone (4 marks) | 9d | nothing: 0d |
| g^s s^d (4 marks) | 1s 9d | 1s 0d, always written g^s elsewhere |
| H^s, twice beside two items | 4s | 8s |
| sign for nought beside the letters | needed, and there is one (b) | S is nought already, so b is one too many |

The first line favours the second phrase slightly. The other lines speak against it: a fee of nought pence makes no sense. This shows that GOD HELP US is the better of the two, not that it is right.

## How it was found

Joshua Farrow, with Claude; the full table with Gemini (issue #4239, 26 December 2026). The double sum gave G and O; the usual fees and a search of about 255,000 words on the pattern of the known letters gave the phrase (contributor's record).

## What was checked

The review of 26 December 2026 (an AI agent):

- opened p. 18 and p. xiii, and compared all marks of pp. 4, 95, 145 and 158 (20) with marks.tsv: no difference;
- ran the count from marks.tsv: 345 marks, 33 in plain figures, 312 with letters, of which 217 need g, o, b and 6 only, 80 need the phrase, 15 are open; and the comparison above (`python decode.py --check`).

The other pages were not compared. No person has checked the marks.

## Transcription doubts

- none in the print: 20 marks on four pages compared with the scan, no difference; the other pages were not compared, and the true shape of the signs in the manuscript is not known

## Remaining gaps

- D, E, H, L, P, U and S (80 marks) - blocker: no-key-material (a second line with a sum in letters and in figures would settle them; the edition has none)
- 15 open marks: g^o three times, gg^o, debet o three times, g-o^s, g^s 18^vo, go^di L et g^s more, g^s-gs^d, go^s-oo, ^s L^d, g^s L^s, g^s g6^d - blocker: needs-physical-access (perhaps misprints; the manuscript would show the signs)
- the true shape of the signs - blocker: needs-physical-access

## Escalation

- [x] siblings: no other notes by Mosley in this cipher are known
- [x] clear-pages: all pages 1-187 of the edition searched for a second double sum (contributor)
- [x] known-keys: the phrase of the handbook of 1877 tried
- [x] print: no key in the edition or in the web search of the review
- [x] key-rebuild: two phrases compared
- [x] retry: all marks decoded with the key

## Provenance and licence

Marks, key and sums: Joshua Farrow, issue #4239, CC BY 4.0. `decode.py` and the table for and against were written by the review.
