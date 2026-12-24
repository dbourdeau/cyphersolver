# Lane print_runs, hunt of 23 Dec 2026

Host: archive.org only (`/download/<id>/<id>_djvu.txt`, `/download/<id>/page/n<N>_w<W>.jpg`, `metadata`, `advancedsearch`).
A plain generic User-Agent. One request at a time, 3 s or more apart, through a single lock shared by every process the lane ran.
There was no 403, no 429 and no bot check. Six requests returned HTTP 500 (`guerradelpacfic02uribgoog`, `mediaciondelose00logagoog`,
`lettresducardina03maza`, `sc_0001326967_00000001739289`, `journalduneinfi00crogoog`) or a reset connection (`bub_gb_45nz_E90uqsC`), and
none was retried. robots.txt blocks only `/control/` and `/report/`. web.archive.org was not used.

## Answer for lane bnf_whole: Richelieu to du Tour, March 1617

The letter is in Avenel, but in **vol. VII**, not vol. I: no. XXVIII, pp. 355-357, dated **1 March 1617** and printed from "fr. 20651 fol. 101,
original" (archive.org `lettresinstructi07richuoft`, page image n363 = p. 356 opened). The figures are printed but **not deciphered**. Avenel's
note 3, p. 356, says: "Je n'ai point trouvé le chiffre de Richelieu avec le baron du Tour." Vol. I has du Tour only at p. 347, in another letter.
The VII index entries for du Tour (pp. 339, 343, 348, 355, 369, 918, 922) were read, and none of them gives the key. The errata of vols VII-VIII
were not read in the first pass; the second reader found nothing on this letter in the errata of VIII. The bnf_whole PENDING hold can therefore become an open entry. It is staged here as `ready.json` [2], with the print as a second
witness: the print's 42 figures agree with the bnf_whole transcription.

## Results

- `ready.json`, 4 records after the second reading (`verified.json`):
  - Paul I to S. R. Vorontsov, 1799: 393 code groups, the best find.
  - Morkov to S. R. Vorontsov, Paris, 11 Nov 1803: a tail of 81 groups, perhaps padding, after an interlinear-deciphered body.
  - Richelieu to du Tour, 1617: 42 figures.
  - Prince Maurice to Rupert, 1645, 93 figures: on Cryptiana's unsolved list. It is in `targets/rupert` as #5 but has no catalogue entry.
- `messages.json`: a transcription for each of the five.
- `attach.json`: catalogue **11842**. The Beverningk-Nieupoort key was recovered here from Birch's gloss in Thurloe I. It reads the 11842
  postscript ("50 15 12 49 16 52" = *secret*) and four sibling messages printed in Thurloe I.
- `held.json`, 16 items: printed decipherments, and keys recovered or tested here. Four are worth a target and write-up:
  - The "Honored Father" intercept, London, July 1653 (Thurloe I pp. 367-369; alphabetical homophonic key, about 290 numbers).
  - James III / John Hay to Admiral Gordon, 1725-27 (Red Book of Grandtully II): key recovered, and no. 345 is the clear text of no. 346.
  - Sobieski to Marie-Casimire, 19 Nov 1683 and 4 Sept 1684: read by the second reader, partly from context.
  - Armanni, Cologne, 1642-44 (Archivio storico italiano), read by hand.
- **Lead 1255** (Stouppe to Tarente) is deciphered in print: Thurloe II p. 566 has "Decyphered thus". **Lead 1256**: the Thurloe V-VI letters of
  Pawley, Mountagu and Blank Marshall that were seen here are interlined in print.

## Method

1. The finder ran over every text already on disk: `scratchpad/print`, `print2`, `inv/txt` and `inv_ed`, 5,880 texts. It looks for:
   - runs of 8 or more numbers, after removing ascending runs, page and index lists, dates, sums, prices and Roman numerals;
   - runs of 4- and 5-figure groups;
   - mixed letter and number groups;
   - runs of nonsense letter groups;
   - lines of dots near a footnote about a cipher.

   Hit counts: 45,927 number runs, 1,166 runs of 4-5-figure groups, 21,154 mixed, 6,586 letter-group runs and 486 dot lines. These were
   scored for context and grouped by volume (489 volumes over threshold). The top volumes and the not-yet-seen tail were read in context.
   The letter and dot hits were all OCR leaders or printed puzzles with their keys.
