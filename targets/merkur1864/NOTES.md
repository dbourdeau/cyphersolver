# From the Baboon to A. B. in D.: two number notices in Schwäbischer Merkur, 24 May and 5 July 1864

Status: read (30 Dec 2026). 23 of 23 cipher words (100.0%) are exactly what the key gives; 110 cipher numbers in 2 notices. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5582](https://github.com/dbourdeau/cyphersolver/issues/5582), CC BY 4.0.

## The notices

Schwäbischer Merkur (Stuttgart); Württembergische Landesbibliothek, kxp776859692.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 24 May 1864 | 8 | 8 | 8 | 0 | 38 |
| 5 July 1864 | 10 | 15 | 15 | 0 | 72 |

## How the cipher works

The alphabet of 25 letters (no j) is counted backwards: a = 25, b = 24, ..., z = 1. The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries every alphabet that runs in order, forwards or backwards, from any starting place, with up to four letters left out, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 444 different texts; best -2.10 per letter: 25 letters, without j, backwards, a = 25; best really different text -4.69
    pavianundeinethrenesprichtichliebedichpavianogedenkemeinundseiaufherbempfademeinlichtmeina | same letters as the key file
```

The kind of alphabet to try (in order, with few letters left out) was chosen with the contributor's key known. So this shows that the key is the best of its kind by far; it is not a blind solution.

`docs/_validate.py`: verdict pass.

## What was happening

Love verses from "the Baboon" to A. B. in D. Who they were and which town D. is, is not known. Other private messages stand beside them in the same column.

## Transcription doubts

- The review read the numbers on the library's whole-page images. In the first word of 24 May the last two numbers (25, 13) are partly broken; they agree with the same word on 5 July; read: 25, 13 (Pavian); checked: image, decode, transcription.

## Verification

- The review compared both notices with the library's page images: no difference.
- Images: https://digital.wlb-stuttgart.de/content/urn:nbn:de:bsz:24-digibib-kxp776859692-186405243/jpg/default/00000008.jpg ; https://digital.wlb-stuttgart.de/content/urn:nbn:de:bsz:24-digibib-kxp776859692-186407053/jpg/default/00000010.jpg
- `python decode.py --check`: 23 of 23 words, no unmarked difference. `docs/_replay.py merkur1864 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- none.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
