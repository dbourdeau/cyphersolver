# OeNB sweep through the Alma SRU and Primo wildcards (8 Dec 2026)

Brief: find as many new unsolved ciphers as possible in the Austrian National Library (OeNB), vet them and promote
the ones that meet the bar. Started from `viewer.onb.ac.at/1005E7AB`, which is P.Vindob. A.P. 11016 (`targets/vindob11016`,
catalogue 2832): the new viewer serves the same 636 x 2464 px master as before, so that target gains nothing from it.

**Result: 4 promoted (6116, 6117, 6118 new; 2824 vetted), 3 new leads left in `research/leads.json` (6119-6121), lead 2833
annotated, and three corrections to existing entries (2815 date, 2821 narrowed, 2823 closed: decipherments filed).**

## Routes (all script-friendly unless noted)

- **Alma SRU** answers curl: `https://obv-at-oenb.alma.exlibrisgroup.com/view/sru/43ACC_ONB?version=1.2&operation=searchRetrieve&query=alma.all_for_ui="<term>"`
  (50 records a page). `sweep.py` pages every hit for each term in a list and keeps manuscript, autograph and papyrus
  records (field 980 ONB-HANNA / ONB-HAN / ONB-PAP, or 340/561/563 without an ISBN). `getrec.py <AC/RZ id>` prints a full
  record including the AVA call number (shelfmark), which `sweep.py` drops. Wildcards (`Geheimschr*`) do not work in SRU.
- **SRU does not index the extent field (MARC 300)**, and the old autograph catalogue puts the cipher note there
  ("Brieftext in Geheimschrift"). Those records come only from **Primo** (`search.onb.ac.at`, opens in the built-in
  browser): `tab=onb_hanna&search_scope=ONB_hanna` for manuscripts, `search_scope=ONB_gesamtbestand&facet=rtype,include,Korrespondenz`
  for letters. Primo takes wildcards (`chiffr*`, `Geheimschr*`). Read result rows from the page DOM
  (`prm-brief-result-container`); an in-page fetch of the Primo REST service with the session token was refused by the
  permission layer, so it was not used.
- **Images**: `https://api.onb.ac.at/iiif/presentation/v3/manifest/<id>` where `<id>` is the hex id of
  `data.onb.ac.at/rep/<hex>` or `DTL_<n>` for `data.onb.ac.at/dtl/<n>` (both answer curl). `fetch.py` downloads canvases.
  `viewer.onb.ac.at/<id>` is the same object in the browser.
- Tabulae codicum pages: `https://bilder.manuscripta-mediaevalia.de/bilder/hs-bilder/k/HSK0751a_b0197.jpg` (curl works).
  The Denis catalogue PDFs on `ksbm.oeaw.ac.at` answer 403.

## Terms

`terms.txt` (79: German, Italian, Spanish, Latin, French, English, Dutch, Hungarian, Czech, Polish, Turkish, Arabic) and
`terms2.txt` (32: Latin catalogue phrasing such as `finxit`, `arcanis`, `characteribus`, `alphabetum`, plus `Nomenclator`,
`Bilderschrift`, `Rätsel`). Counts in `sweep.log`, `sweep2.log`; kept records in `hits.jsonl`, `hits2.jsonl`; one line
per record in `triage.tsv`, `triage2.tsv`. Primo wildcards: `chiffr*` (HAN, 105), `Geheimschr*` (HAN 26; Korrespondenz 18),
`cifr*` (7), `zifr*` (2), `kryptogr*` (2), `verschl*` (163, all "verschlossen" and similar).

## Promoted

