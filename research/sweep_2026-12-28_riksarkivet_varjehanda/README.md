# Riksarkivet sweep (2026-12-28)

Run by William L. L. Williams V (willwilliams111) with Claude Opus 5.5 (Anthropic), 28 Dec 2026. Two volumes picked
from `python tools/build_coverage.py --next 20` (ranks 1 and 2 on that day) and paged in full.

**One lead** (`candidates.json`), not vetted: an unsigned French letter to Gustav II Adolf with number-cipher
passages, in a volume that the 19 Dec 2026 sweep (`research/sweep_2026-12-19_riksarkivet_skrivelser/`) recorded as
"no cipher seen". Two coverage records are added to `sweep_coverage.json` (one red, one green).

## Routes

- IIIF from this network: `https://lbiiif.riksarkivet.se/collection/arkiv/<NAD id>` (collection),
  `https://lbiiif.riksarkivet.se/arkis!<R-number>/manifest`, and images
  `https://lbiiif.riksarkivet.se/v3/arkis!<R-number>_<nnnnn>/full/!1400,1400/0/default.jpg`. Regions in pixels
  (`x,y,w,h`) work; `pct:` regions answer HTTP 501. Images smaller than the size asked for answer 400 with `1100,`;
  `!w,h` avoids that.
- The server was slow on 28 Dec (8 to 16 seconds an image, a few transfers cut off and fetched again). No 403, 429 or
  503 was met.
- `sok.riksarkivet.se/arkiv/...` answered 403 to plain requests from this network; it was not needed.
- The first manifest of 1133.07/~/35, `R0001322`, answers HTTP 400 (as the 19 Dec sweep found for units 26-35); the
  live series is `R0002230`.
- Requests to lbiiif.riksarkivet.se: about 290 in all (two collections, three manifests, 263 images and about 20
  enlarged regions), one at a time.

**Added at review, 29 Dec 2026.** The letter is the one in issue #4055, filed on 25 Dec 2026 by gauthierpiarrette with a key and a reading (about 46 of
50 cipher words by their count). It was not yet in the repository when this sweep ran. The row is kept as a second, independent copy of the
numbers and is not merged into `research/leads.json`. The two copies differ in two places: `24.34.99.24.50` here is `24.84.99.24.50` in #4055
(its key has no letter for 34), and `45 69` here is one number, 4569, there.

## Search terms

None: both volumes were paged image by image, not searched.

## Volumes paged

| Volume | Title | Image series | Images | Seen | Result |
|---|---|---|---|---|---|
| SE/RA/2105/I/A/11/15 | Diplomatica Gallica, Residenten Antoine de Courtin, Beskickningshandlingar, 1655-1661 | R0003501 | 102 | 1-102 | no cipher (red) |
| SE/RA/1133/1133.07/~/35 | Skrivelser till Gustav II Adolf, Varjehanda skrivelser och suppliker | R0002230 | 161 | 1-161 | cipher on images 35-36 (green) |

Method: every image at 1400 px on the long side, looked at in contact sheets of eight (about 900 px a spread); pages
with figures or unusual script looked at again at about 1600 px (IIIF regions). `fetch.py` and `contact_sheet.py`
re-run it. Images were kept outside the repository and are not included.

## Finds

1. **Unsigned French letter to Gustav II Adolf, about 1631-1632.** 1133.07/~/35, R0002230, image 35 (right page) and
   image 36 (left page). About 40 lines, a third in cipher: dot-separated two-digit numbers (20-99) in 14 runs, and
   three- and four-digit numbers (825-4569) for names and words. No decipherment on the leaves. The clear text names
   Pappenheim and the Landgrave; the writer speaks of "cet Estat" and "nostre armée" and closes "Voila Sire" without
   a signature. The numbers were run through every numeric letter key under `targets/` (2,799 key files): none
   fits. The row is class B, not vetted.

Cipher runs as transcribed (one reading, numbers to be checked by a second reader):

```
p. 1  touchant 41.40.45.33.65.28.43. de 4532.825. | de son 31.28.46.25.97. | le 1009. de 3812. |
      obligerions 1157. ou de 1981. | contre 24.28.29.94. pour 1402 son 2910. et 1742. les 45 69. |
      que nous y pourrions 2252. | V.M. auroit les 26.90.72.70. 2047. | qu'il 96.76.22. |
      24.34.99.24.50.22.94.25. son 2910. | à la 45.88.42.80.91. de nostre 825. | le 1009. devant 3812. |
      ici 1742. | en 1257. à ce 3791. et 3577. | ou en 1981. | ces 3651. qui sont le 2497. de son 2910. |
      de passer 41.22. | à l'853 | 45.28.46.40.41.65.88. et entrer dans le pais de 3043. | en tel 3573 |
      de Dieu 79.69. et 31.40.25.4083
p. 2  de l'1691 et de l'3328. | le 2836. | qui est 40.[24 struck].29.32.42.28.50.94. de 93.97.73.47. vers son 825. |
      ledit 3043. | 46.72.29.98.24.31.40.42. | à ses 1769. | l'853. à son avantage.
```

## Checked and left out

- R0002230 images 37-40: a Swedish letter in an unusual phonetic spelling ("thinä i the", "til hiälp", "findäs",
  "E. K. M. nådigasth"); plain Swedish, not cipher.
- R0002230 image 9 (figures in columns): a muster list, as the 19 Dec sweep noted.
- R0002230 images 55-58: French letters from Hamburg, 1628, and on Mansfeld's expedition, clear.
- R0003501 (Courtin): subsidy accounts and memoirs, Courtin's letters, Charles X Gustav's letters in Latin, Paris
  notarial acts and Italian bills of exchange on the Constantinople ransom money, 1657-1659; all clear.

## What is left

- The lead: identify the writer (hand; the struck word after "provinces de"; French letters of 1631-1632 in the other
  1133.07 units, in Diplomatica Gallica and Hollandica) and look for his key among the Riksarkivet Chifferklaver.
- The rest of the `--next` list for Riksarkivet: SE/RA/2119/2119.1/I/6/11 and /12 (Thomas Funck, Koncept,
  1711-1713), SE/RA/2119/2119.1/I/9/30 (1742), SE/RA/2119/2119.7/4 (Diplomatica Tunisica), SE/RA/2115/I/5/18
  (Cantersten, 1648), SE/RA/2115/I/22/108 (Wachschlager, 1698), SE/RA/2115/II/3/248 (Johan Kock, 1650-1653) and the
  Ulrika Eleonora series K 228-254 (SE/RA/710003/02/007/d/2).
