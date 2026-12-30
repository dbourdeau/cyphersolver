# wellington1922b: count with the slips filed with the letters, 30 December 2026

Two counts of the cipher words of each letter: by the key alone, and with the words that stand on the pencil slips filed with the letter. The rule is Daniel Bourdeau's in issue #4889: a word counts as read when it is written over the cipher or stands in a clear copy of the same message. The transcription, key, reading, word division and the count by the key alone are Andrew Beling's; none of them is changed.

| Letter | Key alone | Key, or word on the slip | 95% needs |
|---|---|---|---|
| DCXXI.6.624.1, 5 October | 52 of 56 (0.929) | 55 of 56 (0.982) | 54 |
| DCXXI.7.647.1, 30 October | 48 of 50 (0.960) | 50 of 50 (1.000) | 48 |
| DCXXI.7.657.2, 7 November | 125 of 152 (0.822) | 142 of 152 (0.934) | 145 |
| all | 225 of 258 (0.872) | 247 of 258 (0.957) | 246 |

In DCXXI.7.657.2 the number-letter groups go from 108 to 113 of 117, the red runs from 17 to 29 of 35.

## The slips
Handwritten in pencil, filed with each letter (624.1 image .0001; 647.1 image .0001; 657.2 images .0001 to .0003). **Their writer and date are not known.** They give the cipher words of each letter in its order, one line or more to a group, with a few clear words that join them (*que expondrá*, *tan pronto como*, *fue el*); the red names of 657.2 from L5.26 on stand apart in a list, also in order. So they belong to these letters. They hold the cipher words only, not the whole message. Nothing here shows whether they are a decipherment or a list made before enciphering. We did not see the images; we used the two blind copies in `T1/` and `T2/`.

The key was built from the slips of 624.1 and 657.2, so for these two letters the slips are not independent of the key.

## Method
1. The 33 holes ([holes_before.tsv](holes_before.tsv)) and the rule ([RULE.txt](RULE.txt)) were written and hashed before the slip files were opened. NOTES.md, already read, quotes many of the slip words, so this was not blind.
   - RULE.txt: `6986244f2d740ec49df7689fb1e298779342fe2928333845e39ac799d4b44d58`
   - holes_before.tsv: `740b28e8ba1d19a89539c2fbae202d328272e0bd515bc1e62a30bea09717a1a8`
2. Each hole was decided on both copies of the slips: [decisions.tsv](decisions.tsv). 22 count, 11 stay.
3. [align.py](align.py) aligns all the words with both copies and makes the counts; its output is [alignment.txt](alignment.txt).

## Control
Of 20 clean words drawn at random (seed 20261230), 16 have the same word on the slip, in both copies. The other four (*nombres*, *de*, *papá*, *Pérez*) are in groups L5.19 to L5.25, which have no certain slip line. None has a different word.

## Points to judge
- **624.1 passes with one word to spare.** *Bolsheviques* stays a hole although both copies have it: the cipher gives BOLSHEVIQUIS, which may be a form of the word and not a typing fault. If it is accepted, the letter has 56 of 56.
- **657.2 is three words short.** Three holes stay only because the copies of the slip differ or are in doubt: *Castilla/Castillo* (L5.34), *Onésimo* (L5.54) and *Seavell* (L5.67). A new reading of these slip lines on the image could settle them; all three would be needed, and would give 145 of 152 with nothing to spare.
- *Barrios* (L5.42) is counted, although the slip has an initial, *Gral. J. Barrios*, that is not in the cipher. *Pedro* (L5.34) is counted, although the last letter of the surname after it is open.
- *Ya* (L5.17, cipher YO), *policiacos* (L5.10, cipher POLICIACO) and *Román* (L5.28, cipher ROLAN) stay holes under rules 3 to 5.

## Clean words that the slips do not confirm
- *Barrios* (657.2, L5.37): both copies read *Barilos* on the slip, with doubt. Without it, 657.2 has 141.
- 16 clean words of 657.2 have no slip line: *don Luis* (L5.11) and the words of L5.19, L5.20 and L5.22 to L5.25. For L5.24 the pencil note in the margin has *dirección en*, the cipher *domicilio en*. These words rest on the key alone.
- *de* at the end of L3.07 (624.1) is very faint on the slip.
- *Capital* (L3.09) and *actual* (L3.11) in 624.1 are clean by the key, but each has a sign (244, 55) whose value comes from that one place and the slip. The slip has both words, so the second count does not change.

## Limits
One Claude agent made the decisions, and it was not blind. No second reader has gone through them, and no person has checked them.
