# H. E. to Gretchen: a number notice in Aachener Zeitung, 17 July 1888

Status: read (30 Dec 2026). 13 of 13 cipher words (100.0%) are exactly what the key gives; 58 cipher numbers in 1 notice. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5591](https://github.com/dbourdeau/cyphersolver/issues/5591), CC BY 4.0.

## The notices

Aachener Zeitung (Aachen); zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 17 July 1888 | 4 | 13 | 13 | 0 | 58 |

## How the cipher works

The even numbers run from a = 2 to m = 24, then the odd numbers from n = 1 (no j). z = 23 is known from the notice of 13 July; it leaves one place, 21, for x and y, which do not occur. The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries simulated annealing over all one-to-one alphabets, with nothing given but the word divisions, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 200 starts, 13 words
    -142.3   20 starts   98.3% of signs as in the key  19=l(key w)
            gretchen ich komme am mittloch um sieben uhr nach kauschmann gruss h e
    -144.3    1 starts   96.6% of signs as in the key  19=l(key w) 4=d(key b)
            gretchen ich komme am mittloch um sieden uhr nach kauschmann gruss h e
    -145.6    2 starts   86.2% of signs as in the key  18=o(key i) 19=l(key w) 20=z(key k) 3=i(key o)
            gretchen och zimme am mottlich um soeben uhr nach zauschmann gruss h e
```

`docs/_validate.py`: verdict too short.

## What was happening

H. E., who signs "Hubert" on 13 July, tells Gretchen when he will come: Wednesday at seven, at Kauschmann's.

Outside support:

- 17 July 1888 was a Tuesday, the day before the Wednesday of the visit.
- Kauschmann is the name of a music teacher at Aachen, Robert Kauschmann, who advertises in the Aachener Anzeiger (contributor; not opened by the review).
- 13 July is St Margaret's day, and the other notice in this key wishes Gretchen (Margarethe) joy on that day.

## Other notices in this key

A second notice in the same key (13 July 1888, p. 8) loses numbers in the binding. 6 of its 9 words are whole; it is kept in `other_notices.md`, not claimed as read and not counted.

## Transcription doubts

- none: the two copies of the contributor agree.

## Verification

- The review opened the public image of every notice and compared all signs: no difference.
- Images: https://zeitpunkt.nrw/i3f/v21/6458941/2920,1330,750,340/full/0/default.jpg
- `python decode.py --check`: 13 of 13 words, no unmarked difference. `docs/_replay.py aachener1888 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- none.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; see "Other notices in this key".
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
