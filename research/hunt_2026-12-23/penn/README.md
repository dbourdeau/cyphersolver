# Lane penn: OPenn (openn.library.upenn.edu), 23 Dec 2026

Ready 0, held 6, attached 2 (catalogue 169 and 2130). The host never blocked us. One small breach of the rate rule, below.

## Results

- **Attached to catalogue 169 (Mellon MS 29), best find.** University of Delaware MSS 95 item 18, ff. 22v-25v, is a Latin second
  copy of the same zodiac cipher, and f. 29r of the same volume gives the twelve cover names in clear. The target's notes list the lack of
  a clear copy or key as the blocker. The cipher itself is still unread: `delaware95_18_transcription.md`.
- **Attached to catalogue 2130.** College of Physicians 10a 132: a fresh transcription for the marked holes.
- **Held, read or readable:**
  - Penn Ms. Codex 508 (1737, German, letter substitution): `codex508_reading.md`
  - Penn Ms. Codex 1440 (letters of Ferdinando de' Medici, number cipher of 1700-1701): `codex1440_reading.md`
  - Penn Ms. Codex 466 (Portinari letters 1529): two systems, both glossed or keyed in the volume. The Dieci key was not tested against
    catalogue 4491, 4492, 4493 and 4503, which are worth a try with it.
  - LJS 409 (glossed)
  - University of Delaware MSS 95 item 15, ff. 17r-25v (vowel cipher): `delaware95_15_reading.md`
- **Ready: none.** No unread cipher was found that the catalogue does not already hold.

## How it was done

- All titles come from the site's CSV lists (13,100 items). `ljs_list.tsv` lists the 314 LJS files with title, date, language, images
  and a count of ranking keywords in the description. The count is a script's ranking, not a judgement.
- TEI descriptions fetched and screened by script for cipher words: all LJS, about 640 Penn, about 290 of other libraries.
  Only the hits were read by eye. The descriptions of the two Delaware finds say nothing about cipher, so a clean description proves little.
- Page images are the web JPEGs at `Data/<repo>/<ms>/data/web/`. They were viewed on contact sheets of 24 pages, with suspects enlarged.
- **Limit of the sheets:** number and sign ciphers, and odd letter strings in a clear book hand, show at that size. A cipher in ordinary
  Latin, Hebrew or Arabic letters inside a dense or cursive page can be missed. "No cipher seen" below means no more than that.

## Pages seen (image numbers count from 0 at the front cover)

| Manuscript | Seen | Outcome |
|---|---|---|
| Penn Ms. Codex 1440 | all 547 images | cipher ff. 61r, 63r, 75v, 79r, 95r, 99r, 103r, 105r; held |
| Penn Ms. Codex 466 | whole | two ciphers; held |
| Penn Ms. Codex 508 | all 167 images | cipher; held |
| College of Physicians 10a 132 | ff. 75r-76v closely; for the rest see `attach.json` | attached to 2130 |
| LJS 409 | ff. 1r-8v (all) | glossed; held |
| Delaware MSS 95 item 14 | images 0-23, 96-115 | Rupescissa, clear; 24-95 fetched, not viewed |
| Delaware MSS 95 item 15 | images 0-143 of 146 | cipher ff. 17r-25v; held |
| Delaware MSS 95 item 16 | images 0-167 of 624 | clear Italian alchemy (Christophorus Parisiensis); single letters stand for steps and substances, as in the Lullian tracts, not a cipher; rest not viewed |
| Delaware MSS 95 item 17 | images 0-95, 120-143 of 226 | clear Latin alchemy |
| Delaware MSS 95 item 18 | all 166 images | cipher ff. 23r-23v; attached to 169 |
| Science History Institute, Othmer MS 1 | all 210 images | Latin recipes, no cipher seen; f. 102v SATOR square |
| LJS 448 | images 0-311 of 748 (to f. 154v) | clear Italian and Latin recipes and letters, one of them signed as Giovanni Battista della Porta (f. 102r); no cipher seen; dropped after 300 pages |
| LJS 500 | all 209 images | clear Latin recipes, no cipher seen |
| LJS 226 | all 21 images | magic seals with divine names (Sigillum Dei type), a horoscope square, a maze; no cipher seen |
| LJS 463 | images 0-23, 48-71, 96-143 of 157 | German calendar and medicine, no cipher seen |
| LJS 403 | ff. 1r-158r | no cipher seen |
| LJS 470 | images 0-119 | clear Hebrew; about nine magic characters f. 20v |
| LJS 186 | ff. 35r-56v | "Disquisitio Cryptologica" on the optical telegraph; no unread cipher |
| Penn Ms. Codex 1449 | images 341-412 | cipher manual with its keys, ff. 174r-176r |
| Penn Ms. Codex 1680 | images 0-115 | number oracles, not cipher |
| Penn Ms. Codex 505 | ff. 1r-60v | German with ordinary alchemical signs |
| CAJS Rar Ms 691 | images 0-71 of 78 | Hebrew amulets, standard amulet signs |
| CAJS Rar Ms 698 | images 0-47 of 56 | Hebrew amulet treatise with ring letters |

LJS 51 was not redone. Unknown-looking signs were compared by eye with alchemical signs, amulet (ring-letter) alphabets and shorthand.

## Access, blocks and rules

- No 403, 429 or bot check. A few timeouts, retried. robots.txt bars only the TIFFs; none was fetched.
- **One breach:** at the very start two requests ran for a few seconds while the CSV loop was still running. After that a single
  downloader made one request at a time, started at least 3 seconds apart; after a slow download the pause before the next was as short as 1 second.
- Vetting: `known.py` was run on the shelfmarks; web searches were made for Codex 508 and Delaware items 15 and 18 only. For Codex 1440
  no literature search was made. The Lang, Zotov and Piorko survey of alchemical ciphers was not opened for any item.

## What is left

- LJS, most promising not paged: 236, 165, 220, 484, 441, 455, 458, 459, 456, 404, 361, 29, and the rest of 448, 403 and 470.
- Penn: Ms. Codex 535, 537, 538 and 545 (Tuscan and nuncio letters about 1690-1723, over 1,000 images each) are the best bet for state
  cipher. Then recipe and magic books: Codex 258, 1252, 698, 385, 678, 1606, 1701, 1702, 1690, 1673, 1676, 1699, 2145, Ms. Coll. 1458.
- Other libraries: Othmer MSS 2, 7, 9; Columbia MS Or 16, 39, 152a; Lehigh Codex 10; Bryn Mawr BV 56; College of Physicians 10a 215;
  BL Sloane 3582, Add. 27141, Or 6307, Or 64, Harley 5680; CAJS 164, 507, 658, 696, 697, 790.
- About 1,400 Penn and 1,600 partner descriptions were not fetched.
- `targets/mellon29` can be reopened with the f. 29r table as a crib; this lane tried only a simple substitution.
