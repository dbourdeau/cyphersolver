# Afonso Costa to his daughter Maria Emília, Paris, 27 March 1921

Status: read. 40 of 42 code groups as sent (95.2%); two groups need a corrected figure and count as holes.
Key state: recovered. A printed code book of 1890 and one page rule.

Casa Comum, Arquivo Afonso Costa, 07218.135, catalogue 4538. Afonso Costa, in Paris, writes to his daughter in Lisbon. He puts a telegram from the Minister of Finance and the delicate words of a business matter into "a nossa cifra".

| Document | Date | Route | Groups read | Texts |
|---|---|---|---|---|
| [07218.135](https://casacomum.org/visualizador?cota=07218.135) | 27 March 1921 | Paris → Lisbon | 40 of 42 | [transcription](transcriptions/07218-135.txt), [key output](decryptions/07218-135.txt), [Portuguese](readings/07218-135.md), [English](translations/07218-135.md) |

## Key

The *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC): 100 numbered lines on a page, words on pp. 1-214, places on pp. 217-238.

Rule: figures 1, 3 and 5 are the page label, figures 2 and 4 the line. For words the label is 957 - 3 × page, for places 826 - 3 × page. 52736: label 576 → page 127; line 23, *Vamos*.

`key.tsv` has the 33 different groups as sent. `python decode.py --check` tests the rule on every row.

## How the rule was found

No key and no decipherment was at hand. The contributor recognised the book from the order of the figures that it recommends itself (its preface, page II) and from the clear words: all word labels are multiples of three, all place labels one more than a multiple of three. The pages are numbered backwards in steps of three.

## Checks

- The rule was run in a separate script: all 42 groups give the stated page and line.
- 14 of the 33 different entries are already in this repository from other telegrams (*Vamos, Junto, Preciso, Governo, Inglez, Operar, Ponto, Vista, Analyse, Lisboa, Auctoridade, Portuguez, Ministro, Abastecer*). All agree. The others stand in the right alphabetical place between entries known here.
- Google Books refused our requests on 25 December 2026, so these pages of the book were not opened here.
- The image was not seen by the maintainers: the archive does not admit AI agents.
- The people are the contributor's identification (sources posted on 25 and 26 December 2026):
  - The client in London is John Peter Hornung of the Sena Sugar Estates. The letter does not name him. It fits that he married Laura de Paiva Raposo and that his sugar companies on the Zambezi were joined as Sena Sugar Estates in 1920 (Wikipedia, "Pitt Hornung", looked at in the review). The contributor also names Vail and White 1980 and Lapperre 2022; not seen.
  - "Thomaz", the client's brother-in-law, is a Paiva Raposo: Costa's letter of 5 November 1921 (07218.143), in clear, speaks of the London client, the sugar supply and "P. Raposo" (read by the contributor on the scan; not seen here). The full name Tomás de Paiva Raposo is put together from the two letters; we found no outside source for it.
  - "Fernando" is Fernando de Castro, husband of Maria Emília. The Portuguese Wikipedia article on their daughter Maria Alzira Lemos names the parents as Fernando Bessa de Almeida e Castro and Maria Emília de Barros de Abreu da Costa (looked at in the review).
- The decree of 8 September 1920 that the letter names is probably Decreto n.º 6:911 (Diário do Govêrno, I série, no. 176, p. 2005; looked at in the review): sugar growers in Mozambique must send 18,300 tons in a year to Portugal and declare to the Comissariado dos Abastecimentos. The part of the page seen does not give the price of 60 centavos.

## Transcription doubts

- 44563 - read: 44563; checked: decode (image not seen by the project); *Preciso*, one line above *Preço*.
- 80773 - read: 80773; checked: decode (image not seen by the project); *Barcaça*; 80733 is *Barboza*, before *Magalhães*.

## Remaining gaps

- 07218-135: 44563 - blocker: illegible; as sent Preciso; 44573 is Preço
- 07218-135: 80773 - blocker: illegible; as sent Barcaça; 80733 is Barboza

## Escalation

- [x] siblings: the fund has eleven letters of 1921 (07218.133 to .143). By the contributor, only the archive's description of 07218.135 mentions cipher, and the scans of .138, .139 and .143 are all in clear. The scans of the other seven were not looked at.
- [x] clear-pages: most of the letter is in clear.
- [x] known-keys: the code book, already used in evora1913, hintze1903, sabugosa1910, palma1916, rocha1916, interior1911, guine1917, fazenda1917 and suzana1935 with other rules.
- [x] print: the code book is in print; no edition of the text was found by the contributor.
- [x] key-rebuild: the rule gives a page and a line to every group that can be right as sent.
- [x] retry: the corrected values are given in the readings and are not counted.

## Provenance and licence

Copy, identification of the book, page rule, entries, readings and translations: Vincent Johansson (OrjanLax345) with Google Gemini, [issue #3758](https://github.com/dbourdeau/cyphersolver/issues/3758), MIT licence. Layout, `decode.py`, the comparison with the entries already in this repository and the strict count: the maintainers' AI agent. No image is included.
