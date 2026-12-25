# Ten code telegrams of the Palma expedition (General Ferreira Gil) to the Ministry of the Colonies, Lisbon, July 1916 to January 1917

Status: read in part. 221 of 237 code groups (93.2%) by the strict count: groups that need a corrected figure, doubtful figures and open groups are holes.
Key state: recovered. A printed code book of 1890 and one page rule.

Catalogue 11735-11744, one key. First read in part by Andrew Sabo (issue #3673); the code book, the page rule and the complete reading are by Jacob Houtrouw (issue #3698).

## The telegrams

General Ferreira Gil commanded the Portuguese expedition of 1916 in northern Mozambique. The main text is no. 6095: how Newala was besieged and given up in November 1916. The ministry then belonged to António José de Almeida, who was also prime minister.

| Record | Catalogue | PT/MPR/AAJA | Date | Route | Groups read | State | Texts |
|---|---|---|---|---|---|---|---|
| [168650](https://www.arquivo.museu.presidencia.pt/viewer?id=168650&recordType=Description) | 11735 | CX232/0061 | 7 July 1916 | Palma, Mozambique → Lisbon | 13 of 15 | read | [Portuguese](readings/11735.md), [English](translations/11735.md) |
| [168663](https://www.arquivo.museu.presidencia.pt/viewer?id=168663&recordType=Description) | 11736 | CX232/0074 | 10 July 1916 | Palma, Mozambique → Lisbon | 23 of 24 | read | [Portuguese](readings/11736.md), [English](translations/11736.md) |
| [168991](https://www.arquivo.museu.presidencia.pt/viewer?id=168991&recordType=Description) | 11737 | CX235/0044 | 22 October 1916 | Palma, Mozambique → Lisbon | 55 of 57 | read | [Portuguese](readings/11737.md), [English](translations/11737.md) |
| [169038](https://www.arquivo.museu.presidencia.pt/viewer?id=169038&recordType=Description) | 11738 | CX235/0091 | 24 November 1916 | Palma, Mozambique → Lisbon | 5 of 5 | read | [Portuguese](readings/11738.md), [English](translations/11738.md) |
| [57530](https://www.arquivo.museu.presidencia.pt/viewer?id=57530&recordType=Description) | 11739 | CX221/0082 | 1 December 1916 | Palma, Mozambique → Lisbon | 7 of 8 | read | [Portuguese](readings/11739.md), [English](translations/11739.md) |
| [57535](https://www.arquivo.museu.presidencia.pt/viewer?id=57535&recordType=Description) | 11740 | CX221/0087 | 1 December 1916 | Palma, Mozambique → Lisbon | 60 of 62 | read | [Portuguese](readings/11740.md), [English](translations/11740.md) |
| [168746](https://www.arquivo.museu.presidencia.pt/viewer?id=168746&recordType=Description) | 11741 | CX233/0050 | 10 December 1916 | Palma, Mozambique → Lisbon | 17 of 18 | read | [Portuguese](readings/11741.md), [English](translations/11741.md) |
| [168386](https://www.arquivo.museu.presidencia.pt/viewer?id=168386&recordType=Description) | 11742 | CX230/0033 | 17 December 1916 | Palma, Mozambique → Lisbon | 28 of 31 | read in part | [Portuguese](readings/11742.md), [English](translations/11742.md) |
| [168720](https://www.arquivo.museu.presidencia.pt/viewer?id=168720&recordType=Description) | 11743 | CX233/0024 | 20 January 1917 | Palma, Mozambique → Lisbon | 10 of 11 | read | [Portuguese](readings/11743.md), [English](translations/11743.md) |
| [57452](https://www.arquivo.museu.presidencia.pt/viewer?id=57452&recordType=Description) | 11744 | CX221/0006 | 20 December 1916 | Palma, Mozambique → Lisbon | 3 of 6 | read in part | [Portuguese](readings/11744.md), [English](translations/11744.md) |

The records are at the Museu da Presidência da República, Lisbon, Arquivo António José de Almeida.

## The key

The book is the *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC): 100 numbered lines on a page, words on pp. 1-214, places on pp. 217-238. The page heading is blank, so each office could number the pages as it liked.

Rule: line = last two figures; the figures before them are the printed page + 80, for places + 78 (the two divider leaves were not numbered).

`key.tsv` has the 184 different groups as sent. `python decode.py --check` tests the rule on every row and counts.

## How the rule was found

Jacob Houtrouw: the word "prompto" (25196) of the glossed values in this repository stands at p. 171, line 96, which gives page + 80. The rule was sealed (RFC 3161 stamp, 22:46:23 UTC, 24 December 2026) before other pages were used; that the two divider leaves before the places are not counted was added afterwards.

## How it was checked

- In the review the rule was run in a separate script: it gives the stated page and line for every row of the contributor's tables.
- 52 of the 178 different groups with a value stand on pages of the book that were opened in the review. All agree.
- 19 of the 20 words that the clerk in Lisbon wrote on two other telegrams (records 169034 and 169191, copied in issue #3673) stand on the line the rule gives; the twentieth, "patriotico", is one figure off. Nine glossed words of this repository fit too; four glosses taken as verb endings (14700, 14706, 14714, 14731) do not.
- Telegram 4497 (11737) quotes in Portuguese the letter that presents Major Hayes Sadler. Telegram 4500 of 25 October 1916 gives the same letter in English in an unrelated letter cipher (targets/ferreiragil1916, joaocpst-code, issue #3470). The two agree phrase by phrase (compared for the write-up, 25 December 2026).
- Two copies by separate AI readers for issue #3698 agree on 233 of 237 groups. The copy in issue #3673, made by other AI readers, has the same groups except one (30823 for 30803) and reads 19853 for the doubtful group of no. 6048.
- **The scans were not opened by the maintainers.** The archive's robots.txt closes its viewer to scripts.

## The two readings side by side

Issue #3673 had no book. Of the words it proposed from the alphabet and the context, about nine in ten are the word of the book or another form of it. The book changes the sense in these places:

| Group | Issue #3673 | Book |
|---|---|---|
| 22224 | médicos | Mechanico |
| 22460 | milhar | Mil e quinhentos |
| 24209 15687 | perda devida | per + deu |
| 13755 | conjuntamente | Conhecimento |
| 28791 | úteis | Valioso |
| 8314 | acontecimentos | Accidente |
| 27024 | sendo | Foi |
| 16299 | eficaz | Effeito |

## Names that are not in the book

The last page of places has the number 316. The groups 31758, 31784, 31815, 31823 and 31867 lie beyond it, so the expedition had added names of its own. 31823 is Nevala (Newala): it stands six times, beside "fortim", "Mahuta" and "retirada". It is counted as read. The others are open.

## Who read it before

Issue #3673 (Andrew Sabo, 24 December 2026, 22:48 UTC) gave a first reading in part of the ten telegrams, with words found from the alphabetical order of the code and the context, without the book. Issue #3698 followed at 23:39 UTC; its author states that #3673 was opened after the reading was saved. No printed text of the telegrams was found by either contributor.

## Transcription doubts

- 30803 (11735) - read: 30803, or 30823 in issue #3673; checked: decode (the contributors' AI readers saw the image, the project did not); open.
- 19?53 (11739) - read: third figure 8 or 9; checked: decode (image not seen by the project); 19953 *Impõe* fits.
- 31823 (six times) - read: 31823, not in the book; checked: decode (image not seen by the project); Nevala by the context.

## Remaining gaps

- 11735: 16840 - blocker: illegible; as sent "Entaipado" (boarded up); 16940 "Enviado" fits; one figure
- 11735: 30803 - blocker: illegible; fourth figure doubtful: 30803 Moçambique in issue #3698, 30823 in issue #3673
- 11736: 8990 - blocker: illegible; as sent "Além d'isso"; with 8604 "ães" it should spell "alemães"; one line off
- 11737: 31867 - blocker: no-key-material; a name added by the expedition after the last page of the book: the writer of the letter that presents Hayes Sadler (twice)
- 11739: 19?53 - blocker: illegible; third figure badly made: 19953 "Impõe" fits, 19853 is "Immemoravel"
- 11740: 17579 - blocker: illegible; as sent "Estevam"; the line above, 17578, is "Estes"; one figure
- 11740: 2595 - blocker: illegible; four figures, one lost: 25951 "Reforço" fits
- 11741: 24220 - blocker: illegible; as sent "Percussão"; 24226 is "Perdido"; one figure
- 11742: 15089 - blocker: illegible; as sent "Desanimado"; 25089 "Probabilidade" fits; one figure
- 11742: 31758 - blocker: no-key-material; a name added by the expedition after the last page of the book: a post on the Rovuma
- 11742: 31815 - blocker: no-key-material; a name added by the expedition after the last page of the book: a post on the Rovuma
- 11743: 31815 - blocker: no-key-material; a name added by the expedition after the last page of the book: a post on the Rovuma
- 11744: 16136 - blocker: illegible; as sent the syllable "dol"; the line above, 16135, is "Dois"; one figure
- 11744: 10358 - blocker: illegible; as sent "Atroz"; 20358 is "Inglez"; one figure
- 11744: 31784 - blocker: no-key-material; a name added by the expedition after the last page of the book

## Escalation

- [x] siblings: The cabinet code of 1916 has the same page numbering (targets/rocha1916, issue #3704). The same book with other page rules: evora1913, hintze1903, sabugosa1910, interior1911, guine1917, fazenda1917.
- [x] clear-pages: two glossed telegrams of the same code (169034, 169191) were found by Andrew Sabo and used as a test.
- [x] known-keys: the page rules of evora1913, hintze1903 and sabugosa1910 use the same book with other page orders.
- [x] print: the code book is in print; no edition of the telegrams was found by the contributor.
- [x] key-rebuild: the rule gives a page and a line to every group that is legible and in the book.
- [x] retry: the groups that make no sense as sent were tried with one figure changed; the likely words are given above or in the readings and are not counted.

## Provenance and licence

Transcription, page rule, tables, Portuguese readings and English translations: Jacob Houtrouw (TheLightningCount, writing as Jake Tschakka) with Claude Opus 5.6, [issue #3698](https://github.com/dbourdeau/cyphersolver/issues/3698), CC BY 4.0. Layout, `decode.py` and the strict count: the maintainers' AI agent. No image is included.
