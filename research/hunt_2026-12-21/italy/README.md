# Lane italy: Italian item-level inventories

21 December 2026, Claude Opus 5.6 swarm. All records are known only from an archive description
that states the cipher: **none has a scan that was opened**. Counts at the close: ready 42 (all not online), held 43. No key was tested on any item.

## 1. Archivio di Stato di Napoli, database (Arianna4View)

`banchedati-archiviodistatonapoli.it`, through the site's own query interface, one request every 2-3 s. 287 distinct records.

| Term | Hits | Term | Hits | Term | Hits |
|---|---|---|---|---|---|
| cifra | 159 | cifrata | 103 | lettera in cifra | 83 |
| cifre | 76 | cifrati | 10 | cifrate | 3 |
| cifrato | 4 | cifrario | 3 | cifrari | 8 |
| en cifra | 134 | zifera | 10 | cifera | 9 |
| decifrata | 2 | decifrato | 1 | indecifrabile | 8 |
| telegrammi cifrati | 3 | crittografia | 1 | | |

No hits: deciferata, decifrazione, diciferato, telegramma cifrato, dispaccio cifrato, ciffra, caratteri segreti, alfabeto segreto,
inchiostro simpatico.

**Farnese letters, boxes 260-262 (14 records).** Item-level descriptions such as "Lettera cifrata".

Read this before trusting them. The database sometimes notes a decipherment ("codifica"), but its silence proves nothing:
Roaf's edition of Cavalcanti (1967, seen in snippets) reports contemporary decipherments at 261.2 c. 153 and 261.4 c. 265 that
the database does not mention. So the leaves on either side of every candidate were checked. Letters with an unsigned sheet or
"avvisi" of about the same date beside them are held. The letters that passed can still have a decipherment nobody recorded.

Excluded: items with "codifica" (262.2 cc. 144-148; 262.5 cc. 452-457, 571-573, 602-603; 262.6 cc. 642-644, 686-689, 698-700).
They are the best key sources for the ready letters. Cavalcanti's letters, about 30, are held because Roaf prints them.

**Farnese papers of 1711-1719 (2 records).** Alberoni.

**Archivio Borbone (14 records, moved to held by the coordinator).** The queen's cipher volumes 94-95, one record per correspondent; Francesco II, bundles 1158, 1159,
1228, 1523. The sweep of 7 December saw all of these but 1523 and did not promote them, because decipherments could not be ruled out.
Nothing new settles that. They are entered on the wording ("in cifra", "in massima parte cifrati") and on the inventory's note
"Decifrata", which it attaches to bundle 93 only. Bundle 93 is held.

**Ministero degli Affari Esteri (10 records).** Bundles 354, 1982, 6814, 6819, 6835, 6842, 6852, 6856, 6872 (two correspondents).
Excluded: 1, 1037, 2308-2338 (cipher filed with clear text, or already catalogued), 4713-4727 and Borbone 1664-1670 (keys).
Seen, not entered and not in `held.json`, because the wording does not show ciphertext: Esteri 966, 4801, 4802, 6869; Polizia 447;
Polizia Gabinetto 1720; Questura 53; Colosimo 81.

## 2. Lombardy

`lombardiarchivi.servizirl.it`: cifrata 1, cifrato 7, cifrate 3, cifrati 7, in cifra 2, cifrario 115, cifrari 15. Ready: Archinto 75/8 and
the Bonduri cipher letter. Lombardia Beni Culturali: cifra 59, others 0 or 1, nothing itemised.

## 3. Parliament and Lazio'900

- Senate: cifrato 10, cifrati 1, cifrate 1, in cifra 3, cifrario 9, decifrato 6, decifrata 79, decifrare 5, decifrazione 11, indecifrabile 24.
  Vacca to Giolitti, 8 April 1921, "cifrato": the scan is a clear copy. Cefaly to Ventura, 1899-1904: all 14 PDFs viewed, only two syllable
  keys and plain letters.
- Chamber: cifrato 2, cifrata 4, cifrati 2, cifrate 1, cifrario 1, decifrata 3. Giuriati papers held. A telegram of 1880 has its translation;
  one of 26 March 1893 is a clear copy.
