# Italian libraries, 6th-11th century, sweep (2026-12-27)

Search for unread ciphertext in books of the 6th to 11th centuries in Italian libraries outside the Vatican.
Status: finished, 27 December 2026 (second run until 06:50). **No unread cipher of the 6th-11th centuries was found.** One unread note of later date, in an 11th-century book
and cut to first letters, is in `candidates.json`.
Books and leaves looked at: `books_seen.tsv` (mostly first leaves, last leaves and flyleaves, not whole books).

## Find

**Monte Cassino, Cod. 23, p. 121** (book 11th c.; the note looks 12th-13th c., undated in the catalogue). Two lines, about 85 tokens,
almost every word cut to its first letter: "qdam a f m . s . f . est pro s . n . ne . d . u . de c . m ... et sic quidam fratrem ex ...
quam ob rem condempnatur". It reads as a short story, a legal case or a preacher's outline: extreme abbreviation, not a substitution
cipher. Inguanez does not mention it. Matching the first letters with about 17.7 million words (the Latin Library; Patrologia Latina
73, 74, 77, 145, 149; Gratian in two editions; `scripts/initials.py`) gave only chance results. Exempla collections were not tried.
The whole book was then looked at: there is no second note of this kind, and the margins hold ordinary corrections. On the back of the
same leaf (p. 122) are trials of letter openings ("In Christo patri suo domino R. ...") and one worn line, about 35 letters, written
upside down, which could not be read because the ink is gone.

## Doubtful

| Shelfmark | Place in the book | Signs | Why it is not a row |
|---|---|---|---|
| Rome, BNC, Vitt. Em. 1452 (the Nonantola Bede of about 800-830), f. 168v | one line under the last text; a second, similar row is almost rubbed away | about 17: M A O P + E O M N S I(n) D S P K R, single capitals between points, with a cross over one more letter | The library's own record (Manus, CNMD 68990) calls the additions on this page "probationes calami", pen trials. "Omnibus in domino salutem perpetuam karissimis" would fit OMNS IN D S P KR, but that is a guess; the start is unexplained. A first-letter match with 16.6 million words of Latin (`scripts/initials_line.py`) gave only chance results (9 of 15). Too short to prove any reading. |
| Monte Cassino, Cod. 321 (first half of the 11th c.), p. 384 | among later pen trials on the last page | about 12: A . x . R . e . f . B . B . (a word, perhaps "num") . x . R . R . x | Manus (CNMD 313561) calls the notes on pp. 383-384 "note e probationes calami". Single capitals and small letters between points, too few to test. |
| Monte Cassino, Cod. 181 (Bede, 11th c.), p. 1 | two cross-shaped monograms beside the title, by a later hand | 8 or 9 letters each | Monograms, not cipher. The right one gives EPISCOPVS. The left one (P, S, P, O, C, R, V or K, M or X) should be the name and is not resolved here; Manus (CNMD 313655) mentions the two without reading them. |
| Ivrea, Capitolare 24 (LXX), 9th/10th c. | after the poem on St Brigid | not known | Mazzatinti IV (1894): "segue una dissertazione in cifre". "In cifre" can mean cipher or numerals. No images online; nothing found in print, in DECODE or in our own lists. Needs one photograph. |
| Rome, Vallicelliana F 26/2, c. 86v, 12th/13th c. | after the colophon "Gloria sit Christo Iacobum qui duxit ad finem" | 9: b s p f r k s h p | Later than this sweep and already listed by two earlier sweeps. Manus says "forse in crittografia". Vowel as next consonant, previous letter and next letter give no word. |

## Ciphers and disguised writing that can be read

