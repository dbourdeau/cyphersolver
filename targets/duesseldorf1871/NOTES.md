# Peter, N. and p.: eight number notices in two Düsseldorf newspapers, 17 February 1871 to 9 January 1872

Status: read (30 Dec 2026). 129 of 136 cipher words (94.9%) are exactly what the key gives; 598 cipher numbers in 8 notices. The floor for short texts is used for 4 of the 8 notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5583](https://github.com/dbourdeau/cyphersolver/issues/5583), CC BY 4.0.

## The notices

Bürgermeistereiblatt für die Kreise Düsseldorf und Mettmann and Düsseldorfer Volkszeitung; zeitpunkt.nrw (ZDB 3052033-2 and 3052037-X).

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 17 February 1871 | 6 | 37 | 37 | 0 | 157 |
| 5 March 1871 | 4 | 16 | 14 | 2 (floor) | 69 |
| 11 April 1871 | 4 | 20 | 18 | 2 (floor) | 88 |
| 18 April 1871 | 4 | 17 | 15 | 2 (floor) | 80 |
| 9 May 1871 | 3 | 18 | 17 | 1 (floor) | 79 |
| 11 July 1871 | 4 | 9 | 9 | 0 | 35 |
| 14 November 1871 | 4 | 10 | 10 | 0 | 43 |
| 9 January 1872 | 4 | 9 | 9 | 0 | 47 |

## How the cipher works

The alphabet of 25 letters (no j) starts at a = 21 and wraps round after 25. Every notice opens with a large ornamental E that is not part of the text, and single letters in clear (k, f, g, n, r, H, L, P, N, D, F) stand between the numbers. The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries every alphabet that runs in order, forwards or backwards, from any starting place, with up to four letters left out, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 454 different texts; best -2.24 per letter: 25 letters, without j, forwards, a = 21; best really different text -5.78
    seizufriedenpetermitallemwasdirzuduldenundzuleidenauferlegtglueklichwennichmitdirsagenkoen | same letters as the key file
```

The kind of alphabet to try (in order, with few letters left out) was chosen with the contributor's key known. So this shows that the key is the best of its kind by far; it is not a blind solution.

`docs/_validate.py`: verdict pass.

## What was happening

The notices tell part of a story. Peter must be content with what he has to suffer; a visit as "your brother" is announced; somebody feels betrayed and turned away by N.; somebody forgives "you" (plural) and suffers. In the autumn p. sends N. for letters and asks about Marie. The people cannot be named from this. The single letters in clear between the numbers are not explained.

Outside support:

- The notice of 31 October 1871 (a Tuesday, not counted here) points to "the number of last Friday"; the notice of 27 October stands in the paper of that Friday (contributor).

## Other notices in this key

Three more notices in the same key (28 April, 27 October and 31 October 1871) have three or four holes each and are not claimed as read by the contributor. They are kept in `other_notices.md` and are not counted.

## Transcription doubts

- 11 April 1871, line 1, `20 1[?]`: the paper has a hole after the 1; counted as a hole; read: z[u]; checked: image, decode, transcription.

## Verification

- The review opened the public image of every notice and compared all signs: no difference.
- Images: https://zeitpunkt.nrw/i3f/v21/10716740/2080,2480,752,700/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/10716779/2050,1440,782,620/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/10716862/2150,2640,640,520/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/10716874/2150,1600,520,600/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/10716914/2050,2910,580,500/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/10717039/2150,2650,682,560/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/10717324/2080,2950,560,290/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/10717459/2050,2660,818,620/full/0/default.jpg
- `python decode.py --check`: 129 of 136 words, no unmarked difference. `docs/_replay.py duesseldorf1871 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- monnte [konnte], komken [kommen] (5 March), ao [am] (11 April), verrathem, fortgewiesem (18 April), glteklich [gluecklich] (9 May): 6 words: **blocker `needs-physical-access`**: one wrong number each, clear on the scans; only the manuscript of the notice could show who made the slip.
- z[u] (11 April 1871): 1 word: **blocker `illegible`**: a hole in the paper has taken part of the second number and perhaps one more sign.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; see "Other notices in this key".
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
