# Lane print5: printed letter editions on archive.org (24 Dec 2026)

Claude Opus 5.6 swarm, lane print5. The only host used was archive.org: advancedsearch, the full-text search
endpoint, `_djvu.txt` OCR and page images (`/download/<id>/page/n<N>_w1000.jpg`). No web.archive.org, no HathiTrust,
no Google Books. The only other source was a few WebSearch queries for prior art.

## Rule of 24 Dec (vet only)

The coordinator's rule arrived mid-task: no solving, and no keys recovered from clear counterparts. **No find was
solved or attacked, before or after the rule.** No key was tried on any record. The records below were vetted only:
page image, editors' notes, later volumes, held keys and prior art.

## Terms and conduct

- `https://archive.org/robots.txt` was read. It disallows only `/control/` and `/report/`, and no route used here
  falls under either. `/about/terms` came back as a 2.4 KB script shell with no text, so the terms page was not
  read (print3 and print4 got the same result).
- There was one requesting process (worker.py). A lock file held requests at least 3.5 s apart, with a plain
  generic User-Agent (`archive-research-script/1.0`). A STOP rule was set for any 403, 429 or challenge.
- **Blocks: none.** There were no 403s, 429s or challenges. The logged status codes (the log covers the second
  half of the run, 451 requests) were 356 × 200, 65 × 400, 25 × 404, 3 × 500 and 2 × 401:
  - All the 400s came from the full-text search backend. About two thirds of the phrase queries failed this way.
  - The 404s are Gutenberg-style items that have no djvu.txt.
  - The 401s are lending-library items: `lettersofcourtof0000jdmf` (Ford, *Letters of the court of John III*, 1933,
    relevant to Portugal) and `bwb_W9-AVG-312`. They were left alone, with no login.
- Downloads were kept in the scratchpad (`h4_print5/`) and deleted at the end. No AN, Gallica, Persée, PARES or
  closed host was touched.

## Units read (OCR scanned by number-run, letter-group and editor-cue detectors)

The lane read about 175 new volumes, skipping some 6,500 ids that the print1-print4 lanes had already read. The
series:

- **Portugal:** Corpo diplomatico portuguez I-XV (acaduoft scans).
- **France:**
  - Fourquevaux; Pellicier; the *Dépêches des ambassadeurs milanais* (Mandrot); Gingins; *Négociations avec la
    Toscane* I-VI (Desjardins).
  - Weiss, *Papiers d'État de Granvelle*; *Lettres missives de Henri IV* I-III; Duplessis-Mornay, Mémoires et
    correspondance.
  - Zeller, *La minorité de Louis XIII*; *Inventaire des archives Farnésiennes*; *Bulletin historique* 1894;
    *Annuaire-bulletin SHF* 1921.
- **England and Scotland:**
  - HMC Salisbury (Hatfield) calendar, about 30 volumes; HMC Bath III (Prior papers).
  - HMC Portland I, III, IV and VII (Welbeck); HMC Buccleuch; other HMC reports (Mar and Kellie, Downshire, part).
  - CSP Domestic 1655-6 and 1659; CSP Scotland (Bain, Boyd); Jerviswood correspondence; James VI-Cecil
    correspondence.
- **Other:** the Tököly napló; Lettere di principi; Serristori legazioni; Gutierre Gomez de Fuensalida;
  Guillén de San Clemente.

The full list was in `units_read.txt` in this folder.

Full-text phrases were run in French, English, Italian, Spanish, Portuguese, Dutch, German, Hungarian and Danish.
Examples: "passage chiffré", "non déchiffré", "undecyphered", "lines in cipher", "tratto in cifra", "não entendemos
esta cifra", "volgen cijfers", "titkos jegyekkel". About 60% returned HTTP 400, an archive.org backend failure and
not a block.

## Results

**ready.json: 2 records.**