| Shelfmark | Place | Reading | Source |
|---|---|---|---|
| Rome, Vallicelliana E 59, 1085-1099, S. Eutizio | c. 65r | EXPLKCK ... = Explicit Martyrologium. Deo gratias, amen (Greek letters, and the next letter for the vowel) | Manus, after Supino Martini 1987, p. 210 |
| Rome, BNC Sess. 16 | f. 1r | PATER NOSTER QUI ES IN CELIS SANCTI..., Latin in Greek letters | seen, read here |
| Florence, Laur. Plut. 20.47 or 20.48 | f. 55 | BRCHK DKBCPNP. BNSXLFP = ARCHIDIACONO ANSULFO | Bandini, Lat. I, col. 656-657 (which of the two books not checked) |
| Lucca, Statale 296, 9th c. | f. 35v | Loderikos in Greek letters | known |
| Cava, 3 | ff. 255-256 | table of secret writing with explanation | known (Bischoff) |
| Milan, Ambr. A 220 inf.; Rome, BN 278 | | | known (Bischoff); not looked at here |
| Novara, Archivio di Stato, act of 7 March 1009 | notary Adam | name and title in imitated Greek letters | Costamagna 1980, pp. 10-13 |
| Florence, Laur. Plut. 55.4 | p. 216 | secret alphabets, keys only | Bandini |
| Later books: Vallicelliana B 116 (14th c.); Ferrara Cl. I 215; Riccardiana 327 (13th c.); BNC Florence Pal. 504 (1475) | pastedown; c. 16v; c. 25r; colophon | Iste liber est domus sancti Bartholomei de Trisulto...; Domnus Bartholomeus de Sancta Cruce scripsit hanc cronicam; Geomancia; Piero suo figliol | Manus |

## Looked at closely and excluded

- Rome, BNC Sess. 66, c. 168v: hooked signs with trails of dots beside the end of the text are Nonantolan neumes.
- Sess. 36 and Sess. 41: charms with abbreviated "In nomine patris"; Sess. 36 f. 216: a repeated heading.
- Monte Cassino 189 p. 154: finger numbers with the Greek number alphabet; 4 p. 207 and 204 p. 350: pen trials; 218: neumes.
- Modena, Capitolare O.I.17, last written page, top margin: about 45 small strokes, repeated a, z and c; pen trials.
- Cividale, Codex Forogiuliensis, pp. 247-248: names of pilgrims written downwards, one letter to a line (GISELPERTO, ROTECAUSO, GONTPERGA).
- Rome, BNC Vitt. Em. 1348, last page: pen trials, drawings, and responsory openings under Nonantolan neumes.
- Monte Cassino 1 p. 448: Danish and English pilgrim names in clear; 11 p. 276, 21 f. IIr, 25 p. 204, 38 p. 298: pen trials and proverbs;
  22 last page: a sermon outline with words cut short; 442: pen trials in the margin.
- Monte Cassino 78 p. 1: a counting riddle in verse ("Ad sextum decimum numerum ..."); 134: Hrabanus's picture poem, and archangels' names in
  imitated Greek letters; 294: verses against wine; 317 last page: a conjuration in clear; 175, 76, 77, 298, 305: prayers, verses and pen trials.
- Lucca, Capitolare 490, f. 235r: a number oracle on married couples.
- Aquino charter of 1042: a clumsy signature. Cesena S.I.3: erased words, 14th c.
- Manus records that say "indecifrabile" (Angelica 123, Vercelli CLXI) mean faded writing.

## Catalogues searched

By word search, on OCR text, so a misread word can be missed: Bibliotheca Casinensis 2-3; Inguanez I; Caravita; Codex
diplomaticus Cavensis 0-6; Pasini 1-2 (Turin); Cipolla, Codici bobbiesi; Reifferscheid; Blume; Ebner; Mazzatinti 2, 3, 4 (part),
7-10, 31; Frisi (Monza) 1 and 3; Schiaparelli (Lucca 490); Spagnolo and Maffei (Verona); the Verona bibliography of 2026; Zanetti,
Graeca and Latina; Valentinelli; Bandini; Vallicelliana letter B; Lowe, The Beneventan Script (1914); nine manuscript
catalogues on bv.ipzs.it (Casanatense, San Lorenzo in Lucina, Naples II and others). In Manus: 30 or more terms for cipher, secret, reversed or
Greek-letter writing (first 12 result pages of each).

## Hosts

