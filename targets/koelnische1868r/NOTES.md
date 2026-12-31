# The Rococo girl: two number notices headed "R." in Kölnische Zeitung, 28 September and 6 December 1868

Status: read (30 Dec 2026). 17 of 21 cipher words (81.0%) are exactly what the key gives; 125 cipher numbers in 2 notices. The floor for short texts is used for 2 of the 2 notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5585](https://github.com/dbourdeau/cyphersolver/issues/5585), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 28 September 1868 | 6 | 14 | 12 | 2 (floor) | 84 |
| 6 December 1868 | 8 | 7 | 5 | 2 (floor) | 41 |

## How the cipher works

The alphabet of 25 letters (no j) starts at a = 10 and wraps round after 25. The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries every alphabet that runs in order, forwards or backwards, from any starting place, with up to four letters left out, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 1732 different texts; best -2.77 per letter: 25 letters, without j, forwards, a = 10; best really different text -5.13
    diefriudezittertnochnachichiauchzenochmalsdankdemrococomaedchenundinnigeumachlingungammont | same letters as the key file
```

The kind of alphabet to try (in order, with few letters left out) was chosen with the contributor's key known. So this shows that the key is the best of its kind by far; it is not a blind solution.

`docs/_validate.py`: verdict pass.

## What was happening

The writer still trembles with joy after a meeting with the "Rococo girl", perhaps at a costume party. Ten weeks later a meeting is fixed: Monday the 7th, five o'clock, Münsterplatz. The town is not named.

Outside support:

- 7 December 1868 was a Monday, as the second notice says.

## Transcription doubts

- none: the two copies of the contributor agree.

## Verification

- The review opened the public image of every notice and compared all signs: no difference.
- Images: https://zeitpunkt.nrw/i3f/v21/9560152/4050,6100,1030,700/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/9560680/4100,6250,900,420/full/0/default.jpg
- `python decode.py --check`: 17 of 21 words, no unmarked difference. `docs/_replay.py koelnische1868r --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- Fr[e]ude and Um[s]chlingung (28 September), sieben[t]en and Muensterpla[t]z (6 December): 4 words: **blocker `needs-physical-access`**: one wrong number each, clear on the scans (18 for 14, 10 for 2, 2 for 3 twice); only the manuscript of the notice could show who made the slip.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