- Lazio'900: cifrato 5, in cifra 1, crittografico 1, crittogramma 1, linguaggio convenzionale 2, codice segreto 1. Ready: the Paternò telegram of 1913.
  Held: the Fiume cryptograms of 1920-22.
- IBC (Emilia-Romagna): 0.

## 4. PDF inventories of state archives

The `*.cultura.gov.it` hosts did not answer, so the PDFs were taken from the Wayback Machine, converted to text and searched for
`cifrat-`, `in cifr-`, `zifr-`, `ziffr-`, `crittogr-`. The run was stopped after 372 PDFs: Ferrara, Lucca, Parma, Mantua, most of
the selected Milan files and most of Florence. Some of these are image-only and gave no text, so a missing hit means little for them.

- **Parma, Epistolario scelto (inv. 62):** Annibale Caro, 12 August 1553, "copia cifrata". Ready, and the best find here. Two siblings are marked with
  transcriptions and are key routes: Duke of Parma, 20 April 1553; Ferdinando Gonzaga, 21 January 1550.
- **Parma, Dono Mori:** Bocchini telegram of 1929, held.
- **Parma, Casa e Corte farnesiana and borbonica:** folders of cipher keys, 16th-18th century. Not opened.
- **Milan, Potenze sovrane (VS 2-1):** five cipher items, all already catalogued (4413-4417). Miscellanea storica: box labels only, held.
- **Florence, Miscellanea medicea, part I:** ready 109/I cc. 174-191, 126/4, 126/14 (with its key). The 6 December sweep had taken 4284, 4444, 4446 and 4447
  from this inventory. Dropped because a decipherment is stated: 5/1, 35/12, 36/4, 95/15, 95/84, 126 (Carafa memoirs), 126/21 (two), 164/14, 174/32.
- **Florence, Carteggio universale of Cosimo I, vols IX, XI, XVI, XVII:** the filze not on PAD, listed as not opened by the November sweep. Ready: 470 c. 409;
  475 c. 184; 639 cc. 28-29; 644 c. 450; 644 c. 461; 652 c. 19; 656 c. 217. Notes were matched to entries on the rendered page, because the extracted text
  order is wrong in places. Held: 494 (Bartoli).
- **Florence, Acquisti e doni:** d'Elci papers of 1609-1624; the inventory says almost all are deciphered. Held or dropped.
- Genoa, Turin, Siena, Cremona, Pavia, Piacenza: not reached, no file read.

## 5. What was checked, and what was not

- Prior art: `known.py`, the cached DECODE harvest (not the live site), Tomokiyo's `unsolved.htm` as of 21 December, the Google Books feed, and web
  searches for the main names only. Lasry's publications were not searched beyond this repository. ww1ciphers.com does not apply: nothing is from 1914-19.
- Searched in full text: Romier, Les origines politiques des guerres de religion (both volumes).
- **Not opened:** Roaf's Cavalcanti (only snippets); Greco's Caro; Tanucci's Epistolario; Zazo 1940; Castagnoli and Bourgeois on Alberoni;
  the Nuntiaturberichte. Roaf comes first: she prints a cipher used by several of these agents.

## 6. Blocks

- `*.cultura.gov.it`, metarchivi, Intesa Sanpaolo, the Bologna archive portal, Istoreto, Fondazione 1563, inventari-san, Vittoriale: no answer by script.
- Google's `googleapis` host gave 429 and was dropped. The Macerata repository gave 403 and was dropped.
- Archivi Nazionali: its terms forbid automated collection, so it was not harvested.
- Archivio Borbone inventory, volume II: the download was truncated.

## 7. What is left

- Florence and Genoa: see the list at the end of this file.
- Florence, Cosimo I: filze 541 A, 547, 558, 568, 572, 611 and 617 from the November list were not matched to an entry (vols XIV and XV were not found).
- About 570 selected state-archive PDFs on the Wayback Machine, above all the other 60 for Genoa, Cremona, Pavia and Piacenza.
- Not tried: Trentino (its robots file asks for 10 s between requests), Venice and Bologna PDFs, other Arianna databases, army (USSME) and navy
  archives, Museo Centrale del Risorgimento, Archivi Nazionali by hand.
