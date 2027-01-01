# ferdinando1700: Prince Ferdinando de' Medici to Lodovico Fantoni in Vienna, 1700 and 1701

Status: read in part, 60 of 68 cipher words. Six letters are read by the short-text rule, two (ff. 79r and 105r) in part. The rest is blocked.
Contributed by Tarruck Wheeler (issue #5415, December 2026), on a key found by this project's hunt of 23 December 2026.
Method: key recovered based on adjacent plaintext. Not in the catalogue: the hunt had filed the letters as read.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/ferdinando1700.html)

## The letters

University of Pennsylvania, Kislak Center, Ms. Codex 1440, letters of the Prince of Tuscany to Lodovico Fantoni in Vienna.
Public domain, on OPenn. Only some words of each letter are in cipher.

| letter | signs | cipher words | from the key | by the words over the cipher | letter left out | open | class |
|---|---|---|---|---|---|---|---|
| [Poggio a Caiano, 22 May [1700], f. 75v](https://openn.library.upenn.edu/Data/0002/mscodex1440/data/web/4968_0151_web.jpg) | 29 | 4 | 4 | 0 | 0 | 0 | read |
| [Florence, 24 July 1700, f. 63r](https://openn.library.upenn.edu/Data/0002/mscodex1440/data/web/4968_0126_web.jpg) | 61 | 12 | 10 | 2 | 0 | 0 | read |
| [Pratolino, 17 August 1700, f. 61r](https://openn.library.upenn.edu/Data/0002/mscodex1440/data/web/4968_0122_web.jpg) | 36 | 9 | 9 | 0 | 0 | 0 | read |
| [Pratolino, 4 September 1700, f. 103r](https://openn.library.upenn.edu/Data/0002/mscodex1440/data/web/4968_0206_web.jpg) | 28 | 6 | 6 | 0 | 0 | 0 | read |
| [Pratolino, 18 September 1700, f. 105r](https://openn.library.upenn.edu/Data/0002/mscodex1440/data/web/4968_0210_web.jpg) | 58 | 14 | 11 | 0 | 1 | 2 | read in part |
| [Pratolino, 25 September 1700, f. 79r](https://openn.library.upenn.edu/Data/0002/mscodex1440/data/web/4968_0158_web.jpg) | 73 | 17 | 12 | 1 | 4 | 0 | read in part |
| [Livorno, 28 January 1701, f. 95r](https://openn.library.upenn.edu/Data/0002/mscodex1440/data/web/4968_0190_web.jpg) | 24 | 4 | 3 | 0 | 1 | 0 | read |
| [Livorno, February 1701, f. 99r](https://openn.library.upenn.edu/Data/0002/mscodex1440/data/web/4968_0198_web.jpg) | 10 | 2 | 2 | 0 | 0 | 0 | read |

The letter of f. 75v gives no year.

## The key

a 20 12 · c 24 · d 62 · e 40 14 · f 33 · g = · h 74 · i 10 15 · l 23 · m 64 · n + · o 17 30 · p 46 · q 36 · r x · s 60 · t 54 · u 19 50 · z xx.

x is a crossed stroke, xx the same with a second pair of strokes, + a cross in a circle, = two long strokes. A dot over a sign doubles the letter. 36 is q, and once g (Guastalla). The Prince writes his 8 lying on its side.

## Evidence

- Words are written over the cipher on ff. 63r, 75v and 79r (partly in pencil), and over one word of f. 105r.
- The same key reads the five other pages.
- By the contributor's report 2,000 shuffles of the letters give at best -3.41 on those pages against -2.30 for the key. This was not repeated.

## Words with a slip

- f. 105r: **det[e]rminato** (detrminato)
- f. 79r: **d[i]** (d), **carteggand[o]se** (carteggandse), **g[r]an** (gan), **q[u]esti** (qesti)
- f. 95r: **Prag[a]** (prag)
- f. 63r: **parentado** (earentado) and **Guastalla** (qua?tall), f. 79r: **Cauniz** (catniz): by the contributor's report the plain word is written over the cipher.

## Remarks

The key is not the one of [montauti1692](../montauti1692/NOTES.md), of the same circle ten years earlier. The contributor counts 66 of 68 words with the slips and 61 without; here *d[i]* on f. 79r is a hole too, and the three words with plain text over them are counted as read.

## What was checked

- The key was run over all the signs by script (decode.py --check).
- The images were not compared in the review: on 30 December 2026 the server broke off before the pages were complete.
- A web search by the contributor found library descriptions and no reading. DECODE was not searched.
- No person has checked the images or the texts.

## Transcription doubts

- f. 105r, *non* - read: 30 and + run together; checked: image (by the contributor's agent only), decode.
- f. 63r, word over 24 17 60 54 12 - read: the signs spell costa, the word above looks like costì; checked: image (by the contributor's agent only), decode.
- f. 75v, the name - read: Pichililino by the signs, the word above looks like Pichilifino; checked: image (by the contributor's agent only), decode.

## Remaining gaps

- 70 80 after *notizie* (f. 105r) - blocker: no-key-material
- 70 90 75 93 99, a person (f. 105r) - blocker: no-key-material
- Six words with a letter left out (ff. 79r, 95r, 105r) - blocker: no-key-material

## Escalation

- [x] siblings: the hunt looked at all 547 images; these eight pages have cipher.
- [x] clear-pages: used for the key.
- [x] known-keys: the key of montauti1692 differs.
- [x] print: a web search only.
- [x] key-rebuild: done.
- [x] retry: the contributor compared every sign a second time.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5415). Key and most of the passages before him: the hunt of 23 December 2026 in this project.
