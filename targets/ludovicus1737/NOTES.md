# ludovicus1737: an alchemical pocket book of 1737, with its title, author and ingredients in cipher

Status: read in part by the strict count, 308 of 325 cipher words (94.8%; the bar is 95%). The other 17 words have a slip of the writer and their sense is clear; blocked.
Contributed by Tarruck Wheeler (issue #5418, December 2026), on a key found by this project's hunt of 23 December 2026.
Method: key recovered from ciphertext-only. Not in the catalogue: the hunt had filed the book as read.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/ludovicus1737.html)

## The book

University of Pennsylvania, Kislak Center, Ms. Codex 508, "Alchemical treatise" (a title given by the cataloguer), 1737. Public domain,
on [OPenn](https://openn.library.upenn.edu/Data/0002/mscodex508/data/web/1681_0006_web.jpg). German with some Latin; one hand. The library places it in Switzerland. Most of the text is in clear.

| folio | signs | cipher words | from the key | with a slip |
|---|---|---|---|---|
| F. 1r, title page | 41 | 6 | 6 | 0 |
| F. 2r | 38 | 5 | 4 | 1 |
| F. 2v | 27 | 3 | 3 | 0 |
| F. 3r | 29 | 4 | 4 | 0 |
| F. 3v | 18 | 2 | 2 | 0 |
| F. 4v | 40 | 8 | 8 | 0 |
| F. 6v, heading | 34 | 8 | 6 | 2 |
| F. 7r | 87 | 17 | 16 | 1 |
| F. 7v | 21 | 4 | 3 | 1 |
| F. 8r | 18 | 4 | 4 | 0 |
| F. 9r | 59 | 11 | 11 | 0 |
| F. 9v | 14 | 2 | 2 | 0 |
| F. 10r | 42 | 6 | 5 | 1 |
| F. 14r | 95 | 19 | 18 | 1 |
| F. 16r | 17 | 2 | 1 | 1 |
| Ff. 18r and 18v | 32 | 4 | 4 | 0 |
| F. 53v | 51 | 8 | 8 | 0 |
| Ff. 54v to 55v, the first light | 361 | 58 | 57 | 1 |
| Ff. 56r and 56v, the second light | 94 | 14 | 14 | 0 |
| F. 57r | 147 | 25 | 24 | 1 |
| F. 58r | 247 | 45 | 45 | 0 |
| F. 58v | 149 | 26 | 26 | 0 |
| F. 59r | 106 | 16 | 15 | 1 |
| F. 75r | 124 | 28 | 22 | 6 |

The count holds five catchwords (*arum, tinc, tinctura, kul, der*). Without them it is 304 of 320, 95.0%.

## The key

Signs are named as in [key.tsv](key.tsv):

a I · a -- · a :. · b B · c ) · d d · e Z · e .. · f F · g 9 · h h · i 5 · i . · k K · l L · m M · n [ · o U · o ' · p p · p P · r r · s S · t t · u 7 · u : · w W · x x · z j · b cB · en n(..) · in n(.) · un n(:) · an n(:.) · n n

Every vowel has a drawn sign and one of dots. The dots can stand inside the n sign: one dot *in*, two *en*, two one above the other *un*, three *an*.

## Evidence

- The first light (ff. 54v-55v) stands in English in Oxford, MS Ashmole 1408, pp. 239-243 ([text](https://www.alchemywebsite.com/everbrn.html)). Compared in the review: the same amounts and steps in the same order. The contributor found it after the reading.
- By the contributor's report 17 words stand in both sets of vowels, and 2,000 shuffles of the letters give at best 7 of 215 words in a German word list, against 138 for the key. Not repeated.
- F. 59r says in clear what f. 58r says in cipher: one part on ten parts of molten silver gives good gold.

## Words with a slip

- F. 2r: **orient[a]lische** (orientilische)
- F. 6v, heading: **[golt]** (goolt), **a[u]s** (aos)
- F. 7r: **a[u]rum** (arum)
- F. 7v: **a[u]rum** (arum)
- F. 10r: **hu[d]ropisin** (huoropisin)
- F. 14r: **re[d]uciren** (recuciren)
- F. 16r: **ti[n]ctura** (tiectura)
- Ff. 54v to 55v, the first light: **glie[n]den** (glieden)
- F. 57r: **[span]** (spain)
- F. 59r: **bri[c]hig** (brihig)
- F. 75r: **[d]ise** (hise), **wircun[g]** (wircun), **[o]der** (wder), **s[o]l** (swl), **[v][o]n** (own), **ge[w]er** (geoer)

## Remarks

Petrus Ludovicus is not identified. Bartholomeus Korndorffer, whom f. 9r names in clear, is the man who wrote the two lights down in the Oxford copy. The contributor also compared the second light with a recipe printed by Blavatsky in 1877; that was not checked.

## What was checked

- The key was run over all the signs by script (decode.py --check): 308 of 325, as the contributor counts.
- The Oxford text was read and compared with ff. 54v-55v.
- The images were not compared in the review: on 30 December 2026 the server broke off before the pages were complete.
- A web search by the contributor found no reading of the cipher. DECODE was not searched.
- No person has checked the images or the texts.

## Transcription doubts

- f. 14r, third sign of *re[d]uciren* - read: c; checked: image (by the contributor's agent only), decode; a stroke of the line above runs through the place, so a d is possible.
- f. 75r, the marks inside the u sign - read: as in the table of slips; checked: image (by the contributor's agent only), decode; dot and stroke are not kept apart on this page.

## Remaining gaps

- 17 words with a letter wrong, missing or too many - blocker: no-key-material

## Escalation

- [x] siblings: the hunt looked at all 167 images; the contributor looked again at the pages next to the cipher.
- [x] clear-pages: ff. 57r and 59r repeat in clear what stands in cipher.
- [x] known-keys: not needed.
- [x] print: the Oxford copy of the first light.
- [x] key-rebuild: done.
- [x] retry: the contributor compared all cipher words a second time.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5418). The way in and parts of the text before him: the hunt of 23 December 2026 in this project.
