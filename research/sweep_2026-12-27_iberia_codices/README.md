# Early Iberian books sweep (27 Dec 2026)

Run by Claude (claude-opus-5-6), one lane of the third wave: books in Visigothic script (8th to 11th c.) first, then
12th c., in Spain and Portugal. Looked for: scribes' colophons, end-leaf and marginal notes, names or glosses in secret
letters (the neume-like notarial alphabet, vowels as numerals, dots or the next consonant, Greek letters, words cut to
initials) that nobody has read.

**Result: no unread ciphertext; `candidates.json` is empty.** Two Portuguese scribes' signatures in cipher were found on
the images, and both were read long ago (Viterbo 1798, Ribeiro 1819). The useful gain is Ribeiro's list of such signatures,
below: check it first for any Portuguese charter of the 11th or 12th century. Most Spanish libraries refuse automated
readers, so this is a sweep of the Escorial, of the Torre do Tombo and of printed books, not of early Iberian books as a
whole.

## Finds (readable, not leads)

- **Lisbon, Torre do Tombo, PT/TT/MSMAR/CE1/06** (Arouca, box 1, no. 6; Ximena Garcia to Alvito Sandiz, 1 May 1070),
  below the text, after the scribe's star: 23 signs in three words, mostly Greek letters, "Sindea presbiter scripsit".

  | C Ɨ )-( Ɔ N a | Γ P N C B Y Θ N P | C 3 P Y Γ C Y Θ |
  |---|---|---|
  | s i n d e a | p r e s b i t e r | s c r i p s i t |

  Known: J. de Santa Rosa de Viterbo, *Elucidário*, vol. 1 (1798), under "Alafões", cites this charter and shows the
  signature on plate 1, no. 4 (plate not seen here); Ribeiro (below) says the priest Sindia used the Greek alphabet;
  *Portugaliae Monumenta Historica* (PMH), Diplomata et chartae, no. 490, prints "Sindea". Of the name, only s and e are
  fixed by the other two words; the rest follows the editors.
- **Same series, PT/TT/MSMAR/CE1/07** (Arouca, box 1, no. 7; Cresconio to abbot Afonso, 10 Aug 1077): a framed line at the
  foot, "Godino notuit", consonants in clear, vowels as the Roman numeral signs for 10, 20, 30, 40, 50 (a, e, i, o, u); 40 is
  the Visigothic x with a hook.

  | c | 40 | d | 30 | n | 40 | n | 40 | t | 50 | 30 | t |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | G | o | d | i | n | o | n | o | t | u | i | t |

  Known: Ribeiro lists it; PMH no. 546 prints it in clear.

### Scribes' signatures in cipher in Portuguese charters, after Ribeiro

J. P. Ribeiro, *Dissertações chronologicas e criticas*, vol. IV part 1, diss. XV, pp. 105-106 (archive.org,
`dissertaeschron03unkngoog`, machine-read text: era numbers can be misread). Spanish era minus 38 = year.

| Scribe | Era (year) | Archive then | System | PMH no. |
|---|---|---|---|---|
| Aloito | 1046 (1008) | Moreira | vowels as numerals | probably 198, "Aloitus notuit" |
| Cidi | 1080 (1042) | Coimbra, Livro Preto f. 202v | vowels as numerals | 275, under another year; its note solves the line |
| Godinho, priest | 1083 (1045) | Arouca, box 1 | vowels as numerals | not found |
| Godinho | 1115 (1077) | Arouca, box 1, no. 6 | vowels as numerals | 546; seen here |
| Godinho | 1121 (1083), 24 Sept | Arouca, box 1, no. 62 | vowels as numerals | 616, "Godinus presbiter scripsit" |
| Pelagio, monk | 1143 (1105) | Moreira | vowels as numerals | after its end |
| Ramiro | 1160 (1122) | Pendorada, box 4 of sales, no. 15 | vowels as numerals | after its end |
| Arias | 116? (1120s) | Pendorada, box 12 | vowels as numerals | after its end |
| Fernando | 1183 (1145) | S. Cristóvão, Coimbra | vowels as numerals | after its end |
| Ranemiro, priest | 1108 (1070) | Moreira | his own cipher | 487, "ranimirus presbiter notuit" |
| Pedro | 11?? | Pendorada, box 12, no. 80 | his own cipher | not looked for |
| Sindia, priest | 1108 (1070) | Arouca | Greek letters | 490; seen here |

Viterbo (vol. 1, "Alafões") says his plate 1, no. 4 shows four kinds: the first in Arouca charters, the second and third in
charters of Pedroso, the fourth in one of Tomar, 1169. The plate was not seen, so the Pedroso and Tomar charters are not
identified. None turned up in the Pedroso charters viewed (listed below).

Ribeiro adds that many 11th-century Moreira charters write "notuit" after the name as n with a hooked or plain x. Ribeiro names
the scribes, so he had read them; he prints no key for the two private ciphers of Ranemiro and Pedro. Their signs are worth
a look, but they are not unread.

### A colophon in Greek letters, seen in print

- **Madrid, Real Academia de la Historia, glossary dated 964** (Loewe and Hartel, *Bibliotheca patrum latinorum
  Hispaniensis*, 1887, p. 514, old no. 44, F 212; by its date today's Cód. 46). At the end, after a Greek alphabet, they
  print without a reading: `ω ΑΝΤΟΝΗC · ΔΕΟC · ΗΝω / ωΜΗΝΕ · ΤΟΥΟ · CΑΛΒΟΥΜΕ / ΦΑΚ`, about 37 letters, Latin in Greek
  letters: "... Deus in nomine tuo salvum me fac" (Ps 53:3), and `ΦΥΝΥΘ` = "finit". The opening word is uncertain. Seen
  only in print. Our catalogue and leads and DECODE give nothing for
  it, and two web searches on the codex found no mention of the line. Not opened: C. and J. García Turza's edition of
  Cód. 46 (1997), nor the images (the library's robots.txt refuses us).

## Doubtful

- **Pendorada box 1, no. 24** (PT/TT/MSJBP/004/0001, image 50; abbot Sisnando, sale at Vimieiro, 16 May 1067): the scribe signs
  with four large letters, each with a small raised o, "P S Q L", then "scripsit". PMH no. 455 prints "P S Q.L scripsit"
  and does not expand it. Ordinary letters, so an abbreviated name and not cipher; "Pasqual" would fit, but PMH's text shows no
  scribe of that name, so this is a guess. Too short to test. The coordinator may decide whether it deserves a row.
- **São Pedro de Pedroso box 1, no. 10** (1048, image 44): before bishop Sisnando's confirmation stand two lines of tall spaced
  signs, something like "C ... l s" twice. PMH no. 370 prints the confirmation and says nothing of them. Probably an
  ornamental cross or invocation; not read.
- **Escorial M.III.3**, last leaf (f. 98r): three lines of Visigothic cursive ("... nomine de ...", "... quaterniones
  ..."), ordinary letters, not fully read here and not mentioned by Antolín. Hard cursive, not cipher; not a lead.

## Routes

| Host | What happened |
|---|---|
| Escorial (rbme.patrimonionacional.es and its image server) | IIIF, 700 px, one request at a time. At about 05:12 one image (the last of Vitrinas 25) answered 403: stopped there, with 21 queued books not fetched. |
| digitarq.arquivos.pt (Torre do Tombo) | JSON API and images; robots.txt allows everyone, delay 1 s. At about 06:16-06:17, 27 Dec 2026, it answered one robots.txt request, one image and a few more under the name ClaudeBot/1.0, then 429 (image 70 of Pedroso box 1). Stopped for good. Refuses ClaudeBot at that rate (2.1 s apart); earlier pages were fetched under a browser name before this was known. Date filter: `dateInitial`, `dateFinal` in `/api/docs/search`. |
| archive.org | Texts of the printed catalogues, one request every 10 s. Not asked again under the name ClaudeBot. |
| musmed.fr, vallenajerilla.com, docta.ucm.es, revistas.usal.es, revistas.uned.es, revistes.iec.cat, repositorio.sandamaso.es | Lists and articles, a few requests each. |
| bibliotecadigital.rah.es, bibliotecadigital.jcyl.es, minerva.usc.es, zaguan.unizar.es, www.themorgan.org, mdc.ulpgc.es, purl.pt (BNP, so Alcobaça), arca.bnc.cat | robots.txt refuses AI crawlers or everyone. Not used. |
| BNE (bdh-rd.bne.es, bdh.bne.es), rbmecat.patrimonionacional.es | A security page already at robots.txt. Not used. |
| bvpb.mcu.es (429); pares, digitalis.uc.pt, collaborate.princeton.edu (403); numelyo (503); biblissima.demo.logilab.fr (401) | Stopped. biblissima was asked twice. |
| gredos.usal.es, uvadoc.uva.es, raco.cat, riubu.ubu.es, buleria.unileon.es | Bot-check page. Stopped. |
| iiif.biblissima.fr | 503, closed for the holidays. |
| dl.uc.pt | robots.txt refuses everyone. Not used. |
| www.bl.uk | Open, but its list of digitised manuscripts has no Silos book (Add 30844-30857, 11695, 25600). |
| bipadi.ub.edu | Sitemaps only: atlases and agriculture, no manuscripts. |
| mdc.csuc.cat | Reachable, search paths disallowed; no manuscript looked at. |
| Manchester, Laurenziana (teca.bmlonline.it), bdigital.uc.pt, Porto (bdb, gisaweb), bibliotecavirtual.diba.cat, calaix.gencat.cat, visorbiblio.bcpt.cat, bv2.gva.es, bivaldi.gva.es, bibliotecadigital.uca.es, dialnet | No connection. |
| Gallica, openapi.bnf.fr | Not contacted by this lane; the coordinator fetched the outer leaves of seven Silos books (15 views each). |

**User agent.** Until 06:15 every request of this lane, on every host above, went out as "Mozilla/5.0 (compatible; research
script)", not as ClaudeBot. So "works" above means under that name; only the Torre do Tombo was tried again as ClaudeBot/1.0.
The copies of the scripts here now send ClaudeBot/1.0.

**Slips.** Torre do Tombo requests before 05:26 were 1.3 to 1.5 s apart, where our own rule is 2 s; from then on 2.1 s. GREDOS answered its bot check with status 200, noticed after about three more requests. UVaDOC was asked twice.
A batch script did not recognise raco.cat's "Just a moment" page and sent four PDF requests in a row, 20 s apart.

## Books seen

Outer leaves only unless "all" is said, at about 700 to 900 px; small or faint marks can have been missed.

**Escorial** (image numbers; first 7 and last 8 or 9 of each file): a.I.13 (28 images), a.II.9, R.II.18, &.I.14, &.I.3, T.II.24,
T.II.25, P.I.6, P.I.7, P.I.8, S.I.16, S.I.17, b.I.4, b.IV.17, e.I.13, e.I.12, I.III.13, M.III.3, S.III.32, Z.II.2, &.II.5, d.I.1 (three
files), d.I.2 (two files), O.III.31, L.III.8. In d.I.1 file 3, d.I.2 file 1 (front) and file 2 the outer images are binding or blank
paper, so little text was seen. Vitrinas 25 (1-7, 370-376 of 378): binding and blanks only, no text seen.

**Torre do Tombo, books**: Lorvão B/49, *Liber testamentorum* (all 109 images); Mumadona cartulary (all 128); Lorvão B/11 (1-14, 68),
B/5 (1-12, 187-192), B/44 (1-12, 441-446), B/50 (1-12, 521-525), B/17 (1-12, 513-524).
Moreira box 1 (all 230 images fetched, 907 to 1035; the original parchments viewed, the later paper copies only in part) and box 3 no. 42 (1072).
Pendorada box 1 (82 of 83 images, nos. 1-40, 870 to 1078; image 76, the back of a charter, failed to load).
São Pedro de Pedroso box 1: nos. 1-16 (897 to 1058) and four later charters (images 102, 107, 112, 152); the rest of the box not seen.

**Torre do Tombo, single charters**, both sides: 93 charters dated 882 to 1098 (Arouca, Lorvão, Pendorada, Paço de Sousa, Cete, Moreira, Coimbra, Guimarães, Braga), the list in `scripts/charters_seen.txt`; ordinary signa and later copies, apart from the items above.

**Silos books in Paris** (BnF, 15 views each, outer leaves): NAL 2167, 2168, 2170, 2171, 2176 (2), 2199, 2179: plain Latin, pen trials,
library notes.

## Looked at and excluded

- **Signa and roborations** on the charters (combs, knots, "SSS" with loops, sometimes with a name worked in): ordinary
  signs of subscription, not letters in cipher. The same drawings copied in the Mumadona cartulary.
- **Escorial b.IV.17**, last leaves: added capitals with a T like a reversed P, a Latin prayer ("... serbitute ...
  laetificanti a fecundita ... sanctifica ergo ... largitate"); a row of old Arabic numerals 9 to 2, a numeral trial.
- **Escorial P.I.8**, f. 269: worn Latin subscription, read by Loewe and Hartel (p. 103), "Iohannes gratia ...".
- **Escorial T.II.25, P.I.7**: letter labyrinths ("Adefonsi principis librum"), known.
- **Escorial L.III.8**, last leaf: recipes "contra gutta nescia", pen trials, a griffin. **O.III.31**, f. 1r: glosses on
  Greek words; a line above them is cut or rubbed away to dots. **Z.II.2**: the known poem "Veris dulcis in tempore".
  **I.III.13, R.II.18, &.I.14**: Latin pen trials, knots, Arabic notes. **M.III.3**: neumes without text.
- **Silos, now Paris, BnF NAL 2176 (2)**, view 424: a loose 18th-century slip with the 16 Scandinavian runes and their
  letters, a copied rune table, not a key to anything in the book.
- **NAL 2171**, view 481: red rubrics with the letters filled in black ("... vicesimo quarto"), plain Latin.
- **Pendorada maço 1 no. 23** (1066): by Armigu Ruderigu's confirmation the letters I, Y over K, P over E = `KYPIE`, Kyrie.
- **Coimbra cathedral 1DP01/029** (1088): letters set in a comb-shaped sign spell the scribe's name, Gundisalbus, as printed.
- **Moreira box 1**, image 70 (964): tall joined capitals TEDONE, then "quizezi scripsit", as in PMH no. 86.
- **Paris NAL 2199**, f. 15r, foot: faint words in ordinary Visigothic letters with loose neumes and a sketch; pen trials, not read.
- **Pedroso box 1**: no. 3 (1011), tall letters "notuit et pro testis sum", as in PMH; no. 10, GARSSEA in a frame; no. 12, the
  monograms of king Fernando and queen Sancha and a cross with the scribe Rendulfo's name; no. 15, capitals "Egas quasi indignum", in PMH.
- **Torre do Tombo, São Pedro de Cete no. 3** (985): the tall narrow letters after "xiii" are the date (kalendas).


## Printed literature searched as text

Searched for cipher, cryptogram, unknown letters, undeciphered, monogram, acrostic, "retrograd", Greek letters:
Loewe and Hartel; Antolín, Escorial, vols 1-4; Clark, *Collectanea Hispanica*; García Villada; Eguren; Férotin; Villanueva;
Galende Díaz on medieval Spanish cryptography; Ribeiro, *Dissertações*, vols 3-5 in part; Viterbo, *Elucidário*; *Portugaliae Monumenta Historica*, Diplomata et chartae; De Luca and Castro
Correa 2023 on neume-like subscriptions; a 2025 Complutense thesis on margins (its four monograms by Moterraf in RAH Cód.
29 are read, after Díaz y Díaz 1991); Vivancos on the San Millán glosses; some smaller papers. None names a cryptogram as
unread. Not opened: Millares Carlo's *Corpus de códices visigóticos* and *Tratado*, De Luca 2017, Kitzinger 2024.

## Left over

- RAH (San Millán, Cardeña), BNE (Toledo), Alcobaça at the BNP, León, Burgos, Urgell, Vic, Ripoll, Silos itself: only
  by hand in a browser, by the user, or from print. RAH Cód. 46, last leaf, first.
- Silos books in Paris without an ark found: NAL 2169, 2172-2175, 2177, 2178, 2180, 236, 238, 240, 1296-1298. Silos
  books in London when the British Library puts them back.
- Torre do Tombo: the host is closed to us, so by hand only, or with the archive's agreement. First the rest of Pedroso box 1 (no. 17 on), for Viterbo's second and third kinds; then the
  Moreira charters of 1008, 1070 (Ranemiro) and 1105, Pendorada box 4 (1122) and box 12 (Pedro, no. 80), Arouca box 1 nos. 6 and 62 in Ribeiro's numbering, S. Cristóvão of
  Coimbra (1145), Tomar 1169, Paço de Sousa box 1, and charters after 1100. And plate 1 of Viterbo's *Elucidário*, vol. 1.
- Escorial (after the 403, only with the library's agreement): the 21 queued books H.III.11, &.I.6, F.III.19, S.III.5,
  S.III.19, T.I.14, I.III.16, R.III.9, L.III.3, L.III.4, M.III.14, M.III.18, N.III.17, O.III.17, O.III.24, I.II.10 (part 2),
  J.III.24, &.III.26, C.III.17, E.IV.13, L.III.10; the insides of the books above. 
