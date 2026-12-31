# "I can't today": a number notice signed F. in Hallesches Tageblatt, 16 June 1868

Status: read (30 Dec 2026). 5 of 6 cipher words (83.3%) are exactly what the key gives; 28 cipher numbers in 1 notice. The floor for short texts is used (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5593](https://github.com/dbourdeau/cyphersolver/issues/5593), CC BY 4.0.

## The notices

Hallesches Tageblatt (Halle an der Saale); Universitäts- und Landesbibliothek Sachsen-Anhalt, Halle.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 16 June 1868 | 3 | 6 | 5 | 1 (floor) | 28 |

## How the cipher works

Each number stands for one letter, in no order that can be seen. Fifteen letters occur. The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries simulated annealing over all one-to-one alphabets, with nothing given but the word divisions, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 200 starts, 6 words
     -42.2    5 starts   96.4% of signs as in the key  18=v(key m)
            ich kann heute nicht vorgen abend
     -42.3    3 starts   89.3% of signs as in the key  11=s(key d) 17=d(key g) 18=w(key m)
            ich kann heute nicht worden abens
     -42.4    1 starts   96.4% of signs as in the key  18=s(key m)
            ich kann heute nicht sorgen abend
```

`docs/_validate.py`: verdict too short.

## What was happening

F. puts somebody off until the next evening. Nobody else is named.

## Transcription doubts

- none: the two copies of the contributor agree.

## Verification

- The image server of the library (opendata2.uni-halle.de) gave error 502 at every try on 30 December 2026, so the review could not compare the numbers with the scan.
- Images: https://opendata2.uni-halle.de/iiif-imgsrv/e648576a-c112-4945-ab18-a91924b50397/!2!12!75!44!127544161008700519307565568144525464546/1880,2860,1080,260/full/0/default.jpg
- `python decode.py --check`: 5 of 6 words, no unmarked difference. `docs/_replay.py hallesches1868 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- morgen: 1 word: **blocker `too-short`**: its first four letters (18, 22, 23, 17) occur nowhere else; the pattern also fits other words, and only the sense gives "morgen".

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
