# Chanceries before c. 1410 sweep (31 Dec 2026)

Aim: letters in cipher from European chanceries before about 1410, above all letters that a known key would open.
Work by Claude Code. It continues the vocabulary sweep of the same period, which searched 177 volumes.

## Result

- **No unread cipher text was found.** `candidates.json` is empty.
- **No letter was matched to the Pisan (1325), Navarrese (c. 1394-1406) or Lavinde (1379) keys.** The printed sources reached
  do not mention one. If such letters exist they are in the archives: see `archive_requests.md`.
- Four keys or sign lists turned up that the repository did not hold or only named in passing (next section).
- The oldest texts in cipher found in print, three versions of a Milanese letter of June 1397, are explained by the
  chronicler who copied them.

## Keys found in print

| Date | What | Where | State |
|---|---|---|---|
| 17 June [1397] | Three cipher alphabets of the Duke of Milan's captains. Sercambi copies a letter from Pisa in each, with the alphabet and, for the first, the plain text ("Copiam propriam cuiusdam particule cuiusdam lictere que dirigebatur de Florentia Ianuam ...") | Giovanni Sercambi, *Le croniche*, ed. Bongi, I (1892), ch. 461, pp. 408-410; archive.org `lechronichedigi01sercgoog` | Key and solution printed. Only the OCR was read: the signs are garbled there and the page image was blocked. Vowels have three signs, then two, then one. Known to amateur writers on the Voynich manuscript; named in `research/oldest/scan_2026-09-23/france_england_mss.md` |
| placed at 1355 by Voigt | Sign list of the Teutonic Order: "a point with a stroke upwards" for Courland and Livonia, another for the Russians and other heathen | J. Voigt, *Geschichte Preussens* V, p. 111 note 3, from the manuscript book "Rigische Handlung", p. 113 | Two signs quoted, "z. B.", so the book has more. Voigt calls it a "Chifferschrift" for letters about war. The book was compiled later than 1355 and its date was not checked |
| 1426-28 | Key of Palla Strozzi's embassy to Savoy, for Florence | Florence, Carte Strozziane CXXI, f. 97 ff.; *Giornale storico degli archivi toscani* VII (1863), Savoy documents no. 91 or 92 | Not printed: "segue la chiave per le lettere scritte in cifra" |
| March 1431 | Cipher of Palla Strozzi with the Ten of War | Carte Strozziane CXXV, f. 49; same article, 19 March 1431 | Not printed |

The two Strozzi keys are later than this sweep's period. They could open letters of the same embassies (the article cites Carte
Strozziane CXXV f. 31 and Signori, Responsive originali VIII f. 130, 23 April 1431, without saying that they are in cipher).

## Key by key

| Key | Looked in | Letter found? |
|---|---|---|
| Pisa - Malaspina, 1325 (ACA, CRD Jaime II 10044; Finke II no. 606) | Finke, two volumes of the *Archivio storico sardo*, Rubió i Lluch, web | No. L. D'Arienzo, "Un cifrario segreto pisano nella Sardegna del Trecento" (*Archivio storico sardo* 44, 2005, 443-478), is the study to read; blocked |
| Navarre, c. 1394-1406 (AGN, Papeles sueltos leg. 178 carp. 3 f. 87r) | Yanguas's *Diccionario*, Secousse, web | No. Castro's *Catálogo de Comptos* is not on archive.org |
| Lavinde, 1379 (Vatican, Collect. 393 ff. 166-181; Meister 1906 pp. 171 ff.) | Meister, Valois and Baluze (earlier sweep), Jarry, Romano's *Niccolò Spinelli*, Martène and Durand, web | No. Meister names no letter written with these 28 keys |
| Benedict XIII, 1399-1416 (Barcelona cathedral) | repository | Already read: Puig 1920, `targets/benedict1399/` and its sister folders |
| Viterbo 1326; Petrus de Gratia 1363-64 | Meister | Key only; and text already read by Meister |
| Teutonic Order, first letter in cipher 1384 | Voigt V-VI, *Scriptores rerum Prussicarum*, *Hanserecesse* | Not printed there (the *Hanserecesse* volumes we got are mostly later than 1410). S. Jóźwiak dates it; no shelfmark reached |
| Lucca, Guinigi 1404-06 | earlier sweep | Printed deciphered (Fumi and Lazzareschi 1925) |
| Este, 30 June 1395 (Modena, register f. 159v) | Meister 1902 | Three short places, not printed: request |
| Mantua, Carrara, Visconti before 1410 | Osio I-III, Sercambi, *Archivio veneto*, *Archivio storico lombardo* | Osio's cipher notes begin in the 1420s and were already in the repository |
| France, England, Charles of Navarre 1378 | Secousse, Froissart VIII, IX, XI, XVI, Henry IV's *Royal and Historical Letters* | No cipher. The word list of 1378 is known |

## Routes and terms

- Archive.org: 55 title searches (`scripts/queries.txt`) gave 166 volumes not searched before. The 95 most useful were taken, and
  five more. **84 had text (138 million characters); 16 had none.** List with hit counts: `volumes.tsv`.
- Terms: cifra, zifra, cyfr-, xifra, chiffre, Ziffer, cipher, cypher, Geheimschrift, cryptogra-, alphabetum, secret or hidden letters
  and signs, conventional names (the full pattern is in `scripts/collect.py`). 620 hits, among them cifra 162, cifre 104, chiffre 21.
  Nearly all are numbers, dates and unrelated words (sfera, sfrenata). The hits with a cipher sense were read in context.
- German books in black letter have a long s that the first pattern misses. A second pass (`scripts/fraktur.py`) covered the
  German, Hanseatic, papal and French volumes; it found the Voigt passage and nothing else.
- A volume with no hit is not proof: OCR of these books is poor.

## Excluded

- Osio II (1428) and III (1447): short passages left in cipher by the editor. After 1410 and already in
  `research/oldest/scan_2026-09-23/`.
- *Archivio storico sardo* and the Neapolitan and Tuscan journals: ciphers of the 16th to 18th centuries.
- Secousse: "chiffre" in the trial of 1378 means the sign "&c."

## Blocked

- Bock, "Die Geheimschrift in der Kanzlei Johanns XXII." (*Römische Quartalschrift* 42, 1934): `roemischequartalschrift.digitheo.de`
  dropped the connection four times. **The John XXII question stays open.**
- Not allowed by our network: `deputazionestoriapatriasardegna.it`, `publicacions.iec.cat`, `web.unica.it`, `pdf.core.ac.uk`,
  `culturanavarra.es`, `www.spaetmittelalter.uni-hamburg.de` (Hamburg register of Teutonic Order letters), `voynich.ninja`.
- Closed with 403: Gallica, `iiif.archive.org`, Persée. PARES was not tried, as instructed.
- No text on archive.org: five volumes of *Archivio veneto*, six of the *Bibliothèque de l'École des chartes*, three of the
  *Mittheilungen* of the Vienna institute, one of *Archivio storico lombardo*, one of *Giornale ligustico*.

## What is left

- From here: the 66 volumes in the search result that were not taken (duplicates and general histories mostly).
- From a machine with an open network: Bock 1934, D'Arienzo 2005, Serrano Larráyoz 1998, and the page image of Sercambi I,
  pp. 408-410, to copy the three alphabets and check the second and third letters against the first.
- By request: `archive_requests.md`.
