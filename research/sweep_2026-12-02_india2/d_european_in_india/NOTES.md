# d_european_in_india (2 Dec 2026): non-British European powers in India

Result: 4 candidate rows, 5 key leads. No browser used.

## Already held (checked first)
- Dutch: `research/nationaal_archief` (VOC "cijfer" hits = stationery, closed 26 Oct); `sweep_2026-11-14_africa_dutch_nordic` listed four Asian VOC HTR hits and opened none as rows. I opened all four plus four more (below).
- Portuguese: `torre_do_tombo`, `sweep_2026-11-14_africa_portugal` (AHU harvest, `hits_AHU.jsonl`; all AHU India hits are keys/administration).
- French: `central_archives` (Dupleix letter-book, removed 2 Nov: "not enciphered"), `calames_biblissima` (Montigny to Baudouin 22 Dec 1781, now catalogue.json), leads.json 1966 and the ANOM E/3749 Dupleix copy letters. Furber's Dupleix typescript already read.
- Jesuit Goa letter-book (BNP Pombalina, Manuel da Silva to Barredo 1749) and the Goa Vedor da Fazenda copybook (BNP Cod. 2356) are already catalogue entries.

## Routes that worked
- **Nationaal Archief VOC full-text (HTR) search**: `https://zvt.nationaalarchief.nl/api/search/eads/1.04.02?q=<term>&page=N&rows=100`. Results carry the HTR snippet and the scan filename (`NL-HaNA_1.04.02_<inv>_<scan>`), so a hit can be located at once. Scan list and IIIF: `.../api/eads/1.04.02/clevels/<inv>`. Phrase search with quotes works. Script `voc.py` (output `raw/voc_hits.jsonl`). Spelling matters: the VOC writes cijffer/cyffer/ciffer.
- DigitArq `/api/docs/search?query=` across all archives (script `dq.py`), IA full text with `identifier:` (script `fts.py`). IA text files with a name other than `<id>_djvu.txt` (e.g. Hatalkar's French Records) must be taken from `/metadata/<id>/files`.

## Queries and hits
- VOC 1.04.02 HTR, 55 terms/phrases: "in cijffer" 13 (12 kept after dropping stationery), cijffer letteren 1, cijffer schrift 1, in cyffer 1, in cijfer 3, gecijffert 12 (all "to count on", not cipher), gecijfferd 4, met cijffer 4, decifreren 11 (all "to describe"), ontcijffert 4, cyffer 44, ciffer 34, cijffer-schrift 12, gedecifreerd 2, Peerenat 1, Lorrendraaijer 7; zero for cijferbrief, sleutel van het cijffer, geheim schrift, dechiffreeren, ontcijfferd, in chiffre/en chiffre, cijfferschrift.
- Opened as images (scan number): 8922/169, 8772/389, 8595/83, 8921/732, 8878/864, 8765/1197, 9452/247, 7603/116.
- NA 2.05.290 (Dutch representation in New Delhi 1922-54): 6 terms, 0 hits.
- DigitArq ALL: about 30 India-word queries (cifra Goa, vice-rei, Índia, Macau, Ceilão, Ormuz, Malaca, Diu, Cochim, Bengala, carta em cifra, carta cifrada ...): only key/administration items (see below).
- IA full text: about 25 queries (French "lettre chiffrée", "en chiffres" Dupleix/Bussy, Documenta Indica "cifra", Assentos do Conselho do Estado, Letters Received etc.).
- Books grepped whole (djvu text): Letters Received by the EIC vols 1, 3, 4, 5, 6 (ids lettersreceivedb01east, b03east, b04east, 02danvgoog, b06east, 00danvgoog), Roe's Embassy (2 vols), Hedges' Diary (3 vols), Hatalkar's French Records I-II, III-IV, V-VI, VII, IX.

## Rows kept (candidates.json)
1. Hume (Ostend Company) to Capt. Peerenat, in cipher, 1730/1732-33, VOC 1.04.02 inv. 8772 scan 389 and inv. 8765 scan 1197 (cipher text itself unseen; may not survive).
2-3. Montigny (Poona) to Warnet 19 Jul 1783 and to Baudouin 15 Apr 1783: "(in cipher)" and blanks in Hatalkar's translation; siblings of the catalogue entry on Montigny to Baudouin 22 Dec 1781; "C2 163 f. 114-115v / 150-151" as the editor cites them.
4. A Pondicherry letter of 1777 in Hatalkar vols I-II, "the missing portion is in ciphers" (sender and date unconfirmed).

## Excluded: read or not a cipher
- **Kopal/Dinnissen, VOC Ceylon to Heren XVII, 1674 (Ramanacoil)**: read and published (HistoCrypt 2021), DECODE R1564. Not a lead.
- **Timor/Lifau 29 Sep 1703, Antonio Coelho Guerreiro to Pedro II**, AHU CU 083 cx. 1 doc. 15 (PT/AHU/CU/083/0001/00015): "parte desta carta está em cifra, anexa outra carta com a tradução": clear translation filed with it; Timor is also outside the area.
- **VOC Ceylon 1706-07, French envoy La Nerolle's letter to Governor Simons** (inv. 8595 scan 83; inv. 8921 scan 732; inv. 8922 scan 169, hearing of Colandean Ignatio with a letter "in cijffer letters"): the Dutch deciphered it and sent the deciphered note with a translation ("met zijn translaat in copij"). Read by the Dutch; the cipher original was not seen. Key lead (see key_leads.json). A next pass could page the enclosures of inv. 8921/8595/8922 for the cipher original.
- VOC inv. 8878 scan 864 ("verscheyde cyffer getallen", Coromandel 1740): numbers, not cipher. Inv. 9452 scan 247 ("twee differente cijffer letters", Malabar 1755-57): the figures on forged ordonnance notes. Inv. 7603 scan 116 (Batavia 1783-84: a period "in cijffer schrift" in a letter of the Heren XVII, key not yet received, note kept): the cipher is not copied there; Indonesia, outside the area. Other kept hits ("a nul in de cijffer", "in cijffer" = in figures) are arithmetic.
- Letters Received by the EIC (1602-17): the cipher passages printed are deciphered in the margin (vol. 4 no. ~200, cipher as in vol. 2 no. 174) or are Persia/Japan/Java items (Connock at Ispahan and Jacatra, Cock from Japan). Roe's Embassy: "cypher" = Court characters, official codes, not ciphertext. Hedges: "cypher" = arithmetic zero.
- Hatalkar vol. I-II no. 44 and vol. III-IV: Anquetil (Surat consul) letter in cipher to Montigny is translated (read). The letter in cipher from the French Minister to Montigny, seized in Bombay with M. Demonecrif's papers in 1778, is described only; the English never found the key. **Series-level lead**: it may sit in the Bombay Secret and Political Proceedings or in IOR/H or the Hastings/Goddard papers (another agent's area).
- AHU: Consultas of 1644 (CU 034 cx. 211 docs 15 and 28: Goa town council asks for a "cifra"; Viceroy Conde de Aveiras asks about a new cifra) are key supply, no ciphertext.
- ANTT "cifa" (pitch) records at Ormuz: noise.

