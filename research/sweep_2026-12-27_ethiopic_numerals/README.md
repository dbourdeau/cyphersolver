# Ethiopic manuscripts: names written in numerals sweep (27 Dec 2026)

Searched: the open data of Beta maṣāḥǝft (GitHub `BetaMasaheft/Manuscripts`, one archive, 20,761 records), all dates.

1. `scripts/w13_scan.py`: words such as cryptographic, cipher, secret script, undeciphered. 52 records.
2. `scripts/w13_num.py`: runs of Ethiopic numerals that are not well-formed numbers, decoded with the letter values below. 172 runs, nearly all dates with a slip or machine transcription.

Also searched, on archive.org, for the same words: d'Abbadie 1859, Chaîne 1912, Zotenberg 1877 (Paris), Wright 1877 (British Museum), Dillmann 1848 (Bodleian).

## The system

Each letter is written as the numeral of its place in the Ethiopic syllabary; vowels are not shown.
h 1, l 2, ḥ 3, m 4, ś 5, r 6, s 7, q 8, b 9, t 10, ḫ 20, n 30, ʾ 40, k 50, w 60, ʿ 70, z 80, y 90, d 100, g 200, ṭ 300, p̣ 400, ṣ 500, ḍ 600, f 700, p 800.

It is known to cataloguers. Two records explain a name written this way, and the script found both without being told, which checks the values:
London, BL Or. 660, f. 4r (1654/5), *za-Walda Hāymānot*, and BL Or. 808 (1769/70), *Walda Māryām*. A third (ESsmm001) says the scribe's name is written so.

## Read here

**Paris, BnF, Éthiopien d'Abbadie 149, head margin of f. 85v** (Gallica `btv1b10088591z`, view 91; the record says f. 86v). 19th century by its hand, or a little earlier.
The cataloguer: "for the most part composed of numbers possibly representing encrypted words", printed with one sign as a gap.

    ዝመጽሐፍ፡ ፹፶፩፴፷፴፪፻፪፡ ወልዱ፡ ፪[ ]፶፮፬፮፻፬፡ ዘወሀቦ፡ ፳፻፪፡ ፮፯፻፵፪

| Group | Values | Letters | Reading |
|---|---|---|---|
| 1 | 80 50 1 30 60 30 200 2 | z k h n w n g l | za-Kāhna Wangēl |
| 2 | 2 [ ] 50 6 4 6 100 4 | l [z] k r m r d m | la-Zǝkra Māryām |
| 3 | 20 100 2 | ḫ d l | Ḫayla |
| 4 | 6 700 40 2 | r f ʾ l | Rufāʾēl |

> "This book is of Kāhna Wangēl, son of Zǝkra Māryām, which Ḫayla Rufāʾēl gave him."

- **Confirmed from outside the cipher:** the plain purchase note on f. 79v of the same book names its owner, *zǝntu maṣḥaf za-Kāhna Wangēl*.
- The writer puts the sign for 100 where 90 (y) is wanted, twice, in *Māryām* and in *Ḫayla*. The two signs are close in shape.
- The gap sign is visible on the scan but is not shaped like the 80 of the first group. *Zǝkra* is therefore a proposal; the rest does not depend on it.
- **Prior art:** d'Abbadie 1859 (pp. 162-163) and Chaîne 1912 (no. 149) do not mention the note; the Beta maṣāḥǝft record does not read it. Conti Rossini's *Notice* was not opened.

## Not read, or only noted

- CJN005, f. 98r: four numerals ፳፺፬፩ (ḫ y m h) beside Psalm 105:25. Too short.
- GT001 (18th c.): a cryptographic colophon, edited by Bausi 2022. Not opened.
- EAP 823-1-1-11 and 823-1-1-13 (19th c. scrolls): "magic cryptographic words". No transcription.
- IHA0858 and IHA1146 (Arabic, 20th c.): spectacle-letter alphabets.
- Paris, d'Abbadie 96: "écriture secrète, dite des Liqawnt" (d'Abbadie 1859) is, in the modern record, a short text of abbreviations called *nagara liqāwǝnt*, hardly intelligible. Not a letter cipher as far as the record shows; leaf not seen.
  **Corrected 28-29 Dec 2026:** it is a letter cipher, ten pairs of letters that change places; see `targets/abbadie96`. The leaf and its key were already in print (Conti Rossini 1927, pp. 524-528), and the rule from another book (Kebede 2017, table 14).
- Also met on the way: Vat. et. 118, three squares with undeciphered symbols and Greek text; not followed up.

No unread row. `candidates.json` is empty.

## Access

betamasaheft.eu forbids robots in robots.txt; one page was asked for in the same call that fetched robots.txt, and nothing after. The GitHub copy is open.
Images: `openapi.bnf.fr`, 14 requests, 3 s or more apart. github.com: one archive.

Read by Claude Opus 5.6 from the scan and the published transcription; not checked by a reader of Geʿez.
