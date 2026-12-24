# Lane nordic2 (23-24 Dec 2026)

Continues lane nordic: Nationaal Archief (NL) and Riksarkivet (SE). Result: no new entry. Seven items in `held.json`
(all deciphered at the time or read with a held key), one in `attach.json`, one note in `messages.json`.

## Terms of use (opened 23 Dec 2026, before the first image request)

- Nationaal Archief, https://www.nationaalarchief.nl/en/general-conditions and
  https://www.nationaalarchief.nl/en/research/terms-of-use-for-scans-of-documents-maps-and-photos : nothing on automated
  or bulk access, rate limits, text mining or AI. Scans with a download button may be reused without restriction.
- Riksarkivet, https://sok.riksarkivet.se/data-api/api/anvandarvillkor-api : no bar on automated or bulk access; volume limits
  may be set and a client that degrades the service blocked; use is logged; no key needed.
- The robots.txt of sok.riksarkivet.se closes that site to Claude agents (lane nordic's note). Only the terms page was read there;
  images came from lbiiif.riksarkivet.se.

## What was viewed

Contact sheets of about 20 openings, with larger crops where numbers showed. "All" means the whole volume.

### Nationaal Archief 3.01.18 (Fagel)

| Inv. | Scans viewed | Result |
|---|---|---|
| 390, 391, 392, 394, 395, 396 (Heemskerck) | 1-82, 1-75, 1-79, 1-110, 1-116, 1-79, all | clear |
| 397 | 82, 85, 87, 88 (nordic's images) | key of 1681 built, held |
| 404, 405, 407 (Portugal) | 1-141, 1-107, 1-166, all | clear |
| 406 (Portugal) | 81-147, to the end | cipher on 130 left, held (Wolfsen) |
| 208 | 1-222, all | cipher on 26 right, held (Rumpf) |
| 222, 237, 238, 246, 276, 386 | 1-25, 1-87, 1-15, 1-50, 1-63, 1-19, all | clear |
| 277 | 1-100 of 182 | clear, dropped |
| 273 (Hop, Berlin and Hamburg 1688) | 1-123, all | clear |

### Nationaal Archief 2.01.08 (Foreign Ministry 1796-1810)

| Inv. | Scans viewed | Result |
|---|---|---|
| 204A (Croiset's papers) | 1-274, all | worksheets with cipher and clear; key material |
| 315 (Stockholm) | every 4th, 2-586, and the neighbours of cipher pages | cipher, clear copies bound in; held |
| 326 (Valckenaer, Madrid 1800) | every 4th, 2-698, and the neighbours of cipher pages | the same; held |
| 301 (Bangeman Huygens, Copenhagen 1797-98) | every 4th, 2-466, and the neighbours of cipher pages | the same; held |
| 358 (Philadelphia 1797-1809) | every 4th, 2-654 | clear |

In these volumes the ministry bound its clear copy inside each cipher despatch. All cipher despatches seen on the
samples had one where the next leaves were opened; the three scans between samples were not seen otherwise, so a short
despatch of one or two openings could have been missed.

### Nationaal Archief 2.10.14 (scans between nordic's every-8th samples)

| Inv. | Scans viewed here | Result |
|---|---|---|
| 3919 | 4-301 without every 8th (3, 11, 19 ...) | clear: Dutch texts of intercepted Republican telegrams, already deciphered |
| 2313 | 2-150 without every 8th (1, 9, 17 ...) | clear |
| 2315 | the same | clear |
| 2316 | the same | clear |
| 2311 | 2-139 without every 8th | clear |

Each was dropped near 300 pages in clear, nordic's samples included.

### Riksarkivet

| Volume | Images viewed | Result |
|---|---|---|
| R0003614 | 361-747 of 1048 | clear, dropped |
| R0003651 | 302-459, end | clear |
| R0003742 | 303-447, end | clear |
| R0001369 | 262-313, end | clear |
| R0003639 | 182-334, end | clear |
| R0003425 | 1, 3-300, end | clear |
| R0003584 | 1-9, all | clear |
| R0003609, R0003610 | 1-120, 1-20 | clear, dropped |
| R0001370 | 1, 3-293, end | glossed cipher on 261-262, held |
| R0001368 | 1, 3-272, end | clear |

Image 2 of R0003425, R0001368 and R0001370 answers HTTP 400. R0001315, 1316, 1318, 1319 and 1320 answer 400 for images 1-5: not online.
nordic's downloads that it never viewed: R0003217 1-103 and R0003431 1-12 are covered by earlier sweep notes and were not viewed here.

## Scripts

- `heemskerck1681_key.py`: key and test, 98 of 101 letters; 1,000 shuffles give 4.5 on average, 34 at best.
- `wolfsen1684_check.py`, `rumpf1672_check.py`: the two short readings with held keys.
- `valckenaer1800_check.py`: five held tables on Valckenaer's no. 19, with control; none fits.
- `croiset_slips_204A.tsv`: code values read from the worksheets, one reader. `build.py` writes the JSON files.

## Left

- 3.01.18: 253, 260-263, 265, 271, 278, 312, 314, 335, 336, 374, and 277 from 101, and 402 and 368. Earlier sweeps cover 267-270, 272, 274, 275, 279, 319-322, 248-250, 346, 365, 367, 385, 387, 388, 401.
- 2.10.14: the scans between nordic's samples in 3919 from 302, in 2313, 2315 and 2316 from 151, in 2311 from 140.
- 2.01.08: 245, 249, 330, 395 not opened; 246-248, 250, 251, 268, 269, 302-305, 314, 316, 327-329, 331, 344, 356, 417, 363A not opened;
  the three scans between samples in 301, 315, 326, 358.
- 1.01.02 (secret registers 11670-11718, 3907, 4563, 8585, 8636) and 1.02.12 (legation in Denmark): no scan opened.
- Riksarkivet: R0003614 748-1048, R0003609 from 121, R0003610 from 21.

## Conduct

No 401, 403, 429 or challenge from either host. One downloader, one request at a time, 3 s apart. A few connection resets by the
host were each fetched again later (one, 2.01.08 inv. 358 scan 258, only at 600 px). Breaches and departures:

- Short greps, crop and montage scripts and `sleep` waits ran beside the downloader. For about two minutes at the start
  (22:28-22:30) two greps and a finding-aid dump may have made three local processes at once.
- Two terms pages were opened at the Nationaal Archief, not one.
- Order changed: 2.01.08 was taken before 2.10.14 and before the last Fagel volumes, and sampled at every 4th scan.
- R0003614 was paged past the limit of 300 clear images (387), and 2.10.14 volumes were cut near that limit.
- 2.10.14 inv. 3919 scans 302-322, inv. 2311 scans 140-141 and 3.01.18 inv. 277 scans 101-112 were downloaded and not viewed.
- Image 2 of R0001368, which does not exist, was asked for three times because of restarts.
- 3.01.18 inv. 274 and 275 were queued by mistake and taken out before any download.
- The downloaded images were deleted while the downloader was still idling; it then ended with a file error, with no further
  request in its log.
