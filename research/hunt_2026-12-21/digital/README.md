# Lane digital, 21 December 2026

41 records in `ready.json`, all scan-verified; 32 lines in `held.json`. No "not online" records. `pending_route.json` is empty.
30 records come from the army archive (AHSEDENA) on Memórica México, 11 from the Calles archive (El Colegio de México).
Ciphertext lengths are counts by eye unless a record says otherwise.

## Sources that gave records

**Memórica México, AHSEDENA Fondo Operaciones Militares (XI/481).** Not in our ledgers before. Folders paged in full:

| Exp. | Years | Outcome |
|---|---|---|
| 9288, 10846 | 1868-76 | open records left: Escobedo April 1876, Corona 1871-72, Corella 1872, Guerra and García 1871, Ceballos April 1876; the rest read (held) |
| 11282, 11530 | 1876 | Palacios, read (held) |
| 11632 | 1876 | two short open records (Fuero, Cervantes); the 21 others read, wholly or in part, or in print (held) |
| 11826 | 1877-78 | two open orders to Tolentino, 9 July 1877 |
| 9920, 9921, 9925 | 1878-79 | nine records; telegrams with a slip left out |
| 11958, 11960, 11652, 12065 | 1878-80 | nothing open, every telegram has a slip or gloss |
| 11959 | 1879 | one open telegram (Plata, 13 February 1879) |
| 9924 | 1878-79 | two open telegrams (Treviño 11 June, Tolentino 3 June 1879) |
| 7780 | 1860 | deciphered on the page |
| 14710 | 1908 | seven records, Palomas raid |
| 5/316, tomos I and II | 1915 | two records, most deciphered |

**El Colegio de México, Archivo Plutarco Elías Calles.** Intercepted radio traffic of the de la Huerta revolt (0020_0810, 0020_1739) and single telegrams.

## Key tests

- **Narváez 2015** (Historia Mexicana 65/2, 841-886) prints tables for Carrillo and Larrañaga. On the 1869-71 telegrams: Larrañaga six 554 of 562 groups (98.6%), Carrillo four 514 of 528 (97%), Cuervo four 556 of 569 (98%), Escobedo 11 January 1870 314 of 317 (99%). All held.
- Neither table fits Paz 1869, Corona 6 July 1871, Rocha 1871 or Neri 1871. These were read here from their clear words or by a substitution search (Neri mostly), and are held. Guerra and García 1871 stay open.
- His two-letter table reads only the end of Escobedo's telegram of April 1876; the rest makes no sense, as the minister said. It stays open.
- Exp. 11632: a substitution search read Palacios (the three telegrams listed as open before are in the same key), Ramírez, Tolentino, Hernández and Benítes with Dávila; Cervantes of 1 September in large part, Ortega in part. No published reading was found, so they could be target write-ups. The Ramírez telegram of 30 April 1876 was put in this group by its values, not run.
- A cipher worksheet in the Obregón file (0020_4972) shows five alphabets used in turn. It does not read Enríquez, Gámez, Vázquez or Villegas no. 244.
- The two cut-short Colmex PDFs were fetched again. The missing pages of 0020_0810 (66-78) hold no cipher and no decipherment, so its records stand.

## Routes and blocks

- Memórica: POST `q`, `size=120`, `page` to `/es/memorica/Busqueda_avanzada`; record page `/swb/memorica/Cedula?oId=<id>`; the PDF address is in the record page. Plain curl, one request every 2-3 s.
- Colmex: record `/concern/archival_documents/<id>`, PDF `/downloads/<member id>`. No 403 or 429 on these paths.
- Hosts whose robots.txt disallows paths used: repositorio.colmex.mx (`/catalog`; it also bars ClaudeBot, anthropic-ai and Claude-Web from the whole site), Wikimedia Commons (`/w/`). Kept by Daniel's decision.
- Refused: historiamexicana.colmex.mx (403), DOAJ (403), Commons API (429). Not retried. SciELO has the Narváez article.
- UNAM edition of the Díaz archive: `historicas.unam.mx/publicaciones/publicadigital/libros/archivo/tNN/` (sections) and ru.historicas.unam.mx (whole volumes). archive.org has none under the title. Text searched: vols. 11, 12, parts of 25, 29 and 30. None of our telegrams was found.

