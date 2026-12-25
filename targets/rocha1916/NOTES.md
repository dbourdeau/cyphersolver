# Code telegrams and drafts of João da Rocha, chief of cabinet, to Prime Minister António José de Almeida, September and October 1916

Status: read. 104 of 108 code groups (96.3%) by the strict count: groups that need a corrected figure, doubtful figures and open groups are holes.
Key state: recovered. A printed code book of 1890 and one page rule.

Catalogue 11702 is record 51417; four more sheets of the same sender are in the same code. Solved by Jacob Houtrouw (issue #3704).

## The telegrams

The prime minister was at the spa of Gerês. His chief of cabinet plans the journey home amid rumours. 51417 and sheet 2 of 135999 had no reading; the other three carry their clear words and serve as the test.

| Record | Catalogue | PT/MPR/AAJA | Date | Route | Groups read | State | Texts |
|---|---|---|---|---|---|---|---|
| [51417](https://www.arquivo.museu.presidencia.pt/viewer?id=51417&recordType=Description) | 11702 | CX156/0040 | 3 October 1916 | Lisbon → Coimbra | 12 of 12 | read | [Portuguese](readings/51417.md), [English](translations/51417.md) |
| [135999](https://www.arquivo.museu.presidencia.pt/viewer?id=135999&recordType=Description) | - | CX545/0048 | undated, about September 1916 | Lisbon → Gerês | 23 of 23 | read | [Portuguese](readings/135999.md), [English](translations/135999.md) |
| [51414](https://www.arquivo.museu.presidencia.pt/viewer?id=51414&recordType=Description) | - | CX156/0037 | 30 September 1916 | Lisbon → Gerês | 20 of 22 | read | [Portuguese](readings/51414.md), [English](translations/51414.md) |
| [51419](https://www.arquivo.museu.presidencia.pt/viewer?id=51419&recordType=Description) | - | CX156/0042 | 30 September 1916 | Lisbon → Gerês | 13 of 13 | read | [Portuguese](readings/51419.md), [English](translations/51419.md) |
| [136000](https://www.arquivo.museu.presidencia.pt/viewer?id=136000&recordType=Description) | - | CX545/0052 | undated, about September 1916 | Lisbon → Gerês | 36 of 38 | read | [Portuguese](readings/136000.md), [English](translations/136000.md) |

The records are at the Museu da Presidência da República, Lisbon, Arquivo António José de Almeida.

## The key

The book is the *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC): 100 numbered lines on a page, words on pp. 1-214, places on pp. 217-238. The page heading is blank, so each office could number the pages as it liked.

Rule: line = last two figures; the figures before them are the printed page + 80, for places + 78 (the two divider leaves were not numbered).

`key.tsv` has the 83 different groups as sent. `python decode.py --check` tests the rule on every row and counts.

## How the rule was found

Jacob Houtrouw: the page rule of the Palma expedition was tried unchanged. The plan was sealed (RFC 3161 stamp, 23:40:41 UTC, 24 December 2026) before the groups of the cabinet were looked up; all 22 groups not met before fit.

## How it was checked

- In the review the rule was run in a separate script: it gives the stated page and line for every row of the contributor's tables.
- 15 of the 81 different groups with a value stand on pages of the book that were opened in the review. All agree.
- The three sheets with clear words were found after the rule. The receiver's words on 51414 and 51419 are the words of the book in all 35 places (contributor's count), including a "mirado" that makes no sense in the sentence.
- Two copies by separate AI readers agree on all groups except 209?0 in 51414, whose fourth figure is not clear.
- **The scans were not opened by the maintainers.** The archive's robots.txt closes its viewer to scripts.

## What the drafts say

Sheet 1 of 135999 is in clear except for one group, 20722 "Vae" (written over "vai"): a private car is safer than the train, and he fears insults rather than shots. The date "about September 1916" of the two drafts is the contributor's inference.

## Who read it before

51414 and 51419 were decoded by the receiver on the sheets, and 136000 is a draft with its clear text. No earlier reading of 51417 or of sheet 2 of 135999 was found by the contributor.

## Transcription doubts

- 209?0 (51414) - read: fourth figure 5 or 9; checked: decode (the contributor's AI readers saw the image, the project did not); the receiver wrote *julgar*.
- 13?45 (136000) - read: third figure blotted; checked: decode (image not seen by the project); *contente* stands in clear.

## Remaining gaps

- 51414: 22537 - blocker: illegible; as sent "Mirado", and so written by the receiver; 24537 "Póde" fits; one figure
- 51414: 209?0 - blocker: illegible; fourth figure 5 or 9: "Jornal" or "Julgar"; the receiver wrote "julgar"
- 136000: 23525 - blocker: illegible; as written "Opiado"; a slip for 22525 "Ministro do interior", which stands on the same sheet
- 136000: 13?45 - blocker: illegible; third figure blotted; 13945 is "Contente", the clear word below it

## Escalation

- [x] siblings: The Palma expedition used the same page numbering (targets/palma1916, issues #3673 and #3698). The same book with other page rules: evora1913, hintze1903, sabugosa1910, interior1911, guine1917, fazenda1917.
- [x] clear-pages: three sheets of the same sender carry the clear words.
- [x] known-keys: the page rules of evora1913, hintze1903 and sabugosa1910 use the same book with other page orders.
- [x] print: the code book is in print; no edition of the telegrams was found by the contributor.
- [x] key-rebuild: the rule gives a page and a line to every group that is legible and in the book.
- [x] retry: the groups that make no sense as sent were tried with one figure changed; the likely words are given above or in the readings and are not counted.

## Provenance and licence

Transcription, page rule, tables, Portuguese readings and English translations: Jacob Houtrouw (TheLightningCount, writing as Jake Tschakka) with Claude Opus 5.6, [issue #3704](https://github.com/dbourdeau/cyphersolver/issues/3704), CC BY 4.0. Layout, `decode.py` and the strict count: the maintainers' AI agent. No image is included.