- Images seen: digitale.bnc.roma.sbn.it, librideipatriarchi.it, omnes.dbseret.com (Monte Cassino), www.archiviodiocesano.mo.it (600 px),
  www.bdl.servizirl.it (Brescia, Mantua; many single images give error 500, and it sometimes closes the connection),
  archive.org (Schiaparelli's plates of Lucca 490, all looked at).
- User agent: until 06:17 on 27 December the scripts sent "Mozilla/5.0 (compatible; research-script)". From 06:17 they send "ClaudeBot/1.0".
  omnes.dbseret.com, www.bdl.servizirl.it and manus.iccu.sbn.it were tested under that name and answer 200. The other hosts in this list
  were not asked again, so it is not known whether they accept it: test that first.
- No image or catalogue host answered 403 or 429 to a page request. air.unimi.it, iris.unito.it and cris.unibo.it answered 403 when asked for
  robots.txt and were left out.
- Rule slips: a few times one enlargement was fetched beside a running page job on the same host (Rome, Monte Cassino, Lombardy), so two
  requests ran at once; and the first zooms at the Rome library waited 1 s, not 2 s, between requests. Both were corrected.
- Left out because the site forbids it: data.mgh.de, phaidra.cab.unipd.it and nav.biblhertz.it (robots.txt); www.ambrosiana.it,
  Estense and Archivi Nazionali (terms); Internet Culturale (/jmms/). One MGH page was fetched before its robots.txt had been read;
  it was deleted and not used.
- Behind a browser check: digitallibrary.unicatt.it, ambrosiana.comperio.it.
- No answer or server error: nbm.regione.veneto.it, manoscritti.badiadicava.it, www.capitolareivrea.it, www.capitolaredivercelli.it,
  augusta.comune.perugia.it, dl.bncf.firenze.sbn.it, digital.casanatense.it, bibliotecadigitale.unipv.eu, digital.fondazionemarciana.it,
  www.bibliotecalaudense.it, dl.bnnonline.it, www.rmoa.unina.it; elmss.nuigalway.ie (down for maintenance).
- No early books offered: www.bibliotecacapitolare.it (Verona), tesorodelduomovc.it (Vercelli), historica.unibo.it, digitale.bnnonline.it.

## What is left

- Ivrea, Capitolare 24: one photograph would settle the "dissertazione in cifre".
- Bobbio books in Milan and Turin, Verona, Vercelli, Ivrea, Novara, Monza: no images could be used, catalogue text only.
- Monte Cassino: 62 books done. Next in the order of `scripts/cassino_get.py`: Cod. 95, 267, 272, 191, 84, 91, 133, 170, 178, 180 and on
  (about 2 to 4 minutes a book).
- Bergamo, Angelo Mai (Lombardy site): the patristic and grammar miscellanies, items 4032, 4035, 4150 and 4182, and the 11th-century
  gradual, item 3903, were not reached. Items 2606, 2626 and 2628 turned out later than this sweep.
- Brescia Queriniana (Gospel leaves of the Purpureus, first leaves of G.III.3) and the rest of the Mantua and Lombardy list in
  `scripts/bdl_get.py`.
- BNC Rome: Vitt. Em. 1325, only the flyleaves were reached.
- Interiors: except for Monte Cassino 23, seen whole, only the first and last leaves were looked at.

## Ciphers met outside the period

These come from catalogue text, were not looked at, and are passed on for other sweeps.

- Rome, Casanatense, Chinese fund (catalogue: bv.ipzs.it, MOD-VP-20-01-003): letters in cipher from Macao, 1706-1713, of Card. Maillard de
  Tournon, Sabino Mariani and Andrea Candela. Nearly all have a decipherment beside them. The catalogue names none for the undated
  letter in cipher from Mariani to Francesco Marascelli Mariani (item LXXXIV, cc. 186r-187v).
- Rome, BNC, San Lorenzo in Lucina, a 17th-century theological treatise by Francesco Antonio Saluzzi: "frase crittografica" after the
  text on c. 62v (catalogue: MOD-VP-20-01-001; the entry before S.Lor.Lucina 154).
- Verona, Biblioteca Civica 2197 (15th c., first quarter), f. 5r: "Explicit liber Prosperi per me ppqnpz a m de vila c de g(...)o". The
  catalogue (a Ca' Foscari thesis, unitesi.unive.it) calls it "crittografata" and gives no reading. Six letters.
- Verona, Biblioteca Civica 2846 (1472), f. 129v: colophon partly in cipher, read by the same kind of catalogue.
