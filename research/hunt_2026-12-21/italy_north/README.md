# Lane italy_north (21 Dec 2026)

Northern and central Italy. 29 records ready, all "not online"; no scans. 18 held.

## Routes
| Source | Route | Result |
|---|---|---|
| Archivio di Stato di Modena, 50+ inventories | Wayback copies of the PDFs, text searched; the live site does not answer from here | 21 ready |
| Archivi storici del Trentino (cultura.trentino.it) | portal search and unit pages by curl | 2 ready |
| ISRT Florence, Archivi di Giustizia e Libertà | printed inventory (Casucci 1969), text searched | 5 ready |
| SAN inventories (Mantua Acerbi papers) | Wayback copies | 1 ready |
| Foreign Ministry archive, Rome (esteri.it), about 98 PDFs | curl, live | held only; the Libya telegrams are already catalogue 11153 |
| Fondazione Feltrinelli inventories | Wayback copies | 1 held (decipherment filed) |
| Army historical office (AUSSME), 31 of 50 inventories | live PDFs from esercito.difesa.it | 3 held, no dated single item |
| Archives directorate publications (dgagaeta) | Wayback copies, 18 of about 590 read | source of the Giustizia e Libertà and Casa e Stato entries |

Downloaded PDFs were searched for: in cifra/cifre, cifrato/a/i/e, zifra, ziffra, crittogr-, caratteri segreti, scrittura segreta,
chiffre, linguaggio convenzionale, in codice, alfabeto segreto. OCR errors will have hidden some hits.

Trentino portal hits: cifrata 1, in cifra 103 (1 real), cifrario 2 (keys), crittografia 2 (keys), decifrazione 1, decifrare 1,
messaggio 11, in codice 20 and cifre 139 (noise), parte in cifra 1 (noise); cifrate, cifrato, cifrati, lettera in cifra, lettere in
cifra, zifra, ziffra, caratteri segreti, scrittura segreta, linguaggio convenzionale, cifrada, alfabeto segreto 0.

## Best finds
- Giustizia e Libertà: Bauer to Rosselli 1930, Parri 1927 and "Lillina" 1927. A "cifrario" and two drafts with cipher translation are in the same archive.
- Caetani and Salviati to the Este: the inventory says the key is in the same file as the cipher letters.
- Carlo Barberini to Rinaldo d'Este: three files, each with "numerous" cipher letters.
- Louis XIV to Lionne (?), 17 January 1655; Francesco III to Campillo, April 1743.

## Weak points
- Nothing was seen. Every record rests on an inventory note, and a decipherment may be filed without being mentioned.
- The 15 Modena "Carteggi con principi esteri" records are one-writer files that the archive says contain cipher letters. Except for the
  Lionne letter, the individual letters are not dated or counted.
- Estimated years: Saracino (1545), BCT1-607 f. 19 (1550), Vincenzo Gonzaga (1680), Prince Tommaso (1640).
- Dates in Giomo's 1899 list stand in a column slightly out of step with the titles. The page images were not seen, only the text.
- DECODE: the full dump was searched for every writer after it was copied into the worktree. The live site was not queried,
  and the dump is not complete: R5622 (Guidi di Bagno, 1652) is not found in it by name.
  Record 1855, "Modena ciphers and keys", is a key lead for all the Modena entries.
- Editions named as "not opened" were not opened: Cuisiat, Chéruel, Testi (Doglio), Hanotaux, Siracusano, Rossi 1978, Parri 1976.

## Excluded
Already catalogued: 4233, 4378, 4379, 4381, 4382, 4445, 4636, 11153 and Siena Concistoro 2308 (336). Deciphered or transcribed: ducal
dispatches 1726-37 (Germania), Bologna 1643 b. 9 no. 23, Annibale Bentivoglio 1633-34, Sales annexes 1816-18, Giustizia e Libertà letter of
7 Oct 1926. Lucrezia Borgia 1510 (read). Keys only: Modena Carteggi b. 1309/28, 1356/88, 1387/125 f. 3, 1396 A/137, 1396 B/138, 1403/145,
1603/29; Trento BCT1-600 f. 123r; Trento Marchetti papers 1918.

## robots.txt and blocks
- Read late, after the first requests. esteri.it, cultura.trentino.it, archive.org, Feltrinelli and Vieusseux do not disallow the paths used.
  The Trentino site asks for 10 s between requests. web.archive.org and the archives directorate copy have no robots file.
- iris.unimore.it: bot challenge, stopped. iris.unitn.it: 403, stopped (Siracusano not read).
- cultura.gov.it hosts: no connection. Wayback: its front page answers, but the PDFs were cut off on every try in the second session
  (the first seven Modena inventories, several tries each for some), so the Modena retry was stopped. archive.org full-text search: upstream error.
- esercito.difesa.it and difesa.it: robots.txt allows the paths used.

## Left to do
- Modena inventories not fetched: ambassadors to France (revised), Genoa, Guastalla, England, Malta, Mantua, Massa, Correggio, Monferrato
  (some were read in the 6 Dec sweep); Documenti di Stati e città part 2 (12 MB, first to try), a likely
  source of more dated items.
- About 570 archives directorate publications; 19 army inventories (after G28) and the Navy and Air Force guides; Udine, Cremona, Pistoia, Livorno, Verona, Pavia, Viterbo.
- Not reached: Venice, Brescia, Bolzano, Trieste, Lucca, Pisa, Perugia, Ancona, Urbino, Capitolino, Colonna, Orsini, Doria, Einaudi,
  Risorgimento museums, SIUSA, Quaderni and Mazzatinti in full text.
