# A whole page of 799 numbers: Rudolf Mosse's advertisement in Neueste Nachrichten, Munich, 27 January 1870

Status: read (30 Dec 2026). 107 of 109 cipher words (98.2%) are exactly what the key gives; 799 cipher numbers in 1 notice. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5584](https://github.com/dbourdeau/cyphersolver/issues/5584), CC BY 4.0.

## The notices

Neueste Nachrichten aus dem Gebiete der Politik (Munich); Bayerische Staatsbibliothek, bsb10541700, image 562.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 27 January 1870 | 16 | 109 | 107 | 2 | 799 |

## How the cipher works

a = 1, b = 2 and so on through an alphabet of 25 letters (i and j together), z = 25. Double letters are run together into one number: 1" = ä, 145 = 14 and 5 = oe (ö), 205 = 20 and 5 = ue (ü), 1825 = 18 and 25 = sz (ß). The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries every alphabet that runs in order, forwards or backwards, from any starting place, with up to four letters left out, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 464 different texts; best -2.39 per letter: 25 letters, without j, forwards, a = 1; best really different text -5.73
    durchabgeschlossenenpachtvertragmitdenherrenverlegernderfliegendenbltternwirddenselbenallw | same letters as the key file
```

The kind of alphabet to try (in order, with few letters left out) was chosen with the contributor's key known. So this shows that the key is the best of its kind by far; it is not a blind solution.

`docs/_validate.py`: verdict pass.

## What was happening

The advertising agent Rudolf Mosse fills a whole page with numbers under a heading in clear, "Wichtig für Industrielle!" (Important for manufacturers!). It looks like a puzzle made to be solved: the key is the simplest number alphabet there is. He sells space in a new weekly supplement of advertisements to the Fliegende Blätter, the Munich humour weekly.

Outside support:

- Mosse announces the weekly advertising supplement to the Fliegende Blätter in clear in other papers of November 1869 to January 1870 (contributor; not opened by the review). None of them has this wording.

## Transcription doubts

- Lines in heavy type: many figures are filled with ink, so that 3 and 8 or 9 and 0 look alike on the image of 1,301 x 2,068 pixels. There the sense decides between them; read: as the contributor's two copies have them; checked: image, decode, transcription.
- Third line from the foot, `11 9 8[?] 8 5 17` in saemmtlicher: the first 8 is blotted and could be a 3; counted as a hole; read: 8; checked: image, decode, transcription.

## Verification

- The review compared the page line by line with the public image; the lines in heavy type can only be read with the help of the sense.
- Images: https://api.digitale-sammlungen.de/iiif/image/v2/bsb10541700_00562/full/full/0/default.jpg
- `python decode.py --check`: 107 of 109 words, no unmarked difference. `docs/_replay.py mosse1870 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- Hambur[g] and saemmtli[c]her: 2 words: **blocker `needs-physical-access`**: 9 stands where 7 is needed, and a blotted figure that looks like 8 where 3 is needed.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