1. **Diogo da Silva to João III, Trent, 31 March 1552** (ANTT Gaveta 2, maço 5, n.º 48).
   - The print has 28 number groups. The editors' note reads: "Por nenhuma das cifras que conhecemos podemos
     traduzir".
2. **D. Afonso de Lencastre, comendador-mor, ambassador in Rome, to João III, 18 Nov 1553 and 10 Jan 1554**
   (ANTT Corpo Cronológico I-91-48 and I-91-84).
   - There are four passages, about 750 digits. The editors' notes read "Não percebemos esta cifra" and
     "Não entendemos esta cifra".
   - In the same letters the editors print other passages deciphered, so they had one Lencastre key and this
     cipher is a different one.
   - The two letters are kept in one record because they share groups. Both are listed in messages.json.
   - Doc. 84: the source note on p. 311 closes the cipher letter that begins on p. 305 (signed "de Roma a x de
     janeiro"). Another letter of the same date begins after it.

**held.json: 6 items.**

- The Guicciardini-Essex 1597 cipher: HMC Salisbury VII's Appendix prints a clear copy of the same letter.
- The Marcilly 1652 letters: the cipher is not printed and the shelfmark is not exact.
- Jerviswood: printed with readings.
- Foscarini 1611 and the Congress of Vienna police note: no ciphertext.
- The Toscane notes: single names only.

**attach.json: empty.**

## Duplicates found in catalogue

- HMC Bath III, Prior to Vernon, 15 Oct 1698, numbers partly decoded by the editor: this is catalogue 8705.
- CSP Dom 1655-6 and 1659, the "italics are cyphers, undecyphered" intercepts: already catalogued (907, 978-985,
  970, 972, 906, 10714, 1144).
- Salisbury IV p. 484, "Letter in cipher … 28 Feb 1594. Undeciphered": the calendar prints no ciphertext, so it was
  not kept.
- Portland I (Welbeck): the editor states that he recovered the key, so the cipher is read in print.

## Prior art checks run

- The local DECODE dumps in `research/catalogue_harvest/decode` were grepped for Lencastre, Alencastre, Diogo da
  Silva, Guicciardini, Torre do Tombo and Essex. There were no hits for these letters.
- catalogue.json, leads.json and print3/print4 were grepped. There were no matches for any of the three
  Corpo/Hatfield finds.
- WebSearch was run three times (Lencastre cipher; Corpo diplomatico Trent 1552; Guicciardini Essex 1597). The
  Guicciardini search turned up the BHO calendar text with the clear Appendix copy. The other two found nothing on
  these ciphers.
- **Cryptiana/Tomokiyo: not checked** (no local mirror found).

## Left

- The queue that was not fetched: 255 volumes and 425 full-text phrases. They were left because of the time cap,
  not because of a block. The volumes include:
  - CSP Carew, Sadler, Hardwicke Miscellaneous State Papers, Winwood Memorials, Mémoires de Condé, Lettres de Louis
    XIV, Mornay vols 2-12, Gairdner Letters and Papers, Thorpe CSP Scotland, the remaining HMC volumes, CSP
    Venetian, Spanish and Foreign, and Avaux.
- To do on the two ready records:
  - Look in the Torre do Tombo for the original sheets and a second Lencastre key.
  - Check Cryptiana.
  - Check Ford's *Letters of the court of John III*, which is on archive.org only as a lending item.

## Second reader (24 Dec 2026)

Both records checked against the page images at 2000 px (verified.json). Corrections: da Silva has 27 groups and 142
digits; Lencastre has 835 digits, and the groups the two Lencastre letters share are 53, 88, 161012, 174, 76 and 32
(3412, 1724 and 15172234 recur only within the 10 Jan letter). Only the 10 Jan 1554 and 11 Nov 1553 letters carry
italic passages that were read; the 18 Nov letter has none, and the note does not say who deciphered the italics.
DigitArq was not opened; search results show item records for Corpo Cronológico I-91. Cryptiana: two domain-limited
searches, no results. Downloads deleted.
