# escudero1923: count with the period slips, 30 December 2026

Two counts of the cipher words of each letter: by the key alone, and with the words that stand on the slips of the time filed with the letter. The rule is Daniel Bourdeau's in issue #4889: a word counts as read when it is written over the cipher or stands in a clear copy of the same message.

| Letter | Key alone | Key, or word on the slip | 95% needs |
|---|---|---|---|
| DCXXI.8.791.1, 18 March | 86 of 98 (0.878) | 93 of 98 (0.949) | 94 |
| DCXXI.9.858.1, 22 May | 108 of 117 (0.923) | 116 of 117 (0.991) | 112 |

## The slips
They are not dated or signed. The images were opened again on 30 December 2026. They are handwritten, in pencil on brown paper (791, images .0003 to .0005) and in ink (858, images .0004 to .0006), and are filed with the letters. They give the cipher words in the order of each letter, with some of the clear words that join them (*se*, *en*, *mejor*, *de la misma*), so they were made from these letters. They are not a full copy: they hold the cipher words only.

## Method
1. The 21 holes ([holes_before.tsv](holes_before.tsv)) and the rule ([RULE.txt](RULE.txt)) were written and hashed before the slips were aligned. The four differences in NOTES.md and the first three lines of the slips were already known.
   - RULE.txt: `8966370f9db594fca4d9bb335850cb71b1154cb0b496d7f381b7d94980a1e915`
   - holes_before.tsv: `d1a2952e42764e8453b3ea610d8f708d16eb6fd7e784fd0b6f284bcfe1a3d4d4`
2. Each hole was decided on both copies of the slips (`period_slips.tsv` and `verification/second_copy/`): [decisions.tsv](decisions.tsv). 15 count, 6 stay.
3. [align.py](align.py) aligns all the words with the slips and makes the counts; its output is [alignment.txt](alignment.txt).

## Control
Of 20 clean words drawn at random (seed 20261230), 20 have the same word on the slip.

## Two points to judge
- **791 is one word short.** *Comunicaciones* (p2.02) is on the slip after *cortando las*, but the slip leaves out the next cipher word, *diviciones*. The rule asks for the neighbours on both sides, so we left the hole. If it is accepted, 791 has 94 of 98 (0.959), with no word to spare.
- *Region* (791, p1.09) is counted, although the word before it on the slip is *Contratados* and in the cipher *controlados*. Without it, 791 has 92.

*Compañías* (858, p1.17) stays a hole because the slip has the abbreviation *Cias*. This does not matter for the bar.

## Clean words that the slip does not confirm
- *controlados* (791, p1.08): the slip has *Contratados*. Without it, 791 has 92.
- *Juchitán* (791, p1.22): only the start can be seen, under the watermark.
- *al* tren (858, p3.08): the slip has *el tren*. Without it, 858 has 115.
- Spellings and short forms, taken as the same word: *Westrop/Westroup*, *Zacamistle/Zacamixtle*, *Monterrey/Monterey*, *don/Dn*, *Martínez/Mtz*, *gral/General*, *cuatro/4*, *cinco/5*.

## Limits
One Claude agent made the decisions, and it was not blind. No second reader has gone through them, and no person has checked them.
