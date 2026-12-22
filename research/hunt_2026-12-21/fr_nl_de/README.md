# Lane fr_nl_de: France, Low Countries, Germany, Austria, Switzerland

21 December 2026, Claude Opus 5.6 swarm. `ready.json` holds 63 records: 5 with the scan opened, 58 known only from an
archive or catalogue description that states the cipher. `held.json` holds 36. No key was tested on any item.

## 1. Letters of William of Orange (WVO, Huygens Institute), not swept before

Search page `resources.huygens.knaw.nl/wvo/app/brieven`, letter pages `/wvo/app/brief?nr=N`, scans as PDF. By curl, one
request every 2-3 s. 13,076 letters.

| Term | Hits | Term | Hits |
|---|---|---|---|
| cijfer | 99 | cijfers | 81 |
| cijferschrift | 78 | geheimschrift | 11 |
| ontcijferd | 7 | ontcijfering | 5 |
| code | 8 | sleutel | 10 |
| gecijferd, gecodeerd, chiffre, cifra | 0 | | |

119 distinct records, all read. Most say "met oplossing" (with solution) and were dropped. The scans of the rest were
viewed. Ready: 5 records covering 9 letters. Held: 1810, 6467. Glossed in the scan and dropped: 1068, 1109, 6221, 6237.
Dropped for a printed or filed decipherment: 1127, 4503, 5207, 5213, 5218, 5221, 5222, 5797, 5799, 5810, 5811, 7630, 8246.

## 2. Political correspondence of Charles V (POLKA, Konstanz), not swept before

`polkaweb.kim.uni-konstanz.de/cgi-bin/pol/gesamt.pl` with the form-of-transmission field set to C: 1,766 letters with cipher,
of which 218 are marked "ohne Dechiffrierung" or have no decipherment mark. All 218 detail pages were read, with the other letters of the same day
for the same pair. Ready: 43 records (Vienna, Belgien PA, and Simancas, Estado Castilla and Alemania). The database gives
no images. Same-pair letters close in date are one record; that they share one cipher is assumed, not verified.

Excluded for a stated draft, duplicate, copy or modern decipherment: most of the rest. Excluded because CSP Spain prints
them: 30197, 10627, 29788, 28468, 28528. 8546 has a deciphered duplicate (8554). 

**Editions opened in full text on the second pass** (archive.org; search by day, month and pair, plus the printed lists of
letters): Lanz, Correspondenz I-III and Staatspapiere; Druffel, Beiträge I-III (IV starts in 1553); Weiss, Papiers d'état
I-VIII; Küch, Politisches Archiv; Poullet I-II; CSP Spain on British History Online for the pages named in each record. The
text files are rough OCR, so a "not there" is a good check, not proof. The first pass missed the Lanz letter below that way.

**Could not be opened:** Fernández Álvarez, Corpus documental de Carlos V (no full text online; the first check for the
letters to Spain of 1541-1552); Weiss IX (1565); Mazarío Coleto; Epistolario of Alba; Documenti ispano-genovesi.

Printed in clear, moved to held: Charles V to Mary, 9 June 1546 (Lanz II no. 551); Arras to Mary, 31 May 1552 (Druffel II
no. 1475, extract); from Besançon, Bollwiller to Granvelle, 12 March 1564 (Weiss VII no. LXXVII).

Groups reviewed: no source shows two ciphers or unrelated correspondents inside a group, so none was split into more records.
Mary's letter to Gilley (POLKA 6589) moved from the PA 32/2 papers to the Gilley record.

## 3. French printed manuscript catalogues, by full text from archive.org

Catalogue général des manuscrits (departments, 97 files), Paris and special libraries (74 files), inventaires sommaires
(189 files, only part downloaded). One regular expression for chiffré, en chiffres, écriture secrète, caractères secrets, cryptogra-,
non déchiffré, near a word for a letter or document. Files read: see "What is left". Ready: 15 records (Toulon, Brest,
Rouen, Assemblée nationale, Arsenal, Mazarine, Besançon, and two at La Courneuve from Rott's Swiss inventory).

Rott's inventory also lists the Rohan letters of BnF fr. 5190 (catalogue 320) and fr. 3984 f. 198, viewed on openapi.bnf.fr and held.

Already in the catalogue or leads: Institut Godefroy, Arsenal 6334, 6516 and 6829, Assemblée nationale 249-250, Carpentras,
Avignon 1728, Aix-Méjanes 624-625, Grenoble 1790, Meaux, Sainte-Geneviève 2571, Besançon Jacquemet, Morillon and
Saint-Amour. Besançon letters marked W. or P. (printed) or with a filed decipherment were dropped;
the marks are not complete (Bollwiller). Strasbourg 1853 and the Darbo manuscript (Landes) are held: nothing shows cipher.

## Blocks

- `bibliotheques-numeriques.defense.gouv.fr` resets the connection for curl and WebFetch. It has a notice of the Toulon volumes.
- Besançon, Mémoire vive: the viewer asks for acceptance of reuse terms. Not accepted.
- HHStA, Belgien PA: no digitised images of PA 32 found by search; the archive system itself was not searched folder by folder.
- DECODE: only the harvested dumps were searched, not the live site.

## What is left

- The inventaires sommaires of departmental archives, communes and hospitals: about 140 files were not downloaded and not read.
- The ciphered POLKA letters that *have* a decipherment (about 1,550): not leads, but they give keys for most of section 2.
- The Besançon Mémoire vive images, by browser, after the user accepts the terms.
- Not tried: Johan de Witt and other Huygens databases; Deutsche Digitale Bibliothek and Archivportal-D for 1914-1950;
  archives-online.org (Switzerland); State Archives of Belgium search; Luxembourg.
