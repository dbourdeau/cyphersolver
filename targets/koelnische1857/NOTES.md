# "Kameel!": a number notice in Kölnische Zeitung, 25 July 1857

Status: read (30 Dec 2026). 5 of 5 cipher words (100.0%) are exactly what the key gives; 45 cipher numbers in 1 notice. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5587](https://github.com/dbourdeau/cyphersolver/issues/5587), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 25 July 1857 | 8 | 5 | 5 | 0 | 45 |

## How the cipher works

a = 1, b = 2 and so on through the alphabet of 25 letters (no j), z = 25. The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries every alphabet that runs in order, forwards or backwards, from any starting place, with up to four letters left out, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 5017 different texts; best -2.48 per letter: 25 letters, without j, forwards, a = 1; best really different text -4.39
    kameelwelchschwachemelancholischeschwaermerei | same letters as the key file
```

The kind of alphabet to try (in order, with few letters left out) was chosen with the contributor's key known. So this shows that the key is the best of its kind by far; it is not a blind solution.

`docs/_validate.py`: verdict too short.

## What was happening

Somebody is called a camel. What the notice answers is not known; the notices around it are in clear and have nothing to do with it (contributor).

## Transcription doubts

- none: the two copies of the contributor agree.

## Verification

- The review opened the public image of every notice and compared all signs: no difference.
- Images: https://zeitpunkt.nrw/i3f/v21/9182980/3900,5540,857,240/full/0/default.jpg
- `python decode.py --check`: 5 of 5 words, no unmarked difference. `docs/_replay.py koelnische1857 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- none.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
