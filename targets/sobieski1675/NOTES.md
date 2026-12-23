# John III Sobieski to Mikołaj Sieniawski, two letters in figures, September 1675 (Kraków, Czartoryski 2756 IV, nos. 45 and 53)

Status: no write-up. **Already solved at the time**: in both originals someone wrote the letters above the numbers. New here: the transcription, the key set out from the pairs, a test of it from one letter to the other, and the date of no. 45. No new reading is claimed.

Contributed by Brice Dudout, with Claude agents (claude-opus-5-6). No person has checked the figures against the images.

## Documents

Biblioteka Książąt Czartoryskich, Rkps 2756 IV, letters of John III and Maria Kazimiera, mostly to Mikołaj Hieronim Sieniawski, Crown standard-bearer. On [Polona](https://polona.pl/preview/c7408569-ef9f-48bb-85a5-969ca424ffad), marked public domain. The images are not in this repository.

| no. | folios | Polona view (from 0) | date | numbers |
|---|---|---|---|---|
| 45 | 175r, 176v | 194, 195 | 17 September 1675 | 808 |
| 53 | 205r, 206v | 230, 231 | 7 September 1675 | 701 |

The Polona record does not mention a cipher. The contents list at the head of the volume (pp. VI-VII, signed Łukasz Gołębiowski) does ("cyframi") and summarises both letters. We looked at small images of the other pages of the volume and saw no other page in figures; a few figures inside a clear letter could have been missed.

**Date of no. 45.** The contents list gives none. The letter ends "dnia 17 septembra 1675", with 17 and 1675 as plain figures. This fits its neighbours in the list: no. 36 is of 18 September from the camp near Lwów, and no. 37 of 20 September from Gliniany, the road the King announces here.

## System (`key.tsv`)

One two-figure number for each letter, run together without word breaks: 11 h, 12 z, 13 o, 14 u, 15 e, 16 a, 17 l, 18 w, 19 r, 24 k, 25 s, 26 b, 27 y, 28 i, 30 f, 31 c, 33 m, 34 g, 35 t, 36 d, 37 n, 39 p. No homophones, no code words. 18 18 is the form of address *W.W.*

- **41** is seen once, without a letter above it: *de41teritati*, so *x*.
- **60 70 40 50** follow the signature of no. 45 without letters above. Not explained.
- *q* and *j* do not occur; *i* and *y* serve for *j*. *f* rests on one word (*infanterie*).

## Test

The protocol was written after a first look at the pages, when it was clear that both letters carry letters between the lines (`verification/frozen/PROTOCOLE.md`, in French). The key was taken from f. 175r alone, frozen, and applied once to no. 53.

| | share of 667 numbers agreeing with the letter above |
|---|---|
| frozen key | **0.9955** (664; bar 0.95): met |
| best of 200 shuffled keys | 0.349, then 0.231 (cap 0.30): **missed** |

The second condition was set without checking what a shuffled key can reach on a 22-letter alphabet, where getting two or three frequent letters right is enough. We leave it as written: one of the two conditions failed.

- The three disagreements are slips of the time: 26 with *k* above (f. 205r l. 21, the clerk wrote *bu* for *ku*), 15 with *y* (f. 206v l. 3), and 33 whose letter looks like *n* (f. 205r l. 2).
- **Not blind to the letters above**: the first transcriber noted numbers and letters in one pass. The second reader was told to ignore the letters and saw neither key nor text.
- The hashes have no outside time stamp.

## Two transcriptions

- **No. 53**: 700 of 701 numbers the same. The other, f. 205r l. 9, no. 3, is under a blot: read 31, *c* above.
- **No. 45**: about 60 of 808 differ. In some 35 the second reader has 30 or 31 where we read 36: here the 6 often has its upstroke set apart, under the letter *d*. Seven or so are cut by the edge or spoilt by damage. The rest are mostly 25/15. The letter above decides each of these in favour of the first reading, except at the edges. The second reader's file is `verification/n45-lecture-B.txt`.

## Slips and doubts in the texts

- No. 45: 17 for 27 in *tedl* (= *tedy*) and *ktorlm* (= *ktorym*); *wowody* for *woiewody*; *na ten ten*; *Wilzniany*, a place on the Gliniany road, not identified. At the end of f. 175r l. 6 the last number is cut (*iu[sz]*).
- At f. 175r ll. 21 and 24 the letter above a clear 35 looks like *m*; the sense needs *t* (*ten*, *Tatarowie*).
- No. 53: 24 for 35 in *kak* (= *tak*); *Lwow wbrocilismy*; *przes t urodzonego*; 39 13 for 39 19 in *wypoawuiemy*. Ten numbers (*potrzebe W.W.* again) are struck out on f. 206v ll. 2-3; we did not count them.
- *Wi. W. a będzie* (no. 53, l. 12-13): taken as the address to Sieniawski, not certain.

## Prior art (23 December 2026)

- Repository, issues and pull requests: nothing on these letters. `research/polish_archives/README.md` names the volume as one that may contain cipher passages and is worth a look, not viewed and not made a lead. `sieniawski1708` and its sisters are letters to his son, in other keys.
- DECODE: the full public list (10,106 records, read without an account on 23 December 2026) searched for Sobieski, Jan III, John III, Sieniawski, Czartoryski, Lwów and 1675: no record of these letters. The list shortens some name and place fields.
- Print: three web searches, nothing found. The volume is used by historians, and J. Woliński printed documents of this war (*Materiały do dziejów wojny polsko-tureckiej 1672-1676*, *Studia i Materiały do Historii Wojskowości*); we found no free copy online and have not opened that edition, so the letters **may be in print**.

## Remaining gaps

- the four numbers after the signature of no. 45 (no letters above)
- a check of Woliński's edition and of other prints of the letters of 1675
