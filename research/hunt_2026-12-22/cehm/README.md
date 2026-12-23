# Lane cehm, second pass: Centro de Estudios de Historia de México Carso (22 December 2026)

6 records in `ready.json`, one per key, after the second reading (11 before it: five Camacho telegrams joined, one rejected). All seen on the scan with the records before and after them. 40 in `held.json`. Verdicts in `verified.json`, existing entries in `catalogue_corrections.json`.

## Routes
- Search: POST form to `https://www.cehm.org.mx/Buscador/Resultado` (`f_buscar`, `f_Pagina`, `f_NumReg=100`). It looks for the exact string in the card, so two loose words ("Corral clave") return 0.
- Card: `https://www.cehm.org.mx/Buscador/FichaBasica/<id>?Tipo=A`.
- Images: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/<class with / for .>/<class>.0001.jpg`, then 0002 and so on; a 404 is the end.
- One card or image about every 2-3 s, sometimes a card and an image download at the same time. No 403, 429, bot check or login met.
- robots.txt: both hosts answer 404 (checked 21 December).

## Done
- The 1,598 records left from "cifrado", "telegrama cifrado" and "cifrado y traducción": every card opened.
- Limantour "Copiador de telegrama" and "Copiador de cablegrama": every card opened; scans opened where the card shows code words or says cifrado.
- González Garza (CMXV, 150 cards) and Reyes copybooks (DLI-1, 139 cards): triaged again.
- Ramón Corral papers (CXXXII): all 231 cards opened. No cipher; one letter (2.87) mentions a message "en clave" that is not in the file.
- Cuban independence papers (CCXVIII): all 231 cards opened, and the scans of Montenegro's New Orleans letters of 30 May to 9 September 1828.

## Finds
- Reyes: the cipher order to Colonel Merodio copied for Huerta (1901, about 110 groups) and a cipher sentence to the governor of Coahuila (1903).
- Limantour: the only letter cipher in his copybooks (to Ventura Barrera, 1894), a budget telegram for the Frankfurt press (1893),
  a code wire to Bleichröder, Berlin (1895), and five telegrams to Camacho in London in one code (1894-1898).
- Núñez on the San Francisco earthquake (1906) is held: his letter of the same day, CDLIV.2a.1906.2.36, gives the content.

## Corrections for existing entries
- **Catalogue 10776** (CDLIV.2a.1910.18.212, de la Llave, May 1911) is not unread: the typed clear text is the item before it, 18.211.
- **Lead 1451** (CCXVIII.3.179, Montenegro 1828): the cipher is a plain letter table, given in `held.json` under CCXVIII.3.208. It reads the whole fondo.

## Read by this lane
CCXVIII.3.208 (Montenegro to the War Minister, 15 August 1828) has no decipherment on the leaf. The table from his glossed letters reads all of it:
an offer to seize a Spanish mail ship in Havana bay. It is in `held.json` with the reading, under the brief's rule on held keys.

## Key material found (all in `held.json`)
| Code | Item with clear text |
|---|---|
| Díaz-Reyes (targets/diaz1886) | DLI.8.1483.1, Reyes's draft of 11 June 1888 |
| Limantour-Reyes (catalogue 11345) | DLI.29.5696.1, 22 January 1900 |
| Reyes-Martínez | DLI-1.33.16373, worked example; used in DLI.33.6589.1 |
| Camacho, 1898 | CDLIV.1a.1883.12.2937, 2939, 2942 |
| Camacho, 1904 and 1908 | CDLIV.2a.1904.14.95 and 14.96; 2a.1908.16.31 |
| Speyer | CDLIV.2a.1909.9.123; 2a.1910.29.266 and 29.267 |
| Hacienda mixed code, 1910-1911 | CDLIV.2a.1910.21.210 (Núñez); 2a.1910.19.131 and 19.132 (Madero) |
| De la Llave, 1911 | CDLIV.2a.1910.18.209 to 18.214 |
| Justitia, 1912-1914 | CDLIV.2a.1910.11.22, 11.24, 11.25, 11.112, 14.175; word list in 27.92 |
| Carranza, Coahuila 1913 | DCCLIV.1.4.4, 1.4.6, 1.4.15 |

## Unread, but already covered by a group entry
- Catalogue 1460, its splits and the Reyes targets: DLI.2.317.1, 3.416.1, 7.1387.1, 8.1578.1, 12.2225.1, 12.2285.1, 31.6066.1, 34.6727.1, 35.6969.1, 39.7680.2, 39.7712.1.
  A DLI card whose summary gives the message was deciphered at the time. This held for each of the six opened as a test; the others were judged from the card.
- Lead and catalogue 1462 and the CMXV targets: the undeciphered CMXV telegrams. 16.1596.1-8 has a partial pencil decipherment; 15.1493.1 and 15.1500.1 hide only a few short words.
- DLI-1: 1.636, 5.2430, 7.3707, 7.4024, 7.4072, 17.11075, 35.16965, 35.16967, 35.16992, 39.19527.

## Excluded without a held record
- Keys or instructions only: DLI-1.5.2532, 18.11261, 24.14012, 33.16373, 33.16375, 40.19764, 46.21505, 46.21568; CCXVIII.2.100; CDLIV.2a.1906.12.1 (card only).
- DLI-1.10.6420: a letter with masonic signs.
- CDLIV.2a.1901.6.22182-22183 (a list of bond numbers), 2a.1907.10.11 and 2a.1910.30.52 (plain English) are carded as cipher.
- CLXXXVI.5.411 (Cristero report, 1927): plain text with cover names, explained at its foot; lead 1469 is closed for the same reason.
- Montenegro's other cipher letters of 1828 (CCXVIII.2.128 to 3.227) are deciphered between the lines; duplicates are bare.

## Terms run today, with hits
CXXXII 231; CCXVIII 231; CLXXXVI.5 87; Telegrama encriptado 21; ininteligible 7; Genaro Amezcua 3; mensaje está cifrado 2; parcialmente cifrado 1;
texto se encuentra cifrado 1. More than 300 each, first 300 listed: Corral, Ramón; Ramón Corral; Amezcua; Jenaro Amezcua; Emiliano Zapata; Zapata, Emiliano; Fondo VIII.
No hits: Ramón Corral telegrama cifrado; Corral, Amezcua, Zapata and Barrera each with clave or cifrado; clave zapatista; Camacho encriptado; Montenegro cifrado.
The 21 December README has the general terms.

## Not checked
- ww1ciphers.com, and Cryptiana beyond the project's cached copy.
- The 113 code book texts are OCR; a word missing from them is weak evidence.

## Processes
One card download of this lane was stopped by its own process id, after its folder and start time were checked, and restarted. No other process was touched.

## What is left
Nothing is left of the card lists named in the task. Still unopened:
- Amezcua and Zapata papers: only the cards that carry one of the cipher terms were opened. "Amezcua", "Emiliano Zapata" and "Fondo VIII" each give
  more than 300 records, and only the first 300 of each were listed. A cipher letter whose card does not say so would be missed.
- The letters around the 1895-1897 Camacho telegrams, beyond the pages on each side: no search for a clear copy in the London correspondence.
- The scans of the DLI telegrams carded "cifrado y traducción", apart from the six tested.
- The four Montenegro letters of 17-21 May 1828 written at Veracruz (CCXVIII.2.109-2.112): cards only.