## Search terms (hits)

Memórica: telegrama cifrado 608 (598 read), en clave 77, mensaje cifrado 114, telegrama en clave 83, en cifra 115, criptografía 2, descifrar 97.

Colmex: telegrama cifrado 18; cifrado 21; cifrada 3; cifrados 21; cifradas 3; clave 88; claves 88; en clave 80; mensaje en clave 779; telegramas en clave 2,107 (first 600 read); cifra 52; criptografía 0; mensaje cifrado 11; indescifrable 1; indescifrables 1; descifrar 8; descifrado 10; Cifras y claves 115; código telegráfico 0; en código 558; codificado 1; mensaje secreto 2; lenguaje convenido 0; ininteligible 0; transcripción de telegrama en clave 60; clave telegráfica 9; discos clave 3; Palermo clave 1; cable cifrado 1; cables cifrados 1; traducción telegrama cifrado 40; números clave 3; Hegewisch 3; Pineda radio 3; mensajes interceptados 8; telegramas interceptados 23; radio rebeldes 5; radiogramas 7; interceptado 27; interceptados 27; Álvarez del Castillo 963 (first 600 read); delahuertistas telegramas 149; rebeldes mensajes 82; Manero 24.

Memórica, second round: telegramas cifrados, en cifra, en clave, claves secretas, clave telegráfica, cifrados sublevados, Secretaría de Guerra telegramas cifra. Hit counts were not noted; they led to exp. 9924, 11632 and 7780.

## Looked at and left out

- Colmex ht24wp44m (0020_3430) is `targets/tepic1924`; pv63g413r is already in the catalogue.
- Colmex 0020_3406, 0020_3039, 0020_3976 and 0020_6121 carry decipherments; 0020_2340 is a railway service code.
- 25 French Legation "Télégramme chiffré" records on Memórica (1913-16): the image is a register slip only, no ciphertext.
- AHSEDENA exp. 7621 (1860): key and decipherments filed.
- Wikimedia Commons: six cipher categories read, nothing new. The API then returned HTTP 429, so it was stopped.
- Europeana, Internet Archive, Kalliope, JACAR, NDL, Korean and Taiwanese databases, Wellcome, CUDL, Digital Scriptorium, Bodleian and Trove were covered by earlier sweeps and not repeated here.

## Weak points

- Twelve or so of the older AHSEDENA records group several telegrams of one sender, and the use of one key is judged by eye. The new ones are one per message.
- Several 1876-79 records in two-digit groups look like simple substitutions and may fall as fast as exp. 11632 did. They were not run.
- The Díaz edition was searched only in the parts named above; its text layer is poor.
- DECODE, Tomokiyo and Lasry were checked in local copies only.
- Several signatures and days are hard to read; the records say which.

## Left to do (not opened)

- Colmex key files 0020_1061 to 0020_1067: downloaded on 21 December, not opened. They are the first thing to compare with the 1920-24 records.
- Colmex, downloaded, not opened: xp68km48v (0020_1738, de la Huerta), cr56n485n (0020_3064), sj139601g (0020_4977), cn69m867p (0020_4978), 4j03d189b, 5999n586v, q811kn95x, nc580q09v.
- Colmex, not downloaded: ft848v664 (0020_2292), 0r9677440 (0020_2345), 1c18dj29b, h415pc81h, cv43p013f, 9z903256z, xs55mf44k, 4f16c521n, hq37vq84x, 3f4627664, 5h73pz270, FCE 0009_2_2.13_1110 (927 pp.). 0020_5048 and 0020_5508 had a text scan only.
- Memórica: Madero papers of the Biblioteca Nacional marked as cipher (Carranza to Rubén Durán, 10 February 1913; Robles Domínguez, 6 July 1911); Foreign Ministry files of the Paris legation, 1936-50.
- Mediateca INAH was not searched.
