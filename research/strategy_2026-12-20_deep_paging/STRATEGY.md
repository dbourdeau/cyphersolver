# Deep paging of cipher-bearing volumes (strategy, 20 Dec 2026)

Goal: about 100 more open, vetted ciphers of historical weight, from the archives already worked.

## What the record shows

- Catalogue-level searches are spent. The DECODE residue is done. No DECODE record has been added since 30 Oct, and the
  leads backlog holds 389 unvetted leads, 356 of them archive-only (`needs_archive_scan`).
- The large yields came from series where one volume holds many separately dated cipher pieces. Examples: AGN México
  DGIPS, 760; WBH 1920 radiograms, 550; Le Figaro notices, 194; PAAA intercepts, 205; BL Add MS, 218; HHStA, 115.
  Most of these were reached by a *sample* of a volume, not a full paging.
- Ginori Conti 29 (19 Dec) settled the point.
  - The first pass paged volumes with no known cipher: 3,040 images, nothing found.
  - The second pass paged the volumes already known to hold cipher: 5 promotions and 18 glossed siblings from about
    1,150 images.
  - Cipher clusters by volume: an envoy who ciphered one dispatch ciphered the next ones too.
- Riksarkivet (6 Nov) sheeted 118 volumes at only **15 images a volume** out of 32,459 images, and found cipher in 9 of
  them. Those volumes were never paged in full.

## The strategy

1. **Sibling paging.** `volumes.json` lists 910 catalogue volumes with online images, 886 of them holding a single
   entry. Page each volume in full and add every further bare cipher letter as its own row (one letter, one key, one
   entry). Check each against the existing entries for that volume, and look for decipherments beside, between the
   lines or below each piece before calling it open.
2. **Full paging of sampled volumes.** Page in full the volumes where a 15-image sample found cipher (Riksarkivet), then
   the rest of the sampled series in date order of diplomatic weight.
3. **Order by how scriptable the host is**, at most two agents at once (the shared rate limit), and at most one agent in
   Chrome.

| Wave | Host (volumes in `volumes.json`) | Route | State |
|---|---|---|---|
| 1 | Riksarkivet (42) and the 9 cipher volumes of the 6 Nov sample, then Stedingk despatches | curl, lbiiif with a Referer header | briefed 20 Dec |
| 1 | PARES, AGS Estado and other legajos (124) | Chrome over the Spanish VPN | briefed 20 Dec |
| 2 | CEHM (41), generic IIIF (38), AIS/HHStA (10), Gallica (11), Teca (12) | curl / openapi / AIS cookie | next |
| 3 | BL (220, where digitised), DDB/Arcinsys (61), szukajwarchiwach (14), Hungaricana (12) | BL IIIF tiles; portals | later |
| - | archive.org (241) are mostly printed editions: not paged | - | - |

Stop a volume after it has been paged in full, or when 300 images have passed with no cipher. Record the stopping
point in the sweep's `log.md`.

## Lessons so far (20 Dec)

- **Riksarkivet:** the volumes where the 6 Nov sample found cipher (Wulff, Camerarius, Bonde, Lilienthal, Ebers) all
  have `targets/` folders already, so their rows were duplicates or read, and the deep pass gave nothing new. Before
  paging a volume, check it against `ls targets` and the targets' NOTES.
- **PARES:** curl gets 403 (a geo block) and Chrome got 429 on its first request (IP-wide). Parked; try again in a few hours.
- **CEHM:** the 13 Dec sweeps took items from the catalogue descriptions only. The Limantour and Reyes letter-books
  were never paged (wave 2, running).
- **Vienna/Paris:** the AIS Kartons have no images (Polen I 66-74, Frankreich Varia 2-3). 821 Gallica views gave 1 promotion (11373).
- **CEHM:** 981 images gave 1 promotion (11375). The Limantour Libro2 cipher stops at 15 Aug 1893.
- **BL:** 158 of 160 shelfmarks are not digitised and 2 are offline since the cyber attack, so wave 3 BL is not pageable.
- **German state archives (DDB/Arcinsys):** the catalogue entries come from descriptions, with no scans to page.
- **Remaining pools:** PARES (36 units, after the 429 lifts), the CEHM resume points in that sweep's `log.md`, and the
  BL "Yes (unavailable)" volumes once they are restored.
