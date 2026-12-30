# wellington1922b: count with the slips filed with the letters, 30 December 2026

Two counts of the cipher words of each letter: by the key alone, and with the words that stand on the pencil slips filed with the letter. The rule is Daniel Bourdeau's in #4889: a word counts as read when it is written over the cipher or stands in a clear copy of the same message. The transcription, key, reading, word division and the count by the key alone are Andrew Beling's; none of them is changed.

| Letter | Key alone | Key, or word on the slip | 95% needs |
|---|---|---|---|
| DCXXI.6.624.1, 5 October | 52 of 56 (0.929) | 55 of 56 (0.982) | 54 |
| DCXXI.7.647.1, 30 October | 48 of 50 (0.960) | 50 of 50 (1.000) | 48 |
| DCXXI.7.657.2, 7 November | 125 of 152 (0.822) | 142 of 152 (0.934) | 145 |
| all | 225 of 258 (0.872) | 247 of 258 (0.957) | 246 |

In DCXXI.7.657.2 the number-letter groups go from 108 to 113 of 117, the red runs from 17 to 29 of 35.

A blind second reader has read 35 lines of the slips (below). One word came in (*Castillo*) and one went out (*Pomposo*), so the totals are the same as before that reading.

## The slips
Handwritten in pencil, filed with each letter (624.1 image .0001; 647.1 image .0001; 657.2 images .0001 to .0003). **Their writer and date are not known.** They give the cipher words of each letter in its order, one line or more to a group, with a few clear words that join them (*que expondrá*, *tan pronto como*, *fue el*); the red names of 657.2 from L5.26 on stand apart in a list, also in order. So they belong to these letters. They hold the cipher words only, not the whole message. Nothing here shows whether they are a decipherment or a list made before enciphering. The first decisions rest on the two blind copies in `T1/` and `T2/`; the images of the slips were opened afterwards, for the second reader.

The key was built from the slips of 624.1 and 657.2, so for these two letters the slips are not independent of the key.

## Method
1. The 33 holes ([holes_before.tsv](holes_before.tsv)) and the rule ([RULE.txt](RULE.txt)) were written and hashed before the slip files were opened. NOTES.md, already read, quotes many of the slip words, so this was not blind.
   - RULE.txt: `6986244f2d740ec49df7689fb1e298779342fe2928333845e39ac799d4b44d58`
   - holes_before.tsv: `740b28e8ba1d19a89539c2fbae202d328272e0bd515bc1e62a30bea09717a1a8`
2. Each hole was decided on both copies of the slips: 22 counted, 11 stayed.
3. A second reader then read 35 lines blind, and the decisions were corrected by a rule fixed before: [decisions.tsv](decisions.tsv). Again 22 count and 11 stay.
4. [align.py](align.py) aligns all the words with both copies and makes the counts; its output is [alignment.txt](alignment.txt).

## Control
Of 20 clean words drawn at random (seed 20261230), 16 have the same word on the slip, in both copies. The other four (*nombres*, *de*, *papá*, *Pérez*) are in groups L5.19 to L5.25, which have no certain slip line. None has a different word.

## Blind second reader
Another Claude agent copied 35 lines of the slips from image strips, in random order, letter by letter. It had the strips and a page of instructions, and no transcription, cipher or key. The rule ([READER_RULE.txt](READER_RULE.txt), which calls RULE.txt "REGLE.txt") was hashed before the images were fetched, but its writer knew the readings of T1, T2 and the settler. The answer was hashed before it was scored. Line by line: [second_reader.tsv](second_reader.tsv).

- READER_RULE.txt: `9490ac1b5947db6b1d0abdbeb7f9e995442f43e1dd19515fa430411c0511d65e`
- The reader's answer: `03258b87052e41b1aaaf01aff6ee568a135983082702d081fb03563ca0560d23`

**Controls:** 32 of 32 words on 14 lines are right by first choice, 29 of 32 (0.906) if a word with a doubtful letter counts as wrong. The rule asks for 9 in 10.

| Word | Reader | Result by the rule |
|---|---|---|
| *Castillo* (657.2, L5.34) | Castillo, no doubt | counts |
| *Onésimo* (657.2, L5.54) | One[cí\|á]mo | stays a hole |
| *Seavell* (657.2, L5.67) | Sea[v\|ir]ell | stays a hole |
| *Bolsheviques* (624.1, L3.11) | Bolsheviques | slip confirmed; stays a hole |
| *Pomposo* (657.2, L5.38) | Pompo[r\|s]o | back to a hole |
| the 13 other weak words already counted | the same words | stay counted |

For *Castillo*, *Onésimo* and *Seavell* the reader rule replaces rule 5 of RULE.txt: two of the three blind copies must agree, where rule 5 asks that T1 and T2 do. Two parts of the reader rule disagreed on the spelling *Onecimo*; before the reading it was settled that the stricter part holds. It made no difference, since the reader was in doubt.

## Points to judge
- **624.1 passes with one word to spare.** *Bolsheviques* stays a hole although both copies have it: the cipher gives BOLSHEVIQUIS, which may be a form of the word and not a typing fault. If it is accepted, the letter has 56 of 56.
- **657.2 stays three words short.** Read less strictly, the same evidence could give up to four more words. We did not count them: *Pomposo* (T1 and T2 both have it, and the cipher POLPOSO has the *s*); *policiaco* (L5.10: T2 and the reader have the very word of the cipher, T1 and the settled copy *policiacos*); *Onésimo* and *Seavell*, by the reader's first choice. All four would give 146 of 152, any three of them 145, with nothing to spare.
- **Castillo rests on two copies of three.** T2 and the reader have *Castillo*, T1 *Castilla*. The settled copy, which is not blind to T1 and T2, also has *Castilla*. The cipher CASTIKLO ends in *o*. Without it, 657.2 has 141.
- *Barrios* (L5.42) is counted, although the slip has an initial, *Gral. J. Barrios*, that is not in the cipher. The reader has *Barrios* there too.
- *Ya* (L5.17, cipher YO; the reader has y[o\|a]) and *Román* (L5.28, cipher ROLAN) stay holes under rules 3 to 5.

## Clean words that the slips do not confirm
- *Barrios* (657.2, L5.37): T1 and T2 read *Barilos* on the slip, with doubt; the blind reader has *Barrios*, as the cipher.
- 16 clean words of 657.2 have no slip line: *don Luis* (L5.11) and the words of L5.19, L5.20 and L5.22 to L5.25. For L5.24 the pencil note in the margin has *dirección en*, the cipher *domicilio en*. These words rest on the key alone.
- *de* at the end of L3.07 (624.1) is very faint on the slip.
- *Capital* (L3.09) and *actual* (L3.11) in 624.1 are clean by the key, but each has a sign (244, 55) whose value comes from that one place and the slip. The slip has both words, so the second count does not change.

## Limits
One Claude agent made the decisions and scored the reader; it was not blind. The second reader is also a Claude agent, read once, and saw 35 lines, not all the slips. The other counted words rest on T1 and T2 alone. No person has checked any of this.
