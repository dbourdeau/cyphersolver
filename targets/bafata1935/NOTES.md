# António Pereira Cardoso to the administration of Bafatá, Portuguese Guinea, 3 and 5 January 1935

Status: read. 17 of 18 code groups as sent (94.4%); one group on page 3 counts as a hole. Both pages are "read" by the rule for short texts (fewer than 40 cipher words, at most two holes).
Key state: recovered. A printed code book of 1890 and one page rule.

Casa Comum, INEP Guinea-Bissau, 10430.089, catalogue 4536. Bolama sent telegram no. 9 on 3 January 1935. Bafatá answered that it was "indicifravel" and asked for it again, and Bolama sent the message in other words on 5 January, marked "impressa" (printed page numbers).

| Document | Date | Route | Groups read | Texts |
|---|---|---|---|---|
| [10430.089](https://casacomum.org/visualizador?cota=10430.089), p. 3 | 3 January 1935 | Bolama → Bafatá | 6 of 7 | [transcription](transcriptions/10430-089-p3.txt), [key output](decryptions/10430-089-p3.txt), [Portuguese](readings/10430-089-p3.md), [English](translations/10430-089-p3.md) |
| [10430.089](https://casacomum.org/visualizador?cota=10430.089), p. 4 | 5 January 1935 | Bolama → Bafatá | 11 of 11 | [transcription](transcriptions/10430-089-p4.txt), [key output](decryptions/10430-089-p4.txt), [Portuguese](readings/10430-089-p4.md), [English](translations/10430-089-p4.md) |

## Key

The *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC): 100 numbered lines on a page, words on pp. 1-214, places on pp. 217-238.

Page 4 (5 January): the first two figures are the line, the rest is the printed page. 63167 = page 167, line 63, *Posto*. Page 3 (3 January): the first two figures are the line, turned round; the rest is the printed page plus 11, turned round. 74861: line 47; 861 → 168 - 11 = page 157, *Pagamento*.

`key.tsv` has the 18 different groups as sent. `python decode.py --check` tests the rule on every row.

## How the rule was found

Page 4 uses the printed page numbers, like suzana1935, but with the line first (contributor; its eleven entries were looked up in the book in the review of 25 December 2026). Page 3 was read with the rule of September 1934 (bafata1934) in the other order: there the page is turned round and 11 is added; here 11 is added first and the sum is turned round.

The contributor takes this for the clerk's mistake and the reason why Bafatá could not read no. 9. That is likely, but the packet does not say it.

## Checks

- The two rules were run in a separate script: every group gives the stated page and line.
- Page 4: the eleven entries were looked up in the book on 25 December 2026.
- Page 3: six of its seven entries are the same words, on the same pages and lines, as groups of page 4 or as entries known here (97.97, 194.66, 157.47, 122.19, 61.16, 26.82). Only 56.96 *Confiança* is new, and it stands in the right alphabetical place.
- The two pages say the same thing.
- On 26 December 2026 the contributor compared both pages with the scans again and gave the lines, headings and closing blocks; all 18 groups stayed the same.
- Page 1 of the packet, as copied by the contributor: "5 Rogo repitir telegrama 9 por este ser indicifravel", received on 5 January 1935.
- The images were not seen by the maintainers: the archive does not admit AI agents.

## Transcription doubts

- 66502 (page 3) - read: 66502; checked: decode, and the scan by the contributor at 3x (image not seen by the project); *Sua* makes no sense there, so it is a slip of the sender.
- 45186s (page 4) - read: 45186s; checked: decode (image not seen by the project); corrected in the margin at the time.

## Remaining gaps

- 10430-089-p3: 66502 - blocker: open-codes; as sent Sua; page 4 has incumbir there; the figures are clear on the scan (contributor), so a slip of the sender

## Escalation

- [x] siblings: page 4 repeats page 3; bafata1934 and suzana1935 are from the same office.
- [x] clear-pages: page 1, the request to repeat no. 9, is in clear.
- [x] known-keys: the code book, already used in evora1913, hintze1903, sabugosa1910, palma1916, rocha1916, interior1911, guine1917, fazenda1917 and suzana1935 with other rules.
- [x] print: the code book is in print; no edition of the text was found by the contributor.
- [x] key-rebuild: the rule gives a page and a line to every group that can be right as sent.
- [x] retry: the corrected values are given in the readings and are not counted.

## Provenance and licence

Copy, identification of the book, page rule, entries, readings and translations: Vincent Johansson (OrjanLax345) with Google Gemini, [issue #3722](https://github.com/dbourdeau/cyphersolver/issues/3722), MIT licence. Layout, `decode.py`, the comparison with the entries already in this repository and the strict count: the maintainers' AI agent. No image is included.
