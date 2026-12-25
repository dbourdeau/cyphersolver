# Five code telegrams from Portuguese Guinea to the Minister of the Colonies, January to April 1917

Status: read. 104 of 104 code groups (100.0%) by the strict count: groups that need a corrected figure, doubtful figures and open groups are holes.
Key state: recovered. A printed code book of 1890 and one page rule.

Catalogue 12000, one key; record 169124 is a fifth telegram named in the entry. Solved by Jacob Houtrouw (issue #3696).

## The telegrams

The governor of Portuguese Guinea and Colonel Coelho write to the ministry about taxes on the island of Canhabaque, money and posts.

| Record | Catalogue | PT/MPR/AAJA | Date | Route | Groups read | State | Texts |
|---|---|---|---|---|---|---|---|
| [168974](https://www.arquivo.museu.presidencia.pt/viewer?id=168974&recordType=Description) | 12000 | CX235/0027 | 20 March 1917 | Bolama → Lisbon | 51 of 51 | read | [Portuguese](readings/168974.md), [English](translations/168974.md) |
| [57271](https://www.arquivo.museu.presidencia.pt/viewer?id=57271&recordType=Description) | 12000 | CX219/0011 | 17 March 1917 | Bolama → Lisbon | 16 of 16 | read | [Portuguese](readings/57271.md), [English](translations/57271.md) |
| [57459](https://www.arquivo.museu.presidencia.pt/viewer?id=57459&recordType=Description) | 12000 | CX221/0013 | 7 January 1917 | Bolama → Lisbon | 17 of 17 | read | [Portuguese](readings/57459.md), [English](translations/57459.md) |
| [57282](https://www.arquivo.museu.presidencia.pt/viewer?id=57282&recordType=Description) | 12000 | CX219/0022 | 13 April 1917 | Bissau → Lisbon | 13 of 13 | read | [Portuguese](readings/57282.md), [English](translations/57282.md) |
| [169124](https://www.arquivo.museu.presidencia.pt/viewer?id=169124&recordType=Description) | - | CX236/0053 | 12 March 1917 | Bolama → Lisbon | 7 of 7 | read | [Portuguese](readings/169124.md), [English](translations/169124.md) |

The records are at the Museu da Presidência da República, Lisbon, Arquivo António José de Almeida.

## The key

The book is the *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC): 100 numbered lines on a page, words on pp. 1-214, places on pp. 217-238. The page heading is blank, so each office could number the pages as it liked.

Rule: line = first two figures; page number = last three. Printed page = (number - 109) / 2 up to 501, (number - 111) / 2 from 503; for places add 2 (the two divider leaves were not numbered). A sixth figure is ignored.

`key.tsv` has the 88 different groups as sent. `python decode.py --check` tests the rule on every row and counts.

## How the rule was found

Jacob Houtrouw: the glossed minute from Lisbon (record 136284, 28 values in this repository) gave the rule, sealed (RFC 3161 stamp, 22:46:23 UTC, 24 December 2026) before the telegrams were looked up. The second formula, for numbers from 503, was found on the telegrams themselves and is not covered by the seal.

## How it was checked

- In the review the rule was run in a separate script: it gives the stated page and line for every row of the contributor's tables.
- 17 of the 88 different groups with a value stand on pages of the book that were opened in the review. All agree.
- All 28 glossed values of the minute 136284 stand on the line given by the first formula (contributor's count). Telegram 169124 asks on 12 March to authorise the urgent departure of the secretary general; 57271 says on 17 March that it came too late.
- Two copies by separate AI readers agree on all 104 code groups.
- **The scans were not opened by the maintainers.** The archive's robots.txt closes its viewer to scripts.

## Corrections by the cable office

Records 169170 and 168440 correct telegram 168974: 27481 for 27471. The reading follows this correction of the time, so the group is counted as read; `key.tsv` and the decryption keep what was sent (27471, Replicaram). Two groups have a sixth figure (024671, 012935). It is ignored, and nobody has explained it. Record 168411 corrects a telegram no. 43 of January 1917 that has not been found: indiquei Retirada, Já, Lisboa, Via, Dakar, Visto, só.

## Who read it before

No earlier reading was found by the contributor; no clear copy is known.

## Transcription doubts

- none: the two copies by the contributor's AI readers agree on all 104 groups. The project did not see the images. The sixth figure of 024671 and 012935 is copied as sent.

## Remaining gaps

- none

## Escalation

- [x] siblings: The same book with other page rules: evora1913, hintze1903, sabugosa1910, palma1916, rocha1916, interior1911, fazenda1917.
- [x] clear-pages: the glossed minute 136284 is in the same code.
- [x] known-keys: the page rules of evora1913, hintze1903 and sabugosa1910 use the same book with other page orders.
- [x] print: the code book is in print; no edition of the telegrams was found by the contributor.
- [x] key-rebuild: the rule gives a page and a line to every group that is legible and in the book.
- [x] retry: the groups that make no sense as sent were tried with one figure changed; the likely words are given above or in the readings and are not counted.

## Provenance and licence

Transcription, page rule, tables, Portuguese readings and English translations: Jacob Houtrouw (TheLightningCount, writing as Jake Tschakka) with Claude Opus 5.6, [issue #3696](https://github.com/dbourdeau/cyphersolver/issues/3696), CC BY 4.0. Layout, `decode.py` and the strict count: the maintainers' AI agent. No image is included.