## Series-level leads (not rows)
- AHU Conselho Ultramarino Índia series (`PT/AHU/CU/034`, `/083`): only the two key consultas above carry the word.
- DigitArq for the Estado da Índia gave no "carta em cifra" or "em cifra" for 1500-1900 beyond the Timor letter.
- Danish: Rigsarkivet Chiffernøgler 1798 and the East India keys (key_leads.json).
- "Letters Received" and "English Factories": the 1618-69 Foster calendar volumes on IA are DLI scans with no djvu text (ids dli.csl.*, in.ernet.dli.2015.*); the identifier-scoped full-text search gave 0 for cipher in each, which proves nothing for those volumes. Only englishfactories03fost has OCR (1 hit: "reduced the Emperor to a cipher"). Not searched properly: EF vols 1618-69 by OCR, Letters Received vol. 2.

## Not searched, and why
- Sri Lanka National Archives Dutch records: no online catalogue found. needs browser: https://www.nationalarchives.gov.lk/ (finding aids).
- ANOM (Aix) and BnF (NAF 9145-9195 Dupleix papers, Indes orientales): ANOM caomec2 timed out (HTTP 000), FranceArchives answers a JS/cookie shell. needs browser: https://francearchives.gouv.fr/fr/search?q=chiffre+Pondich%C3%A9ry (publisher Archives nationales d'outre-mer; also terms chiffré, en chiffres, Bussy, Lally, Law, Suffren, Chandernagor, Mahé, Ile de France), https://archivesetmanuscrits.bnf.fr (NAF 9145-9195).
- Rigsarkivet Tranquebar archive (cs.rigsarkivet.dk, failed from here in the 14 Nov sweep too): needs browser.
- Propaganda Fide (APF SOCG/SC Indie), ARSI Goa and Malabar letter-books, Historical Archives of Goa (Panaji), Biblioteca da Ajuda, Arquivo Histórico Ultramarino "Índia" beyond the digitarq descriptions: no online item search; the Jesuit Mughal-mission letters in Documenta Indica and Guerreiro/Du Jarric are printed and were not read.
- Armenian/Julfa and Jewish (Cochin) networks, the Spanish/Philippine link (PARES, 429 at times): not run.
- Dutch: VOC Ceylon inventories at the Sri Lanka archive; the NA "Hoge Regering Batavia" volumes beyond 1.04.02; Delpher not searched.
- French printed series: Correspondance du Conseil supérieur de Pondichéry (4 vols) only searched with identifier-scoped queries (hit: letters "en chiffre" from the Company, vol. 2, no ciphertext); Lettres de Dupleix, Cultru not found on IA by title.
- Tomokiyo's list and GL.htm were not fetched in this pass; every row's prior_art says so.

## Next pass
The best untouched lead is the cipher original behind the 1706-07 Ceylon decipherment (enclosures of inv. 8595, 8921, 8922) and the Bombay seizure of 1778. For the French Records, the French originals (the editor's "C2 163/166/148") are the real target; the Montigny group already has one catalogue entry.
