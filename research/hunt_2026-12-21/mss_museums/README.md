# Lane mss_museums: library manuscripts, museums, auction catalogues (21 Dec 2026)

`ready.json` has 24 records: 15 seen on a scan, 9 not online. `held.json` has 48 rows with reasons; some rows group several shelfmarks.
Twenty records come from the Handschriftenportal (HSP), so the lane is mostly German libraries; four come from museum-digital.
The auction part of the scope gave nothing.

## Routes that worked

- HSP search: `https://handschriftenportal.de/api/hspobjects/search?q=<term>&rows=50&start=N` (JSON); descriptions in TEI at `/api/tei/<HSP id>`.
- Kassel ORKA: IIIF manifest at `https://orka.bibliothek.uni-kassel.de/viewer/api/v1/records/<id>/manifest/`.
- Wolfenbüttel: `https://diglib.hab.de/mss/<shelfmark>/start.htm?image=NNNNN` works by curl.
- Mainz Charterhouse manuscripts are at Heidelberg: `https://digi.ub.uni-heidelberg.de/diglit/mzstb_hs_i_<number>`.
- Bodleian medieval catalogue: the public GitHub TEI (11,132 files), searched by keyword.
- Schoenberg Database and Digital Scriptorium: keyword search.

- museum-digital: `https://<instance>.museum-digital.de/json/objects?s=<term>&startwert=N` and `/json/object/<id>` (`global` is on `.org`); images under `/data/<subset>/<folder>/<file>`.
- Glasgow: `https://frontdoor.spa.gla.ac.uk/gdc/search/advanced?advancedText=<term>`. Rijksmuseum: `https://data.rijksmuseum.nl/search/collection`. Ader: `https://www.ader-paris.fr/search?q=<term>`.

## Terms and hits

- HSP: Geheimschrift 213, Geheimschriften 213, Geheimalphabet 17, Chiffre 59, chiffriert 7, verschlüsselt 28, Kryptogramm 11, kryptographisch 8,
  Kryptographie 8, cryptographisch 1, kryptisch 3, Geheimzeichen 3, Geheimtext 5, Geheimsprache 1, Zifferschrift 1, Zahlenschrift 1, Chiffreschrift 1,
  "in Ziffern" 14, "unbekannte Schrift" 1, unentziffert 1, unentzifferbar 2, "nicht entziffert" 6, "nicht entzifferbar" 12, "nicht zu entziffern" 24,
  "nicht aufgelöst" 5, Phantasiealphabet 1, Buchstabenvertauschung 2, "Alphabetum Kaldeorum" 3, Hildegard's litterae ignotae 1, cipher 4, cryptogram 1.
  No hits: Ziffernschrift, "unbekannte Zeichen", "unverständliche Zeichen", Zeichenschrift, Phantasieschrift, Phantasiebuchstaben, "fremde Schriftzeichen",
  "unbekanntes Alphabet", "unbekannte Schriftzeichen", encrypted, "secret script", "scrittura segreta".
- Digital Scriptorium: cipher 3, cypher 2, secret script 6, in code 32, cryptic 3, secret alphabet 3, cryptography 2, cifra 1, undeciphered 3, cryptographic 0.
- Schoenberg Database: cipher 90, cypher 27, cifra 13, "en chiffres" 11, cryptographic 10, cryptography 9, steganographia 6, "unknown script" 6, undeciphered 5,
  cryptogram 4, zifra 4, "secret writing" 3, cryptic 3, "in cifra" 2, Geheimschrift 1; none for "secret alphabet", "écriture secrète", "secret characters".
  Hits not read: "in code" 103, chiffre 298, "secret script" 64, coded 3,103.
- V&A: "in cipher" 433, "in code" 1,543, "cypher letter" 98, undeciphered 16, cryptogram 10, "cryptic inscription" 8, "secret code" 5, "coded message" 4. The hits looked at were monograms, toys and textiles.
- museum-digital: Geheimschrift 34 in `sachsen`, 43 in `global`, 1 in `st`; also verschlüsselt, Kassiber, Chiffre, Kryptogramm, Geheimzeichen, "unbekannte Schrift".
  Seventeen portals asked for 14 terms each; most answer 404 where a term seems to have no hits (assumed, not verified). `goslar` failed on its certificate and was not swept.
- Glasgow: cipher 4, cypher 53, "in code" 313, "secret writing" 2, undeciphered 8, cryptic 48, coded 19. Titles and summaries only.
- Polona: szyfrem 151, szyfrowany 18, szyfr 140, kryptogram 19, nieodczytane 323, kryptografia 39, grypsy 19. Mostly print.
- Rijksmuseum: geheimschrift 6, cijferschrift 1, code 49. Smithsonian: "in cipher" 4, "coded message" 175, undeciphered 2, then 429.
- National Maritime Museum: cipher 40, cypher 378, coded 319, "in code" 362, "secret writing" 3. The cipher letters seen there are already catalogue entries or leads.
- Ader: "lettre chiffrée" 442, "en partie chiffrée" 100, "non déchiffré" 96, "manuscrit chiffré" 12, "écriture chiffrée" 10, cryptogramme 2.
- Auction and museum items: five web searches. Sotheby's Louis XIV lot is catalogue 7052 already; the Christie's Cornwallis and Spink Digby items have a key or plaintext.

## Best finds

