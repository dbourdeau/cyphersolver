# The cipher-writer and his echo: two number notices in Kölnische Zeitung, 17 April and 12 May 1846

Status: read (30 Dec 2026). 48 of 48 cipher words (100.0%) are exactly what the key gives; 248 cipher numbers in 2 notices. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5590](https://github.com/dbourdeau/cyphersolver/issues/5590), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 17 April 1846 | 8 | 26 | 26 | 0 | 128 |
| 12 May 1846 | 6 | 22 | 22 | 0 | 120 |

## How the cipher works

The alphabet of 25 letters (no j) has the odd numbers running down from a = 25 to n = 1, then the even numbers running up from o = 2 to z = 24. The answer of 12 May uses the same alphabet but has b = 22 and f = 4, always the same way, where the first notice has b = 23 and f = 15. The full table is in `key.tsv` and `key_b.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries simulated annealing over all one-to-one alphabets, with nothing given but the word divisions, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 200 starts, 26 words
    -317.3   50 starts   96.9% of signs as in the key  16=b(key v) 22=p(key y) 23=k(key b)
            tausend gruesse an sie und ihre sch unwohlsein hat mich berhindert am dinstag und mittwoch zu erscheinen krieflich wenn es geht das naehere for eber p
    -320.1    1 starts   96.9% of signs as in the key  16=b(key v) 22=k(key y) 23=p(key b)
            tausend gruesse an sie und ihre sch unwohlsein hat mich berhindert am dinstag und mittwoch zu erscheinen prieflich wenn es geht das naehere for eber k
    -320.8    4 starts   96.9% of signs as in the key  16=b(key v) 22=v(key y) 23=k(key b)
            tausend gruesse an sie und ihre sch unwohlsein hat mich berhindert am dinstag und mittwoch zu erscheinen krieflich wenn es geht das naehere for eber v
key_b.tsv: 200 starts, 22 words
    -285.3   53 starts   93.3% of signs as in the key  16=b(key v) 22=f(key b) 4=p(key f)
            clebe ist in seinen neuen faedern und umgefungen zu schoen als dasz es dem geehrten chipper schreifer sein unwohlsein nicht bertreifen sollte
    -286.4   39 starts   98.3% of signs as in the key  16=k(key v)
            cleke ist in seinen neuen baedern und umgebungen zu schoen als dasz es dem geehrten chiffer schreiber sein unwohlsein nicht kertreiben sollte
    -294.9    2 starts   97.5% of signs as in the key  16=w(key v) 18=k(key w)
            clewe ist in seinen neuen baedern und umgebungen zu schoen als dasz es dem geehrten chiffer schreiber sein unkohlsein nicht wertreiben sollte
```

`docs/_validate.py`: verdict pass.

## What was happening

On 17 April 1846 somebody who signs "v. d. A." excuses himself or herself for not coming on Tuesday and Wednesday. On 12 May a stranger answers in the same cipher and jokes that the beauties of Cleve should cure the illness. So the first notice was read by a stranger within four weeks. The answer proves it, but prints no plain text. The three numbers 14, 1, 21 in the signature of the answer (u, n, c with this key) are not explained and not counted.

Outside support:

- The paper of 17 April 1846 is No. 107 and the first notice stands at the end of its supplement, as the answer says ("in fine") (contributor).
- The "new baths" of Cleve: the owners of the Friedrich-Wilhelm-Bad advertise it in the same paper on 31 May 1846, p. 9, as opening on 10 June 1846 (contributor; the review opened no image of that page).

## Transcription doubts

- 12 May, b = 22 and f = 4: printed that way in every place (b four times, f twice), where the first notice has 23 and 15; with the key of the first notice, 17 of the 22 words would be exact; read: b and f, the second writer's own values (`key_b.tsv`); checked: image, decode, transcription.

## Verification

- The review opened the public image of every notice and compared all signs: no difference.
- Images: https://zeitpunkt.nrw/i3f/v21/7942650/3080,5330,860,440/full/0/default.jpg ; https://zeitpunkt.nrw/i3f/v21/7942838/2940,5260,1000,500/full/0/default.jpg
- `python decode.py --check`: 48 of 48 words, no unmarked difference. `docs/_replay.py koelnische1846 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: A stranger read the first notice in 1846 and answered in the same cipher (12 May 1846); no plain text was printed. The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- the signature "IX 14, 1, 21, K." of 12 May: 3 numbers: **blocker `too-short`**: the key gives u, n, c; what the signature means is not known. Not counted as cipher words.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
