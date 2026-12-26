# Munich to Count Törring in Vienna, 1721-1722 (BayHStA, Gesandtschaft Wien 140 and 143): a second Bavarian code rebuilt and tested; the letters are already known in clear

Status: **key rebuilt and tested; the letters are already known in clear.** Over their numbers stands the decipherment of the time. The key learned from two of them was tested once on a third, kept out: **155 of 173 (0.896)**, best permuted key 0.092. One undated leaf has numbers without decipherment on its first page: **decoded, not read** (24 of 41 enciphered words sure, 0.585). We claim no new reading.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 140** (digital object ebd354a4-48ab-4ddf-adb9-10706679a70f) and **143** (6fefe3a3-e4e4-4b60-b0a5-312c7a2a377d), https://www.gda.bayern.de . No image is copied here.

| Piece | Images | Decipherment of the time | Use |
|---|---|---|---|
| The Elector Max Emanuel to Count Törring, Munich, 26 July 1721, "à mydy" | Wien 140, 097 right-098 left | over nearly all numbers | key |
| The Elector to Törring, Munich, 4 March 1722 | Wien 143, 062 right-065 right | over nearly all numbers | key |
| De Wilhelm to Törring, Munich, 4 March 1722, sent with it | Wien 143, 066 right-067 | over most numbers | **kept out, test** |
| De Wilhelm to Törring, Munich, 20 March 1722 | Wien 143, 055-056 | over nearly all numbers | second key |
| Undated leaf | Wien 140, 058 | none on 058 left and the first lines of 058 right | decoded |

The letter of 1721 ends in clear, in the first person and signed by the Elector: he speaks of his satisfaction and of an "ediffice solide et magniffique" for "toute ma famille". That of 4 March 1722 has a postscript in clear, also in the first person: the letter is of his dictation, written on 26 February and held back on purpose.

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/). They say nothing about AI analysis or text mining.

**How the images were taken.** On the night of 23 to 24 December 2026 (UTC 01:20 to 01:38) Claude agents drove Brice Dudout's own Chrome: ordinary browser identity, no login, nothing told the site an agent was at work. One tab, one stream; each image was opened by navigating to its IIIF address (`/full/max/0/default.jpg`), one call per image, then photographed as screenshots. No JavaScript loop, no script, no curl. It was still an automated series: 36 images listed in advance (Wien 131 to 143), 39 page loads, at least 17 seconds apart, 28 in the median, nobody watching each one. No refusal. The survey pictures at 900 pixels came from another run, a serial download inside a tab, one image about every 4 seconds.

## The code

A **one-part code in French alphabetical order**, like that of 1718 in `torring1718` but another table: 50 *a*, 146 *ce*, 204 *de*, 233 *e*, 381 *la*, 383 *le*, 549 *que*, 592 *s*, 654 *tout*, 697 *vous*, 699 *Vienne*, against 23 *a*, 119 *ce*, 177 *de*, 206 *e*, 354 *la*, 356 *le*, 522 *que*, 565 *s*, 627 *tout*, 672 *Vienne* in 1718. Numbers from about 730 to 829 stand mostly for persons and carry no gloss. So these letters cannot name the persons 757, 727, 728, 733, 736 and 756 of 1719, for which the volumes had been opened.

- `verification/key_tested.tsv`: the tested key, 303 numbers, 185 of grade A (same gloss in both copies, two places at least), 118 of grade B.
- `key.tsv`: made **after** the test by the same program on all glossed pages, the kept-out letter included: 321 numbers, 208 of grade A, 113 of grade B. Not tested itself.

## Test

Protocol, copies, key and programs were hashed before the run (local hashes only, `verification/GEL.txt`).

| | Result | Best of 5 times 1,000 permuted keys | Required |
|---|---|---|---|
| Grade A values equal to the gloss, Wien 143, 066 right-067 | **155 of 173 (0.896)** | 0.092 | 0.80, 60 places, 0.30 above |

**A first run measured nothing.** One copy named its pages "W143", the other "143", so the program found no common page and the key was empty: 0 of 0 (`MESURES.txt`, part B). The prefix was removed, nothing else, the files hashed again and the program run (`INCIDENT-1.md`, `MESURE-B2.txt`). The empty run showed no score of the kept-out letter, only that 205 numbers and glosses agree. Part A of `MESURES.txt` is another test, of the table of 1718.

Most of the 18 misses are a letter more or less in the gloss (*fait* for *fai*, *un* for *vn*). The copyists saw numbers and glosses on the same image.

## The leaf without decipherment (Wien 140, image 058)

Part of a letter with clear and coded words mixed. On 058 right the decipherment starts at line 8; from there it is known in clear. Before that, with `key.tsv`: 41 enciphered words, **24 sure** (values of grade A or B, same number in both copies), 17 open. Among the open ones are persons (764, 797, perhaps 693) and 746, 747, 739, which stand before 291, probably *florins*. Left out of the count, the three persons make it 24 of 38 (0.632). It speaks of a letter, of a sum kept "en son entier pour la personne qui elle est destinée", and says "S. A. S. E. en a [un] dessein secret". No second reader was asked, since we do not claim it read.

## Prior art (24 Dec 2026)

No key and no edition found on 24 Dec 2026. Searched: this repository, pull requests and issues ("Törring", "Gesandtschaft Wien 14"); one web search. **Not done:** printed studies.

Searched later the same day:

- DECODE, public search without an account: no record for "Törring", "Max Emanuel", "Bayerisches Hauptstaatsarchiv" or "Gesandtschaft Wien". "Bavaria" gives 154 records. The archive stands there as "Bavaria Main State Archive"; sorted by place, its records are all from one volume, Kurbayern Äußeres Archiv 4591 (1475-1625). Others that are Bavarian: a key in Brussels (R940, 1553-1729) and keys in British Library Add MS 32270, the earliest dated 1741 (R7998); R8003 carries only the dates of the whole volume, 1719-1839. Judged by their dates and titles: **not compared with this key**.
- Cryptiana (its index, read in a saved copy, and the pages "Some German Ciphers: 1540-1815" and "Habsburg Codes and Ciphers", read online; the other pages not one by one): nothing on Törring or on 1721.
- HCPortal (our copy of 23 Sept 2026: metadata of 1,493 cryptograms and an index of keys, not the live site): nothing on Törring, Max Emanuel or this archive.

## Remaining gaps

- 113 grade B values, and the persons from about 730 on - blocker: workable; the survey shows more pages with numbers in Wien 140 (056-073) and Wien 143 (059-061, 077-079), not taken at full size.
- Wien 140, image 058: date, writer and 17 words - blocker: workable; the neighbouring images 056-073 were seen at 900 pixels only.

## Limits

- The pencil glosses are pale; copies may have been helped by the sense of the word.
- All copyists are Claude agents. Protocol and programs are in French.

## Escalation

- [x] print: 26 Dec 2026. DECODE public search (Törring, Max Emanuel, Karl Albrecht, Gesandtschaft Wien, Alonne and others), Cryptiana (German page, Habsburg page, code index) and the AI register of HCPortal: nothing on these letters. In print the marriage talks are known in outline: the *Allgemeine Deutsche Biographie* article on Törring, and A. Philipp, *August der Starke und die pragmatische Sanktion* (1907), pp. 11-12. Neither quotes these letters. Not seen: Hüttl, *Max Emanuel* (1976); Braubach, *Prinz Eugen von Savoyen*; De Leeuw on the d'Alonne keys was used through `dalonne1712keys` only.
