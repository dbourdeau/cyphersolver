# Jorge Caroço to the administration of Bafatá, Portuguese Guinea, 5 September 1934

Status: read. 22 of 23 code groups as sent (95.7%); one group needs one figure corrected and counts as a hole. This is "read".
Key state: recovered. A printed code book of 1890 and one page rule.

Casa Comum, INEP Guinea-Bissau, 10428.198, catalogue 4532. The director of the office for native affairs at Bolama tells the administration of Bafatá about a complaint.

| Document | Date | Route | Groups read | Texts |
|---|---|---|---|---|
| [10428.198](https://casacomum.org/visualizador?cota=10428.198) | 5 September 1934 | Bolama → Bafatá | 22 of 23 | [transcription](transcriptions/10428-198.txt), [key output](decryptions/10428-198.txt), [Portuguese](readings/10428-198.md), [English](translations/10428-198.md) |

## Key

The *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC): 100 numbered lines on a page, words on pp. 1-214, places on pp. 217-238.

Rule: the first two figures are the line, turned round. Take 11 from the rest and turn it round: that is the printed page. 28482: 28 → line 82; 482 - 11 = 471 → page 174, *Queixar*.

`key.tsv` has the 19 different groups as sent. `python decode.py --check` tests the rule on every row.

## How the rule was found

The contributor found the reply of Bafatá of 6 September 1934 in the same archive (10428.200, no. 616, "Ref 396"), with the meanings written above all 23 groups at the time (Indigena, Queixar, Razão, Mesmo, Propriedade, Expulsar ...), eight in grey pencil and the rest in darker ink or pencil. Set beside the book of 1890, they give the rule. The full reply with its 23 meanings is in [key_evidence/10428-200.md](key_evidence/10428-200.md) (posted by the contributor on 25 December 2026). The rule gives the right entry for 19 of its 23 groups as sent. The reply is not counted, because it was deciphered at the time.

The letters of 7 September in the same packet name Francisco Quadros and Nha Bidjon in clear (reported by the contributor; not seen here). By the same report page 1 of 10428.200, a letter in clear of 7 September, has "um individuo de nome Chico, que se supõe ser Francisco Quadros".

## Checks

- The rule was run in a separate script: every group gives the stated page and line.
- 1 of the 18 different entries is already in this repository from another telegram (108.00 *Fugido*, evora1913), as are three of the meanings on the reply (122.19 *Indigena*, 143.89 *Mesmo*, 106.19 *Força*). All agree. The other entries stand in the right alphabetical place between entries known here.
- Google Books refused our requests on 25 December 2026, so these pages of the book were not opened here.
- On 26 December 2026 the contributor compared the telegram with the scan again and gave the lines, address and closing block; all 23 groups stayed the same.
- The image was not seen by the maintainers: the archive does not admit AI agents.

## Transcription doubts

- 80718 - read: 80718; checked: decode, and the scan by the contributor at 3x (image not seen by the project); it gives no page of the book. 80712 is *Francisco*.
- 64932 5214 66062 - read: as sent; checked: decode (image not seen by the project); *Nha Bijon*, spelled *Nha Bidjon* in the letters of 7 September.

## Remaining gaps

- 10428-198: 80718 - blocker: open-codes; no such page as sent; 80712 is Francisco; the figures are clear on the scan (contributor), so a slip of the sender

## Escalation

- [x] siblings: 10428.200 (reply, with pencil decodes); catalogue 4536, page 3 (bafata1935) uses a variant of the rule; 4533 and 4534 are not deciphered.
- [x] clear-pages: the pencil decodes on the reply gave the rule.
- [x] known-keys: the code book, already used in evora1913, hintze1903, sabugosa1910, palma1916, rocha1916, interior1911, guine1917, fazenda1917 and suzana1935 with other rules.
- [x] print: the code book is in print; no edition of the text was found by the contributor.
- [x] key-rebuild: the rule gives a page and a line to every group that can be right as sent.
- [x] retry: the corrected values are given in the readings and are not counted.

## Provenance and licence

Copy, identification of the book, page rule, entries, readings and translations: Vincent Johansson (OrjanLax345) with Google Gemini, [issue #3741](https://github.com/dbourdeau/cyphersolver/issues/3741), MIT licence. Layout, `decode.py`, the comparison with the entries already in this repository and the strict count: the maintainers' AI agent. No image is included.
