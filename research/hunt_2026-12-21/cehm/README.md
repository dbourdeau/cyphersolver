# Lane cehm: Centro de Estudios de Historia de México Carso (21 December 2026)

33 records in `ready.json`, every one seen on the scan; 109 in `held.json`. One record per message.

## Routes
- Search: POST form to `https://www.cehm.org.mx/Buscador/Resultado` (`f_buscar`, `f_Pagina`, `f_NumReg=100`). No login.
- Card: `https://www.cehm.org.mx/Buscador/FichaBasica/<id>?Tipo=A`.
- Images: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/<class with / for .>/<class>.0001.jpg`, then 0002 and so on; a 404 is the end.
- Rate: about one request every 2 s. No 403, 429 or bot check met.
- robots.txt: www.cehm.org.mx and visor.cehm.org.mx answer 404, so neither host disallows the paths used.
  historiamexicana.colmex.mx and www.ww1ciphers.com disallow this client; only their robots.txt was fetched.

## Finds
- Limantour copybooks (CDLIV Copiadores Ministro): coded telegrams to London (Camacho, and one to "Caslob"), 1894-1897.
- Limantour loose papers: Molina (1906), Pierce (1911), Scherer and Zamacona (1913), Núñez (2 March 1898).
- Revolution: Gavito to the Governor of Oaxaca (1914), Domínguez to Tejada (1915), Barragán's message returned by Aguirre (1916), Ibarra (1922).
- Second Empire: Aguilar y Marocho to Hidalgo, undated; the year is an estimate.

## Read by this lane
Three scans had no contemporary decipherment, but this lane read them. They are in `held.json` for the coordinator to decide on:
XXI.9.962.2-2 (1914, banded shifted alphabets) and XXI.152.17415.1-4 and .3-4 (Charles A. Douglas, 1915, simple substitution in English).

## Public code books
113 full texts of code books and code word lists were taken from archive.org (searches by title and subject) and every code-word telegram was looked up in them.
- Lieber (1896) reads Núñez of 28 February 1898: held.
- ABC 4th edition holds the vocabulary of two Caslob telegrams and its number words fit one of them: both held as look-up jobs.
- Western Union (1901) shares words with Scherer and Zamacona, but its phrases contradict the contemporary glosses on sibling telegrams.
- Camacho: no book shares more than a few ordinary words. Partial values from Núñez 1899 point to a private code.
- Not found as full text: A1 and Whitelaw. OCR gaps mean a missing word is weak evidence.
- Seven telegrams with fewer than about six code words were moved to held.
- Letters of the same days: for June 1893 and February-March 1894 the catalogue summaries of the 15 records on each side were
  searched for Camacho, London, telegrams and bonds. None points to a clear text; the letters themselves were not opened.
  For the 1895-1897 telegrams mostly only the nearest cards were seen.

## Correction for catalogue 11345
DLI.28.5406.1 (7 December 1898) is from Limantour, not Porfirio Díaz: the CEHM card says so. Its full clear text is in Limantour's
letter of the next day, DLI.28.5409.1 (viewed): "Entiendo que para fijar dia de partida para esa el Señor Presidente está esperando
la formal invitación de aquel Estado y programa de excursión. Lo comunico á Ud para su conocimiento." Reyes had answered (5406.2)
that his own key stopped at 312. The entry is therefore not an unread item, and the pair gives a partial key for three other
Limantour-Reyes telegrams, now in `held.json`.

## Excluded without a held record
- XXI.6.780.1 (clear transcription), XXI.2.146.1 (key word only), VIII-4.35.1874.1 (decipherment and key), I-2.5.340.1 (targets/puente1832).
- CDLXXX.1 (targets/carranza1915); CMXV and LXVIII-1.2 items already in leads 1460-1465; X-1 and DLXXIII in leads 1463 and 1468.
- "Incomprensible" cards in X-1, XXI.148, XXI.123 and CLXXXVI.5.381: pseudonyms or poor transmission, no cipher.
- Zamacona and Camacho telegrams of 1910 (CDLIV.2a.1910.33): typed clear copies are in 33.29, .32, .90, .173-.179, .192 and .237-.268.

## Where the clear text hides
In the 1899-1914 Limantour dossiers it is usually the next or previous record number. Look there before listing a telegram as unread.

## Not checked
- Narváez 2025 (Historia Mexicana 75/2, article 5079) was not opened.
- ww1ciphers.com was not searched; only the project's cached copy.
- Tomokiyo: one cached Cryptiana text was searched, not the site.

## Processes
An early helper script stopped this lane's two card downloads by matching their script names, not by process id. It was
deleted; it could have matched a like-named script of another session, though none is known to have been hit.

## What is left (closed on the coordinator's word, 21 December)
- 1598 records found by "cifrado", "telegrama cifrado" and "cifrado y traducción" whose cards were not opened; 1490 have numbers between 110000 and 125000,
  where the cards seen are mostly the Reyes archive (DLI). The untranslated DLI telegrams listed in October are already in catalogue 1460 and its splits.
- Reading the letters around the 1895-1897 Camacho telegrams (15 records each side) for a clear copy.
- The two Caslob telegrams against page images of ABC 4th edition, testing a constant shift.
- About 300 cards of González Garza (CMXV) and the Reyes copybooks (DLI-1) from the October hits, not re-triaged here; most are in leads 1460 and 1462.
- Limantour copybook telegrams under "Copiador de telegrama" (1,207 hits), mostly unopened; Corral (CXXXII); Amezcua and Zapata papers beyond the term searches.

## Terms run, with hits
clave no descifrada 4; claves no descifradas 9; sin descifrar 26; criptograma 0; cifrado 2118; telegrama cifrado 1414; telegramas cifrados 40; cifrados 74; cifrada 36; cifradas 6; carta cifrada 17; mensaje cifrado 184; mensaje en clave 123; telegrama en clave 70; telegramas en clave 6; carta en clave 9; texto en clave 94; escrito en clave 0; clave numérica 7; números en clave 0; palabras en clave 10; nombres en clave 1; párrafos en clave 0; parcialmente en clave 0; en cifra 74; en cifras 223; clave telegráfica 12; clave secreta 1; descifrar 26; descifrado 93; descifrada 12; descifren 0; sin traducción 2907; no descifrado 93; no descifrados 5; indescifrable 5; código telegráfico 2; lenguaje convencional 1; signos convencionales 1; escritura secreta 0; cablegrama cifrado 1; cable en clave 2; nota en clave 5; en clave 801; en números 1109; clave 801; claves 70; no traducido 215; texto cifrado 61; cifrado y traducción 113; telegrama codificado 11; en código 412; codificado 36; encriptado 21; texto codificado 12; mensaje codificado 2; no se entiende 134; incomprensible 21; ilegible clave 0; lenguaje cifrado 0; cablegrama en clave 0; marconigrama 0; radiograma cifrado 0; radiograma en clave 0; incluye clave 5; mensaje incompleto 0; telegrama incompleto 0; traducción incompleta 5; no se pudo traducir 34; no traducida 55; sin traducir 34; parte cifrada 0; clave de números 2; clave de letras 6; numeración clave 0; carta cifrada y traducción 3; código secreto 0; codificada 2; jerga 1; seudónimos 12; telegrama ininteligible 0; Copiador de telegrama manuscrito 271; Copiador de cablegrama manuscrito 7; Copiador de cablegrama 19; Copiador de telegrama 1207; cablegrama 343; Copia de cablegrama 115; Caslob 7; Noetzlin 524; Elguero telegrama 0; Justitia 7; Frontignan 5; Maraskino 4; Debitino 1; Bleichroder 256; Borthwick 2; Speyer telegrama 0; Scherer telegrama 0; Rosen telegrama 0; Schroeder telegrama 0; encriptada 0; telegrama encriptado 21; telegrama en código 0; palabras sin sentido 1; ilegible telegrama 0; Schwabach 71; Armeriez 0; Ambrosia 1; CDLIV.1a.1883.38.9856 1; 1883.38.9856 0; Limantour Reyes telegrama cifrado 0; DLI.28.5409.1 1; DLI.28.5409.2 0; DLI.28.5409.3 0; DLI.28.5418.1 1; Luis Camacho telegrama 0; Agencia Financiera del Gobierno Mexicano en Londres 50; Luis Camacho 1200; Camacho Londres 3; Camacho, Agente Financiero 161; Agente Financiero en Londres 14; Scherer 727; Pierce 349; Prospero Gloner 158