| id | item | seen |
|---|---|---|
| 6116 | Cod. 1134, 12th-c. lectionary from Villers-la-Ville written wholly in an invented alphabet, with French 'regulae medicinae superstitiosae' at the end (Tabulae I p. 197; Denis printed the letter forms) | scan, DTL 8053086 |
| 6117 | Cod. Ser. n. 38724, anonymous diary, Graz 1776-1778, 'teilw. in Geheimschrift verfasst' | not online |
| 6118 | Autogr. 1198/15-1, letter to Friedrich Torberg 'in Geheimschr. geschr.', Dec 1948, with Torberg's reply carbon | not online |
| 2824 | Cod. Ser. n. 25702, Vettor Zane at Vienna, 73 despatches to Carlo Rizzini (probably Ruzzini), 1712-13, 'teilw. chiffriert' | not online |

## Leads only

- 6119 Fragm. 1087: 7- and 9-column letter grids with key rows, numbered reading orders and Latin/Italian mottoes (scan
  131F8C5C, 7 of 63 images viewed). Not established as cipher: may be a sortes/word game. Test whether each grid, read in
  its numbered column order, gives its motto.
- 6120 Cod. 10172 'Ars cryptographica novissima' (Italian, 17th c., 19 ff.): a method tract; a lead only for a worked example.
- 6121 Cod. Ser. n. 56322, Manon Gropius notebook 'Fremdsprachen' with 'Geheimschriften': weak.
- 2833 (Ferdinand II to Rudolf II, 1607, Autogr. 15/1-3): the record lists '3 Briefe in Geheimschrift; 3 latein.
  Schriftbl.' Three Latin sheets beside three cipher letters look like filed decipherments; not promoted.

## Corrections to existing entries

- **2815** (Bragadin, Autogr. 4/6-1): record note says sent from Famagusta 6 Sep 1570, forwarded from Candia 30 Sep, and
  'Der Brief ist nicht entziffert worden'; the date field says 06.10.1570. Both now recorded.
- **2821** (Colonna zu Fels to Schlik, Cod. Ser. n. 1696): fol. 31r-32v has its 'Translatum' on fol. 33r (Beilage 640);
  narrowed to fol. 54r-55v.
- **2823** (Joseph I rescripts to Schlik, Cod. Ser. n. 1696, 1705): both rescripts have their decipherments filed
  (fol. 36 for 34-35; fol. 94 'Transsumptio' for 91-93). Moved back to leads with verdict `read`, `decipherment_filed`.
  The volume is Bd. 11 (1705-06), not Bd. 13 as the old title said.

## Seen and set aside

- P.Vindob. K.O. 645 (Coptic ostracon, 'Text in Geheimschrift' then Ps 144): two short lines of magical letters.
- P.Vindob. G. HT 3 (wooden tablet, 'Geheimschrift(?)'): edited as PGM T 1, magical.
- Satorformel in Geheimschrift (RZ00005110): the text is the known Sator square.
- P.Vindob. A.P. 9911: mirror writing.
- Greek codices with 'Unterschrift/Datierung mit Kryptographie' (Hunger's catalogues): Byzantine scribal cryptography,
  read in the catalogues.
- Cod. Ser. n. 3536 (Wagner, 'Hispanicae Monarchiae Grandis Conversio', 1712): a history written from Leopold I's
  cipher rescripts, not ciphertext.
- 'Chiffre' in the autograph and Eugene-of-Savoy records = monogram or initialled signature (Maximilian I 1508
  Autogr. 15/28-6, Kaunitz, Franz Joseph, Koranda 'Chiffre Wk', Anet/Du Chastel bindings).
- Mus.Hs.39747 (Tartini, Andante): one line 'in Geheimschrift (?)' under an attribution note; too slight for a lead.
- Muʿammā treatises (Ottoman/Persian literary name-riddles), Historia insulae Thalon (invented language), Salieri 'La cifra'.

## Not done

- Denis, Codices theologici I/844 (the Cod. 1134 alphabet) and Bischoff 1954 were not reached.
- Cod. 1134 is readable from the Vulgate crib; reading it (above all the French charms) is a target, not part of this sweep.
- Primo's REST service would make the extent-field pass faster; it needs the user's go-ahead for an in-page token fetch.
