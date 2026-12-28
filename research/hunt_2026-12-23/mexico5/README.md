# Lane mexico5, 23-24 December 2026

CEHM-Carso only (www. and visor.cehm.org.mx). INAH/Mediateca and El Colegio de México were not contacted.

Result: ready 0; held 22 groups; attached 2 (catalogue 1445 and 11450); messages 230. Every cipher found reads with a held key, a key recovered here, or a decipherment of the time on the page. The lane also did the second reading of mexico4 (`../mexico4/verified.json`).

## Best finds
- **Date rule of the numbered alphabets (Félix Díaz papers).** In the letters of the Orizaba committee (Juan Sánchez, Aquilino Juárez, Benito Pérez, Pascual Juárez), A. J. Hernández, José Mariscal and Pablo García, A is the day of the month; for days above 25 it is the sum of the two digits (28 March: A = 10). It holds for 16 letters of the Pérez family with those of `targets/perez1923`, 7 Mariscal letters with those of `targets/mariscal1922`, and García's letter of 19 May. No exception was met. It fixes the two Mariscal keys that the target's notes leave as proposed.
- **Catalogue 1445** ("attempted, open") is several systems, not one. The pages seen of every member read, with six keys. Some long runs of 3.307.2 p. 2 and 5.474.2 p. 2 were not worked through. 6.532.1 is a landing plan in Cuba (Matahambre, Arroyo de Mantua); a decipherment of the time, 2.177.1, agrees.
- **Seavell/Liceaga alphabet (A = 04).** About 20 more letters with words written over them confirm the key that `targets/seavell1923` gives as proposed.
- **Catalogue 11450** (`targets/ibarra1922`): 75 = z gives "Asanza" for the last run. A proposal, one word.
- Letter exchange of "J." to Guillermo Rosas, May 1917 and August [1919] (1.115.1, 2.151.1-2): five pairs of letters swapped, glossed in pencil, read.
- Espinosa 1922-24 (numbers with capitals), long interlined Wellington letters, about 95 more Clave E letters, Escudero 1921-23, León, Berber/Anaya 1921-22: see `held.json`.
- Correction of 28 Dec 2026 (Brice Dudout, PR #4621): in the reversed letter alphabet of Escudero the sign A is w, not x (*Westrop*), and x is written 9 (*Felix*, *lux*). `felicista_keys.py`, `attach.py` and `attach.json` still have A = x. See `targets/escudero1923/`.
- XXI.39.4294.1: key copied by Luis Vela, Alice, Texas, 15 May 1915. No message in it was found (`vela_key.py`).

## Units seen
"Image 1" means the first image of each item, checked by OCR and the held keys, and by eye on contact sheets where the page was handwritten or the OCR found little text. Pages 2-4 were opened only for items with cipher or handwriting.

| Unit | Seen |
|---|---|
| XXI and others, consul and agent cards (413 left by mexico4) | 384 cards read, about 80 items opened; no cipher text. 29 cards not fetched (below) |
| DCXXI Félix Díaz, boxes 2-10 (folios 118-1030) | image 1 of every item not already on record, sub-numbers .1 and .2. **Sub-numbers above .2 were not asked for** |
| DCXXI box 1 (folios 1-117) | image 1 of every item not already on record, sub-numbers .1 and .2; second pages of folios 1-99 not opened |
| DCXXI boxes 11-17 | **not looked at**, beyond what earlier lanes recorded |
| LXVIII-1 (Pablo González) and X-1 (de la Barra) | cards that mention a key, cipher or telegram, up to card id about 53,676; about 15 items opened; no new cipher. The rest of the cards were not read |
| "sin sentido" search | about 145 of the cards read; the search also matches "sentido" alone and gave nothing. The rest were left |
| CDLIV Limantour | 37 items opened from cards already listed. **Copybooks 3, 4, 6 on: leaves not turned** |
| XXI, later pages of the long items | **not looked at** |

Limits: on typed pages the machine check looks for number groups only, so a short letter cipher inside typed text on page 1 can have been missed. Faint pencil at sheet size can have been missed, and OCR misreads figures, so a doubtful page was judged by eye.

DCXXI.1.117.1 (17 June) uses bare numbers for two persons (3048, 5851); too short for a record.
LXVIII-1.2.150.1 and 2.157.2-2 mention keys as enclosures that are not on the scan; LXVIII-1.13.1890.1 names a "clave 61".
DLI-1.5.2430 is the known text of catalogue 10745.

## Key material applied (left open by mexico4)
- Scherer 1912 values (`scherer_1912_values.tsv`, `scherer_apply.py`): 3 of 27 code words in 11445, 0 of 13 in 11446, 1 of 8 in 11447. All three stay unread.
- Camacho 1902, 92 values (`camacho_1902_values.tsv`, `camacho_apply.md`): 10823 and 10824 read in good part, 10820 in part, 10825 not. 11423-11438 use the same code; not worked through.
- Solver tests for the two 1876 texts: `short_solver.py`, `short_variants.py`, `short_joint.py`, log in `short_variants_log.txt`.

## Files
`items.py` and `attach.py` hold the data, `build.py` writes the json files. `felicista_keys.py` holds every key used on DCXXI; `group1445.py` prints the readings of `group1445_runs.tsv`. One reader; no second reading was made of this lane.

## Routes and blocks
- Card `https://www.cehm.org.mx/Buscador/FichaBasica/<id>?Tipo=A`; images `https://visor.cehm.org.mx/assets/docx/fondos/jzd/<shelfmark with / for .>/<shelfmark>.0001.jpg`, 404 at the end.
- No 403, 429 or bot check. Connection resets, mostly from www.cehm.org.mx: 29 cards were not fetched and not asked for again: 13474 14642 43811 45843 14660 16988 17354 17862 18221 18250 18961 19234 19346 19530 23678 23932 24494 25578 28435 29352 40145 40162 40174 41751 15236 33103 38554 8023 9005.
- The four cards that gave HTTP 500 (31124, 31128, 31160, 31165) were not asked for again.

## Slips
- Three local processes at once, several times for short moments: the downloader, a waiting or solving job, and a repository search or image step.
- One file (481.4/11632, 18.6 MB) was fetched from memoricamexico.gob.mx for a key comparison in the second reading of mexico4.
- `git grep`, `show` and `log` were run in C:/Users/dbour/cypher, read only. Nothing was changed there.
- Shelfmarks that do not exist were asked for by number (about 630 answers of 404 in all, page ends included).

## 1914-1919 items
No ready record falls in these years, so the ww1ciphers.com step did not apply. The site's deciphered lists were not consulted.
