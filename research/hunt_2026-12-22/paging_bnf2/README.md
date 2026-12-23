# paging_bnf2: BnF intercepted and received letters (22 Dec 2026)

Continues `../paging_bnf/` and `../paging_early/`. No ready record; 18 held entries; **one unread letter found and read here** (fr. 20651, f. 57).

Route: volumes chosen by the wording of the printed catalogues and of the Biblissima IIIF search; images from `openapi.bnf.fr` IIIF v3, one
request at a time; every third view (second view where marked), scored by a small image classifier trained on this lane's pages; the highest-scoring
tiles looked at by eye; around each cipher the neighbouring leaves were opened for a decipherment.

## Volumes (25)

| Volume | Ark | Views fetched / total | Result |
| --- | --- | --- | --- |
| Baluze 163 | btv1b9001517m | 200/401 (every 2nd) | f. 7 to d'Avaux, glossed; held |
| Baluze 331 | btv1b10721731w | 225/394 (every 2nd, and neighbours) | ff. 38, 100, one key; held |
| Baluze 188 | btv1b90014586 | 108/198 (every 2nd, and neighbours) | ff. 22-23; held |
| Baluze 165 | btv1b90015166 | 176/528 | no cipher seen |
| Baluze 332 | btv1b10721661r | 183/549 | Mazarin to Colbert 1651, known key; held |
| Baluze 167 | btv1b9001489r | 143/429 | d'Avaux and Saint-Chamond 1637, glossed, keys printed by Tomokiyo; held |
| Dupuy 452 | btv1b10036146c | 174/295 (every 2nd, and neighbours) | Carpi and Raince 1525, each followed by its decipherment; held (3) |
| Dupuy 261 | btv1b10035459x | 93/223 | Carpi about 1510, and a sign-cipher letter, both with decipherments; held (2) |
| Dupuy 462, 466 | btv1b10034209r, btv1b10035958c | 71/215, 82/247 | no cipher seen |
| Dupuy 486 | btv1b10036768c | 166/506 | no cipher seen (the catalogue names a "Déchiffrement", not met in the sample) |
| Dupuy 573, 604, 446 | btv1b10034916g, btv1b10034991j, btv1b10034828d | 111/334, 104/313, 47/142 | no cipher seen |
| Lorraine 377 | btv1b90008143 | 355/735 | Breval, glossed; held |
| Lorraine 378 | btv1b90010901 | 74/222 | no cipher seen |
| Clairambault 313 | btv1b9000775f | 121/342 | du Bellay June 1529, already in `targets/dubellay`; held |
| Clairambault 317, 324 | btv1b90006968, btv1b9000770c | 127/381, 116/348 | no cipher seen |
| Espagnol 143, 335 | btv1b10033185j, btv1b10036663r | 142/428, 18/54 | no cipher seen (143 is largely print and copies) |
| Mélanges de Colbert 26 | btv1b10035069t | 299/779 (all of 7-65) | La Thuillerie 1645-1648, two systems, glossed; held (2) |
| Mélanges de Colbert 27 | btv1b100361431 | 157/473 | register of instructions 1642-1643; no cipher seen |
| fr. 20651 | btv1b9062224p | 154/260 (all of 1-101) | baron du Tour, Scotland 1602-1603: three systems, see below; held (3) |
| fr. 20978 | btv1b105006740 | 147/447 | no cipher seen |

Cinq Cents de Colbert 31 was only partly fetched (ff. about 168-190: clear copies, among them intercepted letters in clear) and is not counted.

## The find: fr. 20651, f. 57r

A whole page of cipher, 26 lines, about 1,219 signs, endorsed "Dup.ta", without a gloss, in a system used nowhere else on views 1-100. No match by eye with
the 60 key pictures of Tomokiyo's Henri IV page. Solved from the ciphertext alone: French, on James VI, the ministers, the
Catholics and the Queen, with the riot at Edinburgh "il y a quatre ans". Score -2.02 per sign against -2.55 for the same signs shuffled. Files in
`readings/dutour1603_f57_*`. One reader only: it needs a second reader, a search of Teulet and Kermaingant, and a target folder.

The same volume has long unglossed pages in the two known keys (Court to du Tour, Tomokiyo from fr. 15972; Beaumont and du Tour, Tomokiyo from
fr. 15975). They were tested on code groups, not read. Pages in `held.json`.

## Searches run

- Biblissima IIIF search: 591 terms, each with the number of manifests returned, in `biblissima_terms.tsv`. Dupuy 263, 264 and 269 and Colbert 341 and 403 give
  no manifest for the volume.
- Repository: `research/archive_sweep_2026-10/known.py` and `git grep` for the volumes and for each correspondent with cipher.
- Web: one search for a Gallica record of Dupuy 269 (nothing found); two for fr. 20651 and the wording of f. 57 (no printing found).
- Tomokiyo's Henri IV page and its key pictures (one picture, Maisse signature, is a 404).
- DECODE live site: not checked. Lasry: only the lists stored in the repository.

## What the sampling can and cannot say

"No cipher seen" holds for the tiles looked at, not for the volume: two views in three were not fetched in most volumes, and in several only the
18 to 60 highest-scoring views were looked at by eye. Glossed or thin cipher lines can score low (Baluze 163, view 19, scored .105).

## Blocks

- `archivesetmanuscrits.bnf.fr`: 404 for robots.txt, 403 for one record page; not tried again.
- `openapi.bnf.fr`: no 403 or 429. A spell of HTTP 500 and 502; the downloader was then stopped, rested and slowed. Views 87, 90, 171 and 174 of fr. 20651 failed at
  first and were fetched later. Views 444 and 447 of fr. 20978 return 400.
- Pace: until that stop, urgent views had a 1.5 s pause after each download, so some requests may have been under 2 s apart. After it, 2.3 s after each.

## What is left

- **Dupuy 269** (Guillaume du Bellay, Turin 1537-1538): the printed catalogue gives ff. 41 and 58 wholly in cipher, f. 60 and ff. 62-70 partly, and
  names no decipherment. No online copy found. Also Dupuy 264 (f. 181, Chappuys, Rome) and 263 (f. 121). Best leads of the lane.
- Colbert 341 (f. 108, Pacheco to Cardenas, 1 Aug 1656, a printed copy nearly all in cipher), Colbert 403, Baluze 103, 119, 157: no copy found or not opened.
- Queued, not viewed: fr. 23518, 17990, 6651, 17972; Baluze 148; Italien 529, 531, 532, 533; Colbert 3, 24, 27, 35, 394, 395, 396, and the rest of 31.
- Spare: Baluze 322, 330; Colbert 390-393, 399. Clairambault 329 is known work (Bourrilly, Lasry).
- Left out: fr. 3029 and fr. 3092.
