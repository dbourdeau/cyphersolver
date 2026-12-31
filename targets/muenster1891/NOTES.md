# The spy: two notices with shifted letters in Münsterischer Anzeiger, 6 and 9 September 1891

Status: read (30 Dec 2026). 14 of 16 cipher words (87.5%) are exactly what the key gives; 95 cipher letters in 2 notices. The floor for short texts is used for 1 of the 2 notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5588](https://github.com/dbourdeau/cyphersolver/issues/5588), CC BY 4.0.

## The notices

Münsterischer Anzeiger (Münster); ULB Münster, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher letters |
|---|---|---|---|---|---|
| 6 September 1891 | 4 | 5 | 5 | 0 | 35 |
| 9 September 1891 | 4 | 11 | 9 | 2 (floor) | 60 |

## How the cipher works

Every letter is moved four places forward in the alphabet of 25 letters (no j); z is followed by a. Word breaks and capitals are kept. J in "Jyiviv" is the printer's capital I. The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the letters alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries every alphabet that runs in order, forwards or backwards, from any starting place, with up to four letters left out, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 410 different texts; best -2.69 per letter: 25 letters, without j, forwards, a = 5; best really different text -5.59
    heuteunmoeglichmorgendieselbestundederschluesseleuerergeheicschkiftistvielzuleichtzufindeh | same letters as the key file
```

The kind of alphabet to try (in order, with few letters left out) was chosen with the contributor's key known. So this shows that the key is the best of its kind by far; it is not a blind solution.

`docs/_validate.py`: verdict pass.

## What was happening

A rider announces a visit and then puts a meeting off by a day. On 9 September a stranger who signs "Spion" (spy) tells the writers, in their own cipher, that their key is far too easy to find. So the cipher was broken by a reader of the paper within the week. The answer prints no plain text.

Outside support:

- On 6 September 1891, p. 2, the paper reports that two infantry regiments and a Jäger battalion marched into Münster on the 5th, as the notice of 31 August says (contributor; not opened by the review).

## Other notices in this key

A first notice in the same key (31 August 1891, p. 2) has 12 of 15 words exact and is not claimed as read by the contributor. It is kept in `other_notices.md` and is not counted.

## Transcription doubts

- 9 September, `Jyiviv`: printed with J, and the key has no j; J is taken as the printer's capital I. Counted as read; if it is counted as a third slip, the notice falls to 8 of 11 words; read: Euerer; checked: image, decode, transcription.

## Verification

- The review opened the public image of every notice and compared all signs: no difference.
- Images: https://zeitpunkt.nrw/i3f/v21/5694686/2990,4600,660,250/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/5694702/3060,4700,640,200/full/0/default.jpg
- `python decode.py --check`: 14 of 16 words, no unmarked difference. `docs/_replay.py muenster1891 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: A stranger who signs Spion broke the cipher in September 1891 and said so in the paper in the same cipher; no plain text was printed. The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- Gehei[m]sch[r]ift and finde[n] (9 September 1891): 2 words: **blocker `needs-physical-access`**: g for q, o for v and m for r, clear on the scan.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; see "Other notices in this key".
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
