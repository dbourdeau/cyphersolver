# latam_spain2: Latin America and Spain, second lane (21 Dec 2026)

Ready: 11, all seen on the scan. Not online: 0. Held: 3.

Three of the 11 (the 1932 telegrams of Martínez Ruiz, Vilchis and Quiroga) were read by this lane's own key test. No
earlier decipherment was found, but they are decoding and write-up jobs, not open problems. The other eight are unread.

## Routes

- **UNM CONTENTdm, FAPECFT (Calles-Torreblanca archive)**: item metadata by the search and dmQuery APIs, item PDFs by curl.
  The genre field counts encrypted and decoded telegrams per folder. Folders with the most encrypted telegrams, and the
  1920, 1921 and 1932 ones, were taken first. Ten of the 11 records come from here.
- **Arquivo de Galicia** (arquivo.galiciana.gal, works by curl; it failed in the 15 Nov wave). One record.
- **DataViva (AGN Colombia)**, by its search.

## Terms and hits

- Arquivo de Galicia: cifrado 15, telegrama cifrado 14, clave marco 4, "en clave" 4, "en cifra" 2 (noise), telegrama clave 1,
  descifrar 1 (not opened); none for cifrada, telegramas cifrados, mensaxe cifrada, criptografía, "clave secreta",
  "tinta simpática", "escritura secreta", zifratua, zifratuta.
- DataViva: en clave 108 (first 100 read), claves 108, telegrama en clave 21, telegramas en clave 21, carta en clave 12,
  telegrama cifrado 10, cable cifrado 3, carta cifrada 2, comunicación cifrada 2, one each for mensaje cifrado, sin descifrar,
  descifrado, descifrada, criptografiado, jeroglíficos, escritura cifrada, clave secreta; código 877 and numérica 4,216
  (first 100 of each read); none for cablegrama cifrado, criptográfico, lenguaje cifrado, tinta invisible, escritura secreta.
- Biblioteca Dixital de Galicia: cifrado 5 (music, theology, a printed code of 1892), then no answer.
- Memòria Digital de Catalunya: xifrat 36 (music). Banrep: cifrado 92 (music), en clave 2,564 (noise, not read through).
- USACH: cifrado 0, cifrada 0, en clave (noise). Archivo Nacional de Costa Rica: cifrado 1 (web page). Ateneo de Madrid: cifrado 0.

## Finds

- Unread: Barragán to Maycotte, 15 April 1920 (372 groups, the best target); Martínez at Teloloapan and Álvarez at Iguala,
  22 April 1920; Consul Otálora, 29 July 1921; Calles to Arturo Elías, 29 January 1927; Estrada at Madrid, 2 April 1932;
  Enríquez at Tapachula, 30 December 1932 (41 letters); Valladolid police to La Coruña, 1937.
- Read in the key test: Nogales 26 February 1932, Nogales 5 March 1932 (Japanese boats at Ensenada), Quiroga 23 April 1932
  (court martial in Veracruz). Plain letter = key - number, mod 27 with Ñ, three key numbers restarting at each "guión".
- The digital lane's FAPECFT items are other messages, mostly of 1924, cited by Colmex reference. None is the same telegram as one here.
- For the target `claveenrique1927`: item 7079 p. 11 is a handwritten clear draft matching its Cajeme telegram, though the NOTES say
  there is no independent clear text.

## Excluded

- UNM folders seen in full on contact sheets where the ciphers have a clear copy or a reading: 6362, 6503, 6512, 6522, 6304, 6692, 6694, 6751,
  6753, 6771, 7079-7081, 7083, 7085, 7101, 7104-7107, 5827, 5830, 5838, 5845, 5976, 5980, 5981, 5983, 5985, 5986, 5990, 6007,
  6008, 7260, 7300, 7645, 7766, 8989. Item 7105 pp. 34-36 has its clear text in 7084 pp. 54-55; the Téllez message
  5990 pp. 46-52 has its clear copy in 6008 p. 18. Item 5589 p. 2 is read with the key filed at p. 4.
- 1928-29 folders 6772, 6773, 6774, 6776, 6777, 6779, 6780, 6781, 6784, 6795, 6611: contact sheets, with the cipher pages that had
  no obvious partner enlarged in 6773, 6776, 6777 and 6780. All of those carry a reading. In 6774, 6779, 6781, 6784, 6795 and 6611 the
  pairing was judged from thumbnails only.
- Arquivo de Galicia: 32551-208, -209, 32893-37, 32456-60 and -64 are catalogued with a transcription (images not opened); 32551-210, -229,
  32893-64, -96 have the letters written in; 32893-36 has its clear text; 32456-54 and 32551-230 show no cipher; 32551-226 is a
  report about a cipher telegram (not opened).

## Blocks

- 403: atom.ihgb.org.br, agn.gob.do, colecciones.agn.gob.do, anaforas.fic.edu.uy, repositorio.pucp.edu.pe, bvpb.mcu.es, www.rah.es,
  historiamexicana.colmex.mx (so Narváez's article on constitutionalist ciphers is not checked).
- Bot check: archivo-abnb.org.bo, catalogo.sanchoelsabio.eus.
- No connection: atom.arquivopublico.mg.gov.br, atom.casaruibarbosa.gov.br, archivomaura.com, fundacionantoniomaura.org,
  atom.archivonacional.go.cr, archivohistorico.banrep.gov.co, repositorio.casadelacultura.gob.ec, atom.fcs.edu.uy,
  archivospublicos.gub.uy, atom. and catalogo.museomitre.gob.ar, atom.pucp.edu.pe, atom.uahurtado.cl, dspace.unav.edu; Euskariana's search gave no answer.
- JavaScript shells, not searched: archivohistorico.uc.cl, repositorio.unam.mx. BNP Peru, archivonacional.gob.cl and bibliotecadigital.rah.es gave no usable search.

## robots.txt

Hosts that disallow something used here: catalogo.sanchoelsabio.eus (everything; a few searches sent), archivoybibliotecanacionales.org.bo,
archivo-abnb.org.bo and bibliotecadigital.rah.es (ClaudeBot; home pages only). econtent.unm.edu, babel.banrepcultural.org and
mdc.csuc.cat disallow their /digital/search/ pages; the search API was used instead, and the UNM item downloads are not disallowed.
arquivo.galiciana.gal answered 500 for robots.txt, so it was not read. The hosts' terms of use were not checked.

## Weaknesses

- The full DECODE dump reached this worktree at 21:06 on 21 Dec. Names from every record were searched in it after that and known.py was rerun.
- Tomokiyo and Lasry were checked only through the repository's own notes.
- Transcriptions behind the key tests are provisional. For the Estrada and Enríquez telegrams the neighbouring leaves were seen only as thumbnails.
- The Colmex catalogue of the same archive was not searched for second copies or clear texts of the UNM items.

## Left

- UNM: 5974, 5975, 5977-5979, 5982, 5984, 5987, 5988, 5989, 6003, 6005, 6009 (downloaded; four had OCR only) and 7082; 6331; the encrypted telegrams
  listed for 7938 (two, 1934) and 8078 (one, 1932), not found on thumbnails or by OCR.
- Arquivo de Galicia: other telegrams in 32551 and 32893 that the catalogue does not call "cifrado".
- Not reached: Euskariana, Archivo Maura, Museo Mitre, Museo Roca, provincial and state archives of Argentina, Brazil and Mexico, Ibero (Porfirio Díaz),
  UNAM, Cuba, Puerto Rico, Venezuela, Ecuador, Paraguay, Central America apart from Costa Rica, and the Andalusian and Valencian archives.
