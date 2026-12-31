# Tille: two number notices with cut words in Kölnische Zeitung, 30 November and 22 December 1866

Status: read (30 Dec 2026). 31 of 33 cipher words (93.9%) are exactly what the key gives; 94 cipher numbers in 2 notices. The floor for short texts is used for 1 of the 2 notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5586](https://github.com/dbourdeau/cyphersolver/issues/5586), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 30 November 1866 | 6 | 18 | 16 | 2 (floor) | 46 |
| 22 December 1866 | 8 | 15 | 15 | 0 | 48 |

## How the cipher works

The alphabet of 25 letters (no j) starts at a = 13 and wraps round after 25. A stop ends a letter, a comma ends a word, and a colon stands after a word that the writer cut short. The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries every alphabet that runs in order, forwards or backwards, from any starting place, with up to four letters left out, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 434 different texts; best -3.51 per letter: 25 letters, without j, forwards, a = 13; best really different text -6.77
    ouvmamabrugansdirmdankichlkzzahlenliegengtilledukmgestohlenwdunsinnzudermunterungoihvieles | same letters as the key file
```

The kind of alphabet to try (in order, with few letters left out) was chosen with the contributor's key known. So this shows that the key is the best of its kind by far; it is not a blind solution.

`docs/_validate.py`: verdict pass.

## What was happening

The first notice is signed Tille, a short form of Mathilde or Ottilie. She thanks for a letter and a goose. The second quotes the everyday phrase "Du kannst mir gestohlen werden". The writer cuts many words to their first letters. The key gives those letters; how the words go on is a proposal, not a reading.

## Transcription doubts

- none: the two copies of the contributor agree.

## Verification

- The review opened the public image of every notice and compared all signs: no difference.
- Images: https://zeitpunkt.nrw/i3f/v21/9489255/4270,5890,640,420/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/9489427/4100,6180,940,480/full/0/default.jpg
- `python decode.py --check`: 31 of 33 words, no unmarked difference. `docs/_replay.py koelnische1866 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- "O: e. U:" at the start of the notice of 30 November 1866: 2 words: **blocker `too-short`**: the key gives O and U, cut short by the writer; no completion can be shown to be right.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