2. 303 new volumes were fetched from a prioritised list of 1,012 (`sel2.json`, and `sel3.json` for the last pass). The finder ran over all of
   them. The groups that arrived:
   - Archivo Santander I-XVII;
   - the War of the Pacific and Paraguayan War sets;
   - Balmaceda;
   - Mazarin's letters;
   - the Dreyfus trial and revision volumes;
   - the 1870-71 "Défense nationale" enquiry;
   - Münster and Jeannin negotiations;
   - Levant;
   - the Nicholas Papers I-IV;
   - Catherine de Médicis I-X;
   - Henri IV's Lettres missives;
   - Corpo diplomatico portuguez;
   - Winwood's Memorials I-III and Cabala.
3. Read in full for cipher passages (every number run of 12 or more, in context):
   - Thurloe State Papers I-VII: `collectionofstat01thur`, `bim_..._1742_3`, `_1742_4`, `collectionofstat05thur`, `collectionofstat06thur`,
     `_1742_7`, `10213702bsb`, `10213704bsb`, `10213707bsb`.
   - Arkhiv Vorontsova kn. 18, 20 and 28.
   - Red Book of Grandtully II.
   - Warburton III.

   Almost all Thurloe cipher is interlined by Birch. The exceptions are in held.json and attach.json.
4. Vetting for each find used:
   - `known.py`;
   - the repo DECODE dumps;
   - the cached Cryptiana and Lasry material;
   - the edition's notes, index and neighbouring pages;
   - one or two web searches naming the correspondents.

   Tomokiyo's article "Codes and Ciphers of Thurloe's Agents" is known only from a web search result. It was **not checked**, and the
   1653 "Honored Father" intercept and the Grandtully letters may be in it.

## Page images opened

| Volume | Pages (n) |
|---|---|
| `arhivknjazjavorontsovakn28pismarussk69` | n214, n216, n227-n229 |
| `arhivknjazjavorontsovakn20bumagigrafo65` | n188-n190 |
| `actahistoricare11ulangoog` | n590-n591 |
| `lettresinstructi07richuoft` | n363-n364 |
| `felixdesportese00barb` | n374-n376 |
| `collectionofstat01thur` | n384 |
| `ArchivioStoricoItaliano4s15` | n30 |
| `rikskanslerenax00styfgoog` | n830-n832 |
| `archivesouco01sup00groe` | n180 |

## Not done, left open

- **Unfetched ids:**
  - 752 of `sel2.json`: US Navy Official Records (190), Civil War Official Records, CSP, Soriano, Quadro elementar, Madison, Southern history,
    García documentos, Argentine documents, Monroe, Blanco, Jefferson, Canadian archives and others.
  - The tail of `sel3.json`, stopped when the lane ended.

  These are the next units to take.
- **Not checked:**
  - Kukulski's edition of Sobieski's letters.
  - Catalogue 2797 (Beverning to Newport, "part in code"), which may be in the 11842 key.
  - The full 29 groups of 11842 against the key (only the first six are in the record).
  - The HMC Weston Underwood postscript of 10 groups.
- **Not counted as entries:** the Thurloe "Honored Father" and Grandtully systems. They are read with keys recovered here, and should become
  targets rather than catalogue entries.

## Breaches

None known. Downloads went to the scratchpad only. The lane ran at most two processes of its own: the downloader, plus the finder or a
solver. They were stopped by PID: 40108, 36884, 19528, 443693, 448738, and 451794 (the last downloader) at the end. Of `sel3.json`, 43 volumes were fetched (Winwood, Cabala and others; nothing new) before it was stopped. Own downloads were deleted at the end. Nothing was written outside this
folder.
