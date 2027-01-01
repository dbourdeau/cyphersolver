# Five code telegrams from Viana do Castelo, Chaves and Vila Real to the Minister of the Interior, June 1911

Status: read in part. 110 of 115 code groups (95.7%) by the strict count: groups that need a corrected figure, doubtful figures and open groups are holes.
Key state: recovered. A printed code book of 1890 and one page rule.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11999, one key. Solved by Jacob Houtrouw (issue #3695).

## The telegrams

In June 1911 the royalists of Paiva Couceiro were gathering in Galicia. The civil governors of the north report to António José de Almeida, then Minister of the Interior.

| Record | Catalogue | PT/MPR/AAJA | Date | Route | Groups read | State | Texts |
|---|---|---|---|---|---|---|---|
| [56799](https://www.arquivo.museu.presidencia.pt/viewer?id=56799&recordType=Description) | 11999 | CX213/0063 | 27 June 1911 | Viana do Castelo → Lisbon | 31 of 31 | read | [Portuguese](readings/56799.md), [English](translations/56799.md) |
| [56784](https://www.arquivo.museu.presidencia.pt/viewer?id=56784&recordType=Description) | 11999 | CX213/0048 | 26 June 1911 | Chaves → Lisbon | 3 of 4 | read | [Portuguese](readings/56784.md), [English](translations/56784.md) |
| [56791](https://www.arquivo.museu.presidencia.pt/viewer?id=56791&recordType=Description) | 11999 | CX213/0055 | 29 June 1911 | Vila Real → Lisbon | 14 of 17 | read in part | [Portuguese](readings/56791.md), [English](translations/56791.md) |
| [56795](https://www.arquivo.museu.presidencia.pt/viewer?id=56795&recordType=Description) | 11999 | CX213/0059 | 19 June 1911 | Vila Real → Lisbon | 54 of 55 | read | [Portuguese](readings/56795.md), [English](translations/56795.md) |
| [56790](https://www.arquivo.museu.presidencia.pt/viewer?id=56790&recordType=Description) | 11999 | CX213/0054 | 30 June 1911 | Vila Real → Lisbon | 8 of 8 | read | [Portuguese](readings/56790.md), [English](translations/56790.md) |

The records are at the Museu da Presidência da República, Lisbon, Arquivo António José de Almeida.

## The key

The book is the *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC): 100 numbered lines on a page, words on pp. 1-214, places on pp. 217-238. The page heading is blank, so each office could number the pages as it liked.

Rule: line = d4 d1; page number = d5 d3 d2 (a four-digit group has no d3: line = d4 d1, page number = d5 d2). Page numbers 80 to 119 are printed pages 1 to 40 (number - 79); above, odd numbers only: printed page = (number - 249) / 2. For places the telegrams from Vila Real and Chaves add 2 to the printed page (the two divider leaves were not numbered); Viana do Castelo does not.

`key.tsv` has the 102 different groups as sent. `python decode.py --check` tests the rule on every row and counts.

## How the rule was found

Jacob Houtrouw: two glossed values of June 1911 (95633 conspirador; 85666 65186 Verin) gave the order of the figures, and three of the telegrams gave the page numbers. The rule was sealed (RFC 3161 stamp, 23:08:52 UTC, 24 December 2026) before the longest telegram, 56795, was looked up.

## How it was checked

- In the review the rule was run in a separate script: it gives the stated page and line for every row of the contributor's tables.
- 16 of the 101 different groups with a value stand on pages of the book that were opened in the review. All agree.
- In the held-back telegram 56795, 43 of the 44 groups not met before fit their place as printed (contributor's count). The place names fall in the pages of places: Orense, Braga, Chaves, Madrid, Lisboa, Montalegre.
- Two copies by separate AI readers agree on 113 of 115 code groups; the two others are 01423 (first figure under a pen stroke) and 07793 (half of the first figure printed), and both follow the second copy.
- **The scans were not opened by the maintainers.** The archive's robots.txt closes its viewer to scripts.

## Struck out on the tape

In 56799 three groups are struck out in ink: 83783 25393 27116, the syllables cou + cei + ro, Couceiro. They are the subject of the next verb. They are decoded but not counted.

## Who read it before

No earlier reading was found by the contributor. Two of the telegrams (56790, 56795) are marked "decifrado em papel aparte"; that paper has not been found.

## Transcription doubts

- 01423 (56795) - read: 01423; checked: decode (the contributor's AI readers saw the image, the project did not); the first figure is under a pen stroke, and the entry *Chegado* fits.
- 07793 (56790) - read: 07793; checked: decode (the contributor's AI readers saw the image, the project did not); half of the first figure is printed, and the entry *Cumplice* fits.
- 07525, 11485, 47765, 39099 - read: as sent, see Remaining gaps; checked: decode (image not seen by the project).

## Remaining gaps

- 56784: 39099 - blocker: illegible; the rule gives no page of the book
- 56791: 07525 - blocker: illegible; as sent "Official marinheiro"; 07625 "Parocho" fits; one figure
- 56791: 11485 - blocker: illegible; as sent "Montado"; 11845 is the full stop of the two other Vila Real telegrams; two figures exchanged (twice)
- 56795: 47765 - blocker: illegible; as sent "Pio"; 47755 "Pinhal" would give Fornos do Pinhal; a conjecture

## Escalation

- [x] siblings: The same book with other page rules: evora1913 (the same ministry in 1913), hintze1903, sabugosa1910, palma1916, rocha1916, guine1917, fazenda1917.
- [x] clear-pages: no reading on the sheets.
- [x] known-keys: the page rules of evora1913, hintze1903 and sabugosa1910 use the same book with other page orders.
- [x] print: the code book is in print; no edition of the telegrams was found by the contributor.
- [x] key-rebuild: the rule gives a page and a line to every group that is legible and in the book.
- [x] retry: the groups that make no sense as sent were tried with one figure changed; the likely words are given above or in the readings and are not counted.

## Provenance and licence

Transcription, page rule, tables, Portuguese readings and English translations: Jacob Houtrouw (TheLightningCount, writing as Jake Tschakka) with Claude Opus 5.6, [issue #3695](https://github.com/dbourdeau/cyphersolver/issues/3695), CC BY 4.0. Layout, `decode.py` and the strict count: the maintainers' AI agent. No image is included.
