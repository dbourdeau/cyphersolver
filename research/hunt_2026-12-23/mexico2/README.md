# mexico2: SEDENA, CEHM, Mediateca INAH (second lane), 23 December 2026

Second reading of lane `mexico`: see `../mexico/verified.json`. Own finds are in this folder.

## Result

One record is ready: Tiburcio, Durango, 28 October 1879. The other finds of this lane are in `held.json`, because the
lane read them or because the reading is on the page. Those marked "Read 23 Dec 2026" are candidates for targets. They have
had one reader only.

Almost everything comes from one file: the private correspondence of General Mariano Escobedo, SEDENA exp. XI/481.4/14609,
42 volumes. Keys found in it:

| Key | Where | State |
|---|---|---|
| 3rd Division, 1868-69 | pages in held.json | read, held |
| Cabañas 1869 | vols. 3 and 4 | read, held |
| Monroy, 7 October 1869 | vol. 3 | read, held |
| P. M. Hernández 1871 | vols. 10 and 11 | read in part, held |
| Zenea, 12 June 1871 | vol. 7 pp. 283-286 | read, held |
| Revueltas, Matamoros, 22 November 1876 | vol. 14 pp. 190-193 | read, held |
| "Cifra Palacios" 1879-80 (Peredilla, Monroy) | vols. 19-21 | read apart from two passages, held |
| Tiburcio 1879 | vol. 19 p. 94 | open, ready |
| Shift alphabet, Matehuala, 20 November 1871 | vol. 11 p. 237 | key only, held |

An earlier draft had the Peredilla letter as an open record with other values. That was wrong and it is withdrawn.

## Ranges seen

SEDENA files seen whole, no cipher (pages): 11645 (27), 11646 (381), 11664 (195), 11680 (71), 11775 vols. 1-2 (7, 4),
11974 (15), 12203 vol. 2 (259), 13153 vol. 1 (11), 13154 (24), 14736 (7), 14737 (32), 14739 (207), 14740 (60), 14744 (10),
14745 (5), 14752 (9), 14753 (25), 14754 (80), 9214 (53), 9217 (14).
Exp. 14609, no cipher: vols. 5, 6, 8, 9, 12, 13, 15-18, 22-24, 28, 29, 30. Vol. 16 speaks of writing "en clave"
(pp. 248, 256, 325) but holds none.

Whole, with cipher: 9922 (80), 9923 (34, already known), 11665 (183), 14609 vols. 1-4, 7, 10, 11, 14, 19-21.

In part: 11647 (pp. 1-298 of 432), 11650 (1-221 of 317), 11691 (1-37 and 74-109 of 194), 11692 (1-36 of 341),
11697 (1-36 of 130), 11681, 11695 and 11698 (1-36 each), 11835 (1-37), 12203 vols. 3-6 (pp. 1-36 and 145-180 of each),
14609 vol. 31 (pp. 1-38 and 76-112 of 204), and only the first 36 pages or so of vols. 25, 26 and 33. From vol. 24 on, what was seen is
family and estate letters, so these volumes are a poor prospect.

Not opened: 14609 vols. 27, 32, 34-42.

CEHM: Limantour, Ministro I/1, Libro 2, items 1-199 (July and August 1893): no cipher. Some items are only a
"documento faltante" card. Reyes DLI-1.35, items 17031-17177 (April and May 1901): only the known cipher of 17086 (catalogue 11952), which was plain to
see on the contact sheets and so serves as a check on the method. Some press copies are too faint to read at that size (17047, 17061, 17120, 17157 and others) and could hide a short passage.

INAH: one page of results for "telegrama cifrado" (125 results), nothing in cipher. See below.

**How pages were looked at.** By eye, on contact sheets of up to 36 pages. For tall pages the sheets of exp. 14609 leave out the top
fifth of the page and sometimes the foot. A word or two of cipher there would have been missed. "No cipher" means none seen in this way.

## Routes

- SEDENA PDFs: `https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_<file>[_<vol>].pdf`, by curl.
- CEHM: item images by curl, about 8 s an item. `research/sweep_2026-12-20_cehm_letterbooks/log.md` has the pattern.
- robots.txt: memoricamexico.gob.mx allows these paths and names no AI crawler; www.cehm.org.mx and visor.cehm.org.mx have none (404);
  mediateca.inah.gob.mx redirects to repositorio.inah.gob.mx, which has the Drupal default (disallows /search/, /admin/, /user/) and names no AI crawler.
- **INAH answered 429 to the third search.** The host was closed after that. Its "clave telegráfica" (1,679 results) was not reviewed.
- The Colmex repository was not contacted.

## Breaches

- INAH: the loop sent a fourth search after the first 429.
- A `pkill -f nothing_here` was typed; nothing was seen to match it.
- `Stop-Process` was given the id of a job of this lane that had already ended.
- For short times about three local processes ran, not two.

## Checks not made

DECODE was not searched for the Escobedo letters. Two web searches found only Narváez 2015; his book of 2019 was not seen.
Tiburcio was compared by eye only with the key of vols. 19-21.

## Left

SEDENA files listed as in part; 14609 vols. 25-27 and 31-42; CEHM Limantour Libros 3, 4, 6 onward; Reyes from 17178 and the other volumes
(DLI-1.39 from 19551); Carranza XXI, Félix Díaz DCXXI, González Garza CMXV, de la Barra X-1, Pablo González LXVIII-1; INAH.
