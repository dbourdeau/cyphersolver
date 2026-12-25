# Two code telegrams to the colonial treasury in Lisbon: Nova Goa, 8 June 1916, and Lourenço Marques, 13 April 1917

Status: read. 59 of 61 code groups (96.7%) by the strict count: groups that need a corrected figure, doubtful figures and open groups are holes.
Key state: recovered. A printed code book of 1890 and one page rule.

Catalogue 12001, one key. Solved by Jacob Houtrouw (issue #3697).

## The telegrams

The treasury office at Lourenço Marques reports on the cost of the war in Mozambique; the inspector at Nova Goa writes about an official.

| Record | Catalogue | PT/MPR/AAJA | Date | Route | Groups read | State | Texts |
|---|---|---|---|---|---|---|---|
| [168427](https://www.arquivo.museu.presidencia.pt/viewer?id=168427&recordType=Description) | 12001 | CX230/0075 | 13 April 1917 | Lourenço Marques → Lisbon | 45 of 47 | read | [Portuguese](readings/168427.md), [English](translations/168427.md) |
| [168271](https://www.arquivo.museu.presidencia.pt/viewer?id=168271&recordType=Description) | 12001 | CX229/0046 | 8 June 1916 | Nova Goa → Lisbon | 14 of 14 | read | [Portuguese](readings/168271.md), [English](translations/168271.md) |

The records are at the Museu da Presidência da República, Lisbon, Arquivo António José de Almeida.

## The key

The book is the *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC): 100 numbered lines on a page, words on pp. 1-214, places on pp. 217-238. The page heading is blank, so each office could number the pages as it liked.

Rule: line = last two figures; the figures before them are the printed page + 44, for places + 42 (the two divider leaves were not numbered).

`key.tsv` has the 50 different groups as sent. `python decode.py --check` tests the rule on every row and counts.

## How the rule was found

Jacob Houtrouw: two glossed values of record 168260 (15606 governo, 24867 trinta e um) gave page + 44. The rule was sealed (RFC 3161 stamp, 22:41:22 UTC, 24 December 2026) before the book was opened at any other page; that the two divider leaves before the places are not counted was added afterwards.

## How it was checked

- In the review the rule was run in a separate script: it gives the stated page and line for every row of the contributor's tables.
- 9 of the 49 different groups with a value stand on pages of the book that were opened in the review. All agree.
- 32 of the 35 glossed values of record 168260 stand on the predicted line (contributor's count). The sums agree: 4361 - 3361 = 1000, and the deficit is given in code as "mil contos". The nine words that the catalogue entry had guessed are right.
- Two copies by separate AI readers differ in three groups: 16376, 23854 and 13007 (13607 in the second copy).
- **The scans were not opened by the maintainers.** The archive's robots.txt closes its viewer to scripts.

## Doubtful places

- 3361 (plain figures): the second figure could be a 5; the arithmetic asks for 3.
- 16376: a 6 with a flat top, read 15376 or 16376 in the catalogue.
- "Liberty" and the pencilled "Possolo" on 168271 are not explained.

## Who read it before

No earlier reading was found by the contributor.

## Transcription doubts

- 245?6 (168427, sheet 2) - read: fourth figure not clear; checked: decode (the contributor's AI readers saw the image, the project did not); open.
- 13007 (168427) - read: 13007, or 13607 in the second copy; checked: decode (image not seen by the project); *Encargo* fits, *Escumado* does not.
- 16376 (168427) - read: 16376, or 15376; checked: decode (image not seen by the project); *Importante* fits.
- 23854 (168271) - read: 23854, where the two copies differ; checked: decode (image not seen by the project).

## Remaining gaps

- 168427: 245?6 - blocker: illegible; fourth figure not clear on sheet 2
- 168427: 13007 - blocker: illegible; third figure cramped, 0 or 6: 13007 "Encargo" fits, 13607 is "Escumado"

## Escalation

- [x] siblings: The same book with other page rules: evora1913, hintze1903, sabugosa1910, palma1916, rocha1916, interior1911, guine1917.
- [x] clear-pages: record 168260 is glossed word by word in the same code.
- [x] known-keys: the page rules of evora1913, hintze1903 and sabugosa1910 use the same book with other page orders.
- [x] print: the code book is in print; no edition of the telegrams was found by the contributor.
- [x] key-rebuild: the rule gives a page and a line to every group that is legible and in the book.
- [x] retry: the groups that make no sense as sent were tried with one figure changed; the likely words are given above or in the readings and are not counted.

## Provenance and licence

Transcription, page rule, tables, Portuguese readings and English translations: Jacob Houtrouw (TheLightningCount, writing as Jake Tschakka) with Claude Opus 5.6, [issue #3697](https://github.com/dbourdeau/cyphersolver/issues/3697), CC BY 4.0. Layout, `decode.py` and the strict count: the maintainers' AI agent. No image is included.
