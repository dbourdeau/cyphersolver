# Chanceries before c. 1410 sweep (31 Dec 2026)

Aim: letters in cipher from European chanceries before about 1410, above all letters that a known key would open.
Work by Claude Code. It continues the vocabulary sweep of the same period, which searched 177 volumes.

## Result

- **No unread cipher text was found.** `candidates.json` is empty.
- **No letter was matched to the Pisan (1325), Navarrese (c. 1394-1406) or Lavinde (1379) keys.** The printed sources reached
  do not mention one. If such letters exist they are in the archives: see `archive_requests.md`.
- Four keys or sign lists turned up that the repository did not hold or only named in passing (next section and
  `key_leads.json`).
- The oldest texts in cipher found in print, three versions of a Milanese letter of June 1397, are explained by the
  chronicler who copied them.

## Keys found in print

| Date | What | Where | State |
|---|---|---|---|
| 17 June [1397] | Three cipher alphabets of the Duke of Milan's captains. Sercambi copies a letter from Pisa in each, with the alphabet and, for the first, the plain text ("Copiam propriam cuiusdam particule cuiusdam lictere que dirigebatur de Florentia Ianuam ...") | Giovanni Sercambi, *Le croniche*, ed. Bongi, I (1892), ch. 461, pp. 408-410; archive.org `lechronichedigi01sercgoog` | Key and solution printed. The pages were seen on 31 Dec 2026. Vowels have three signs, then two, then one. The second letter was read through here with its alphabet and has the same text as the first; of the third only the first word was checked ("copiam"). Known to amateur writers on the Voynich manuscript; named in `research/oldest/scan_2026-09-23/france_england_mss.md` |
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

- Archive.org: 55 title searches (`scripts/queries.txt`) gave 166 volumes not searched before. **All 166 were tried: 131
  had text (199 million characters), 35 had none.** List with hit counts: `volumes.tsv`.
- The last 66 were run in a second round. Many are further copies of works already searched (Davidsohn, Yanguas, Verci, the *Négociations
  avec la Toscane*, Theiner, the *Chronique de la Pucelle*, the *Vatikanische Akten*). They were run too, since another copy has other
  OCR errors. They gave no cipher before 1410.
- Terms: cifra, zifra, cyfr-, xifra, chiffre, Ziffer, cipher, cypher, Geheimschrift, cryptogra-, alphabetum, secret or hidden letters
  and signs, conventional names (the full pattern is in `scripts/collect.py`). 885 hits. Nearly all are numbers, dates and unrelated words (sfera, sfrenata). The hits with a cipher sense were read in context.
- German books in black letter have a long s that the first pattern misses. A second pass (`scripts/fraktur.py`) covered the
  German, Hanseatic, papal and French volumes of both rounds; it found the Voigt passage and nothing else.
- A volume with no hit is not proof: OCR of these books is poor.

## Excluded

- Osio II (1428) and III (1447): short passages left in cipher by the editor. After 1410 and already in
  `research/oldest/scan_2026-09-23/`.
- *Archivio storico sardo* and the Neapolitan and Tuscan journals: ciphers of the 16th to 18th centuries.
- *Négociations diplomatiques de la France avec la Toscane*: despatches in cipher of 1493-94, printed deciphered. Two notes say "chiffre
  non déchiffré": the instructions and letters of 1514 (vol. II, just before p. 656) and a sign for a person about the 1590s (vol. V, p. 175).
  Too late for this sweep; vol. V, pp. 173-176, is already in `catalogue.json`. The 1514 place was not followed up.
- Secousse: "chiffre" in the trial of 1378 means the sign "&c."

## Blocked

- Bock, "Die Geheimschrift in der Kanzlei Johanns XXII." (*Römische Quartalschrift* 42, 1934): `roemischequartalschrift.digitheo.de`
  dropped the connection again on two more tries ten minutes apart. No other copy was reached. **The John XXII question stays open.**
- Not allowed by our network: `deputazionestoriapatriasardegna.it`, `publicacions.iec.cat`, `web.unica.it`, `pdf.core.ac.uk`,
  `culturanavarra.es`, `www.spaetmittelalter.uni-hamburg.de` (Hamburg register of Teutonic Order letters), `voynich.ninja`.
- Closed with 403: Gallica, `iiif.archive.org`, Persée. PARES was not tried, as instructed.
- No text on archive.org, first round: five volumes of *Archivio veneto*, six of the *Bibliothèque de l'École des chartes*, three of the
  *Mittheilungen* of the Vienna institute, one of *Archivio storico lombardo*, one of *Giornale ligustico*.

## What is left

- From here: nothing. The 19 volumes without text in the second round are mostly further copies or off the subject. Two are not:
  *Boletín de la Real Academia de la Historia* 29 and a third copy of the *Scriptores rerum Prussicarum*.
- From a machine with an open network: Bock 1934, D'Arienzo 2005, Serrano Larráyoz 1998. (Sercambi I, pp. 409-410, has now been seen. Several signs for one vowel in June 1397 is four
  years before the Mantua key of 1401 that Kahn describes; whether someone has already pointed this out was not checked.)
- By request: `archive_requests.md`.
