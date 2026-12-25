# Lane mexico3, 23 December 2026

SEDENA historical archive (memoricamexico.gob.mx) and CEHM (www. and visor.cehm.org.mx). Mediateca INAH and Colmex were not contacted.

Result: ready 0 new; held 27; attached 5, all to entries already in the catalogue (1465, 11496, 11495, 11474, 11500).

## Part A
Tiburcio (Durango 1879) and the Revueltas reading (Matamoros 1876): see `../mexico2/verified.json`. Tiburcio stays in `../mexico2/ready.json`, corrected on the scan and not solved: 116 signs are too few for the solver and none of the held keys fits.

## Best finds
- Catalogue 1465, CEHM LXVIII-1.2.75.1 and 2.56.1 (1913): both read here with one key; six numbers have no value (`attach.json`, `gonzalez_1913_transcription.txt`, `homophonic_solver.py`). No second reader has checked them.
- Chihuahua, December 1910 (exp. 481.5/60): Hernández to Vice-President Corral, "Clave 3", and the Navarro column key, both recovered here.
- Army cipher disk messages of 1914-1917 (exps. 481.5/72, 293, 316): Caballero, Obregón on the Scott-Funston conference, Murguía. Catalogue 11496 solved.

## Method
- Army disk: four alphabets of 26 letters on 01-26, 27-52, 53-78, 79-00; the key is the number for A in each band (`disk_solver.py`).
- Reciprocal letter alphabets (Amador, Soriano Bravo).
- Homophonic number keys (1910, 1913): annealing with a Spanish four-letter model, the clear words kept in place, values then corrected by hand. `homophonic_solver.py` is a copy of the script used; it needs the model file and transcriptions beside it, which are not kept here.
- Tried without result: catalogue 11449 (Gavito, 24 groups, disk) and catalogue 11454 (four reciprocal keys).

## Units seen (PDF pages, on contact sheets)
| File | Pages seen |
|---|---|
| 481.5/60 (Chihuahua 1910) | vol. 1 1-378, vol. 2 1-356, vol. 3 1-321, vol. 4 1-385 of 386, vol. 5 1-140 |
| 481.5/72 | vol. 1 1-279, vol. 2 1-245 of 251, vol. 3 1-160; no cipher in vols. 2-3 |
| 481.5/293 | vol. 1 1-293, vol. 2 1-49 |
| 481.5/316 | vol. 1 1-259 |
| 481.5/45, 481.5/55 | whole (81, 55) |
| 481.4/11364 | 1-210 of 217 |
| 481.5/36, 37, 46, 56 | whole (63, 87, 19, 9); no cipher |
| 481.4/9163, 11475 | whole; no cipher |
| 481.4/10397 | 1-35, 211-245 of 442; no cipher |
| 481.4/11647 | 281-420; no cipher |
| 481.4/11650 | 211-245, 281-315; no cipher |
| 481.4/11691, 11692 | 106-140; 36-70; no cipher |
| 481.4/11681, 11697, 11835 | 36-70 of 256, of 130, of 337; no cipher |
| 481.5/177 vol. 1, 269 vol. 1 | 1-35 of 334, of 393; no cipher |
| 481.5/28 | vol. 1 246-280 of 365, vol. 3 1-35 of 178; no cipher |
| 481.5/34 | vol. 1 1-35, 106-140 of 302, vol. 2 1-35 of 83; no cipher |

CEHM: cards 1-100 of 4,678 in fondo LXVIII-1 listed; two items opened there, and DCCLIV.1.4.4, 1.4.5, 1.4.6 and 1.4.15 for keys (1.4.5 was downloaded, not viewed). The fondo is catalogued as the papers of Gen. Manuel W. González and holds Pablo González's messages. Carranza (XXI), Félix Díaz, González Garza and de la Barra were not browsed.

## Routes
- SEDENA: `https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_<id>.pdf`, for example `5_60_1`. robots.txt allows these paths. `5_28_4` gives 404.
- CEHM images: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/<fondo>/<a>/<b>/<c>/<class>.0001.jpg`. robots.txt gives 404 on both hosts. The search form returns HTTP 500 unless all its fields are sent (`f_Orden=id`, `lfor=F`, `lfor=D`, `lcol=A`).
- No 403, 429 or bot check from either host.

## Notes on the rules
- For a short time three local processes may have run at once (limit two).
- One web search returned Colmex snippets; no Colmex page was opened.
- 1914-1919 items: compared with `ww1.json`; one web search limited to ww1ciphers.com found nothing Mexican. The site's deciphered lists were not consulted.

## Left
- CEHM: LXVIII-1 from card 101; Carranza XXI, Félix Díaz DCXXI, González Garza CMXV, de la Barra X-1; Limantour books 3, 4, 6 on; Reyes DLI-1.35 from 17178, DLI-1.39 from 19551. LXVIII-1.8.957.1-2 gave 404 on 13 November 2026 and was not asked for again.
- SEDENA 481.5, not opened: 11, 18, 20, 22, 31, 47, 54, 62, 79, 98 vols. 2-4, 103, 244, 245, 247, 256, 265, 268, 273, 274, 281, 294, 296, 297, 304, 308, 316 vol. 2, 317 vol. 2, 318 vols. 2-3, 321 vol. 2, 327, 335, 337, 338.
- SEDENA 481.4: 1876 neighbours 11342-11414, 11132, 11133; 14609 vols. 25-27, 31-42; 12203 vols. 3-6.
- Tails: 11364 pp. 211-217; 72 vol. 2 pp. 246-251; 60 vol. 4 p. 386.
