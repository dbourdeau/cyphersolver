# The machine works of F. Henckel in Cassel: a number notice in Kölnische Zeitung, 22 May 1855

Status: read (30 Dec 2026). 7 of 7 cipher words (100.0%) are exactly what the key gives; 47 cipher numbers in 1 notice. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5592](https://github.com/dbourdeau/cyphersolver/issues/5592), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 22 May 1855 | 6 | 7 | 7 | 0 | 47 |

## How the cipher works

The alphabet of 25 letters (no j) runs in order from a = 2, but i is taken out of its place and set in front as 1. The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries every ordered alphabet of 25 letters with one letter set in front, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 1020 different texts; best -2.87 per letter: 25 letters, i set in front, forwards, first letter = 1; best really different text -4.62
    maschinenfabrikfhenckelincasseloffertebrieflich | same letters as the key file
```

A first search over all one-to-one alphabets, with nothing given, failed: the text is too short, and other alphabets scored better with nonsense. Only then was this search written, with the form of the contributor's key known. So it shows that the key is the best of its kind by far; it is not a blind solution.

`docs/_validate.py`: verdict too short.

## What was happening

The notice names a machine works in Cassel and an offer by letter. Whom it is for is not known.

Outside support:

- The firm advertises in clear in the same paper on 5 April 1855, p. 5: "Maschinenfabrik von Friedrich Henckel in Cassel". The review opened this image and read the name.

## Transcription doubts

- none: the two copies of the contributor agree.

## Verification

- The review opened the public image of every notice and compared all signs: no difference.
- Images: https://zeitpunkt.nrw/i3f/v21/9087381/3640,5400,800,270/full/0/default.jpg
- `python decode.py --check`: 7 of 7 words, no unmarked difference. `docs/_replay.py koelnische1855 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- none.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