0. Burg Lichtenberg 1984-1195: six cards to the musician Hermann Rech, 1913-1916, one cipher with word division. The largest body of text in the lane.
1. Wolfenbüttel 252.2 Extrav.: Ritthaler's drafts to Duke Rudolf August, 1681-82. F. 163v has its Latin between the lines, so there is a crib.
2. Kassel 4° Ms. chem. 60[9,2 f. 46r: about 20 lines, long enough for a direct attack.
3. Kassel 4° Ms. chem. 60[8,1 and 60[8,2: Bülbeck's recipes, cipher words in clear German sentences.
4. Wolfenbüttel 22 Noviss. 8° p. 438: cipher in the 1592 notebook of the boy who became Gustavus Selenus.
5. Wolfenbüttel 236.10 Extrav. f. 55r: Rudolf August's cipher slip of 1683.

## Weak points

- Sign and letter counts in the records are estimates by eye. Nothing was transcribed in full and no key was tested.
- Live DECODE was not queried; the full stored dump (10,106 rows) was searched for all 24 records. Tomokiyo and Lasry were checked in cached copies.
- The 9 "not online" records rest on catalogue wording. Trier 1024/1936, Cgm 4667, Marburg 101 and Dresden C.438 were moved to `held.json`:
  the first three were read at least in part by their cataloguers, and C.438 may be shorthand.
- The three Dresden police-board records are small: two have the key beside the letter (application only) and the 1932 cryptogram has about 20 signs.
  The smuggler's letter is undated; its `year` of 1920 is a placeholder and the record says so.
- The Rech diaries were opened only at their first pages.
- Ff. 114v, 115v, 212r (60[8,1) and 117v, 118r (60[8,2) were not opened.

## Seen or checked and left out

- Readable or solved: Marburg Ms. 22 f. 106v (vowel cipher), Cgm 734, Darmstadt Hs 491, Kassel chem. 72 f. 236v, Trier 553/818, SBB Ms. lat. qu. 157.
- Not cipher: Frankfurt Ms. var. oct. 4 f. 254r (Hungarian), Frankfurt Ms. germ. oct. 23 f. 95r (recipe signs), Clm 14698 f. 307r (an alphabet).
- Also left out on the description: Clm 28178, Würzburg M.ch.q.387, Leipzig 4° B 6023, Cgm 5388, Augsburg 2 Cod 200, Hamburg slav. 10.
- Already held: Kassel iurid. 46-49 (target rusdorff1625), Newberry Case MS 13, Columbia MS Or 34.

- Solved or read: Bouillé to Fersen, 21 April 1791 (Ader lot 671); Pontchartrain 1697 and Talleyrand 1800 (Ader); "Novelgilio Venale" 1754 (Christie's);
  the Polotsk postcard; Dresden boards 075-08, 14-9, 14-16, 14-18, 14-22 to 14-25, 14-40 and others that print their solution; Speyer HM_0_09242.
- Not cipher: Speyer HM_0_09238 (1915), an excerpt in Occitan that the camp censor could not read.

## robots.txt

Daniel decided that it does not stop this sweep. Hosts that disallow the paths used: sdbm.library.upenn.edu, archiv.ub.uni-marburg.de (one search),
dhb.thulb.uni-jena.de (one request, 406), collections.vam.ac.uk and collectionguides.universiteitleiden.nl (both name Claude agents).
No ready record depends on them. Heidelberg's file was not checked. The hosts swept after his decision were not tested.

## Blocks

- 403: SLUB images, Gallica manifests, DDB, Science Museum Group, Museums Victoria, IWM, Royal Collection, and one Heidelberg image (Mainz Hs I 310).
- 429: Berlin SBB content server. A second request was sent there later by mistake and also got 429. After the Heidelberg 403 one more request
  went to that host in the same script (Hs I 229, which worked). Neither host was asked again.
- Bot check: handrit.is, medieval.bodleian.ox.ac.uk. API or script page only: Te Papa, DigitaltMuseum, christies.com, handschriftencensus, manuscripta.se.
- Second round, 403: Leiden collection guides, digi.vatlib.it, Osenat, Bonhams, Swann, Aguttes, Heritage, RR Auction, Spink, Ketterer, Maggs, De Maigret, Piasa, Millon,
  Tajan, Beaussant-Lefèvre, PBA, veryimportantlot, Drouot images, postalmuseum.org, policemuseum.org.uk, crimemuseum.org. 429: Smithsonian, Lyon & Turnbull.
- Second round, bot check: Uppsala (Alvin), Kraków (JBC), Dominic Winter, Chiswick. No usable route: Trinity Cambridge, Copenhagen, Manuscriptorium, Portugal (BNP), Embassy of the Free Mind, Sotheby's.
- No connection: e-codices, Leipzig IIIF. 404: lotsearch.

## Left to do

- Not swept, blocked or without a script route: Trinity (James), Leiden, Embassy of the Free Mind, Uppsala, Copenhagen, Kraków, Manuscriptorium, Vatican, Portugal,
  most auction houses, and the London postal and police museums. Morgan was not tried.
- Glasgow full descriptions (Hunter 474, Ferguson 150, Gen 1483/119); Polona Rps 6537 I; the van den Berg drawings at the Rijksmuseum, whose key is held.
- Rech's diaries: page through all 173 images for a key and the card of 8 December 1913.
- Not checked: the NSA museum's six postcards of about 1880, and the postcards in Newton (Iowa) and at the Vittoriano.
- In Chrome: IWM, Science Museum Group, Royal Collection, SLUB (C.438, F.42), Gallica (Latin 12971).
- Mainz Hs I 310 f. 1r and Hs I 410 f. 186v; Barocci 27 ff. 58r and 85r.