- One visit or order at Naples would settle most of this lane: Farnese 260-262, Borbone 94-95 and the Esteri bundles are in one building with their keys.

## Coordinator review, 21 Dec 2026
All 14 Archivio Borbone records moved to held: bundle-level wording, no individual letters, decipherments not ruled out. 40 stay ready.

## robots.txt, 21 Dec 2026

robots.txt was read only after the first round. Daniel then decided that it does not stop this sweep and that records already found are kept.
28 records were in `pending_route.json` for part of the evening and are back in `ready.json` unchanged; that file is now empty.

- **Disallow the paths used:** Google (`/books/`, `/books?*q=`: the Books feed behind the literature checks, and two pages opened in the browser);
  Arcadia, Roma Tre (`/discover`, `/simple-search`: one request each, no record cites it).
- **Allow them:** archive.org, core.ac.uk, dspace.umh.es, revistas.um.es, webges.uv.es, lazio900.it, regione.toscana.it, lombardiarchivi,
  lombardiabeniculturali.it, IBC Emilia-Romagna. cultura.trentino.it asks for 10 s between requests and was not swept.
- **Have none:** web.archive.org, the Naples database, Camera, both Senate hosts, googleapis.com, cryptiana.

## Second round, 21 Dec 2026: Florence and Genoa

**Florence, Carteggio universale of Cosimo I**

| Volume | Filze | Cipher notes | Result |
|---|---|---|---|
| X | 476-488A | 4 | Ready: 484, cc. 231-233 (Grifoni). Out: one letter in code with its decipherment attached, one deciphered between the lines, and Delfino, Vienna, 17 Nov 1560 (cc. 108-109), whose clear text is followed by its cipher: a key source |
| XII | 500-514 | 502 and 508 | Both already in the catalogue (10912, 10913); 503A c. 1219 is a deciphered message |
| XIII | 515-529A | 1 | Ready: 529 A, c. 826 (Pigna) |

Notes were matched to entries on the page image. The volumes for filze 330-460 (I, III, IV, V, VIII) were not reworked: the November sweeps opened the
images of every item they mark. Literature searches were added to the records for 470, 639 and 644 c. 461, which had only in-repository checks.

**Roaf's Cavalcanti.** Still not opened. Google Books answered with 429 and a CAPTCHA, HathiTrust with a Cloudflare check, the Campitelli thesis at Roma Tre
with a server error; archive.org has no full text of it. The part of her table of contents seen in a Google snippet lists letters written by Cavalcanti, some of
them to Pietro Magno and to the duke. None of the 14 Farnese letters was found printed in clear, so none was moved; that is not proof that none is.
The old Naples site, whose item records still show in web search, describes Pico, Monterchi and Magno in the same words as the database.

**Genoa.** 26 of 86 selected inventories came through. The only cipher wording is two "alfabeto in cifre" in no. 47 (Finale), one of them of 1731: keys, not letters.
The Genoese key collection is Archivio Segreto 2716. Nothing ready, nothing held. The files that matter most were not read (list below).

**Florence, not read:** Francesco I vols II and III and Miscellanea medicea II and III. The archive's host resets the connection for scripts and for the browser.

**Blocks this round.** From about 20:45 the Wayback Machine dropped nearly every connection (no 403 or 429); the run was stopped after repeated tries.
Google: 429 and CAPTCHA, not touched. HathiTrust: 403. Arcadia: 500.

**Left, in this order**
1. Miscellanea medicea III (451-730): `https://web.archive.org/web/20231129175404id_/https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/56a0a6d3a9ee1.pdf`.
   Vol. II (Strumenti 186) is on the same publisher's site.
2. Francesco I vol. III (filze 731-764): `mdp_cu_inventario_francescoI_3.pdf` on the Florence host. Search extracts show it marks cipher and says when it is deciphered.
3. Genoa, on the Wayback Machine: 32 Buste Paesi, 34 Archivio Segreto, 31 Trattati, 42 and 10 Manoscritti, 33 (family papers), 40 Gabinetto 1879-1945,
   58 Politicorum, `diplomatici_e_consoli.pdf`.
4. Roaf's Cavalcanti in a library: check the 14 Farnese letters against it.
