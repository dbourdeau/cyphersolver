# paging_early: volumes looked at page by page (22 Dec 2026)

Result after the second read (lane paging_bnf, 22 Dec 2026): 1 ready; four records moved to `held.json` because keys in the volumes read them (`verified.json`). Contact sheets of 165-330 px per opening, suspects at 1000-2600 px. A sheet can hide a line or two of cipher, so "clear" below means none seen, not proof of none.

## Routes
- BnF: manifests and images from openapi.bnf.fr (IIIF v3), one request at a time, about 2.3 s apart. No 403 or 429; two 502 answers at the end. Arks found through Biblissima. robots.txt: 404 on openapi.bnf.fr and Biblissima, none on archivesetmanuscrits.bnf.fr.
- Nationaal Archief: zvt.nationaalarchief.nl/api/eads/<archive>/clevels/<inv>, images from service.archief.nl/iip. One 400 for a scan narrower than the width asked. The paths used are not disallowed.
- archive.org: OCR of Fotheringham, Montereul, vols I-II.
- Not used: web.archive.org (closed). Riksarkivet images need a Referer header and answered 403 without it, so that part was not done. fr. 3029 and 3092 were not touched.

## Paged
| Volume | Seen | Outcome |
|---|---|---|
| fr. 15994 (btv1b9007464s) | views 1-512, all | 4 records; the rest is glossed |
| fr. 15995 (btv1b9064593k) | views 4-266, all | 1 record; letters of 16 and 29 Nov 1640 have decipherments on ff. 146-147 and 155 |
| fr. 15987 (btv1b9060910f) | odd views of 1-805 | cipher glossed throughout |
| fr. 15985 (btv1b10724071x) | views 1-122 of 490 | glossed; 3-line tail on f. 104 held |
| fr. 15972 (btv1b10721410g) | odd views 1 to about 233 | treated by Tomokiyo; tail ff. 40-41 held |
| fr. 16039 | views 1-131 | treated by Tomokiyo, stopped |
| fr. 3414 | views 128-168 | two held |
| fr. 4102 | views 1-3, 62-86, 128-144 | clear |
| fr. 15934 | views 30-41 | clear |
| fr. 3995 | views 42-50, 86-116 | key sheets |
| Espagnol 132 | cipher letters | public keys, held |
| fr. 15988 (btv1b10086094q) | sample: 34 of 1181 views | much cipher, glossed wherever viewed (Desmarets to Puysieux 1615-16 and later) |
| fr. 15955 (btv1b9061220q) | sample: 24 of 838 views | cipher on views 15, 63, 87, glossed |
| fr. 15979 (btv1b9061227m) | sample: 27 of 659 views | no cipher seen |
| NA 1.02.20 inv. 1, 6, 7, 8, 9, 11, 12, 13, 25, 26, 27, 28, 31, 32, 34, 37, 41, 47, 64, 121, 130, 131, 133 | all scans, except inv. 13 (1-92) | clear |
| NA 1.02.20 inv. 17 | 134 scans | keys, and the 1715 intercepts (held) |
| NA 1.02.20 inv. 33 | 160 scans | Hamel Bruynincx 1737, already catalogue 7101, solved |
| NA 1.02.20 inv. 164 | scans 1-61 of 78 | code books of 1747 |
| NA 1.02.04 inv. 20 | 62 scans | clear |

Staten-Generaal secret liassen: 4 of 297 Secrete-kas volumes are digitised, and none of the four holds letters.
Bellievre fr. 15892, 15893, 15895, 15896, 15899-15901, 15907-15910: no digitised copy found through Biblissima, so not paged.

## Searches
- Cached Cryptiana pages, regex on the shelfmarks: 15985, 15987-15989, 15955, 15957-15959, 15973, 15979, 15994, 15995 absent; 15975, 16046, 16092, 16104, 16105, 16107, 16110, 16145, 16147, 16149 present and skipped.
- DECODE dump: Montereul, Montreuil, Graymond, Bellievre, 15994: 0 hits.
- known.py: 15994 0; Montereul gives catalogue 1034 and lead 1035; Graymond 0; Calkoen gives the 8 Dec sweep (catalogue 7101).
- Web: Montereul to Mazarin June 1646; Montereul to Bellievre 22 Dec 1646; Graymond 1648-49; Montereul 1641 and fr. 15995. Only the 1898-99 edition came up.

## For the coordinator: catalogue 1034
The double at fr. 15994 f. 139 does not close the entry. The printed letter CLV is complete; the eight undeciphered lines belong to the letter before it, Bellièvre to Brienne, 24 June 1647. Lead 1035 has the same error. Evidence and proposed wording: `catalogue_corrections.json`.
The two letters to Mazarin of May and June 1648 that Fotheringham left unread (vol. II, p. 497 note) may have doubles at views 355-378. Not checked.

## Left
- fr. 15985 views 123-490; fr. 15988, 15989 (btv1b100860955), 15955 and 15979 in full; fr. 16151 (btv1b52000533f), 16150 (btv1b90643163), 16153 (btv1b9063795s), 15957 (btv1b90612926), 15959 (btv1b9061291s), 15958 (btv1b9061189c): not opened. In the volumes from London, look for leaves without a gloss.
- fr. 4137 no. 112; fr. 3980 nos. 26 and 28.
- NA 1.02.20: the rest of the inventory with scans (from inv. 118 on, among them 122, 123, 126, 127, 129, 213-234, 484, 485, 604-1358). NA 1.02.04 inv. 10, 15, 26 and 1.02.03 inv. 32, 33.
- Riksarkivet: Stedingk, Oxenstiernska samlingen, De la Gardie, Tessin, Reuterholm: nothing done.
- Cinq Cents de Colbert, Dupuy, Baluze, Clairambault, Italien: nothing done.

## Second reading by lane paging_bnf2 (22 Dec 2026)

The one ready record of this lane was read at the second reading and moved to `held.json`; `ready.json` is now empty. The work is in `readings/`.
