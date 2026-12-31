# "I." to his dear F.: two part-coded notices in Kölnische Zeitung, 17 June and 27 November 1861

Status: read (30 Dec 2026). 18 of 18 cipher words (100.0%) are exactly what the key gives; 77 cipher numbers in 2 notices. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5581](https://github.com/dbourdeau/cyphersolver/issues/5581), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 17 June 1861 | 6 | 8 | 8 | 0 | 37 |
| 27 November 1861 | 6 | 10 | 10 | 0 | 40 |

## How the cipher works

The alphabet runs backwards and wraps round. On 17 June a = 23 in an alphabet taken as 25 letters (no j). On 27 November a = 3 in an alphabet of 22 letters: a to u without j, and two more of v, w, x, y, z that do not occur (written w and z in key_b.tsv as a guess). The full table is in `key.tsv` and `key_b.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries every alphabet that runs in order, forwards or backwards, from any starting place, with up to four letters left out, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 2394 different texts; best -2.96 per letter: 25 letters, without j, backwards, a = 23; best really different text -4.80
    hotelmiddendorfmuelheimanderruhrdeini | same letters as the key file
key_b.tsv: 4655 different texts; best -3.18 per letter: 22 letters, without jvwx, backwards, a = 3; best really different text -4.26
    liebefdeinimidendorfinmuelheimanruhrmann | same letters as the key file
```

The kind of alphabet to try (in order, with few letters left out) was chosen with the contributor's key known. So this shows that the key is the best of its kind by far; it is not a blind solution.

`docs/_validate.py`: verdict too short.

## What was happening

I. is sorry to have missed F. and gives the address of a hotel at Mülheim an der Ruhr. Five months later I. writes again, now as "Mann" (husband), from the same house. Only names, address and signature are in cipher; the rest is in clear.

Outside support:

- 20 June 1861 was a Thursday, as the first notice says.
- A company calls its shareholders to a meeting "im Hotel Middendorf hier" at Mülheim an der Ruhr in the same paper, 19 March 1861, p. 4 (contributor; not opened by the review).

## Transcription doubts

- 27 November, "Midendorf" is printed with one 22 (d), against "Middendorf" in June; the key gives every letter, so it counts as read; read: Midendorf; checked: image, decode, transcription.
- 27 November: two letters of the 22-letter alphabet do not occur; read: w = 5 and z = 4 in `key_b.tsv`, a guess that touches no word; checked: image, decode, transcription.

## Verification

- The review opened the public image of every notice and compared all signs: no difference.
- Images: https://zeitpunkt.nrw/i3f/v21/9330282/4300,5080,1034,440/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/9334815/4400,6080,945,560/full/0/default.jpg
- `python decode.py --check`: 18 of 18 words, no unmarked difference. `docs/_replay.py koelnische1861 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- none.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
