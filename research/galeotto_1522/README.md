# Galeotto’s Rome dispatches, January to April 1522

[Catalogue 2394](https://cyphersolver.com/solve/2394.html) gives the opening of
ASF, Mediceo avanti il Principato 137, doc. 728, c. 736r as including
*hiersera scripsi alle S. V.* (“I wrote to you last night”). The date is
11 January 1521 Florentine style, 11 January 1522 in modern reckoning.
That puts the previous letter on **10 January**.

[Inventory p. 333, item 219, note 59](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=391)
lists a letter of that date by Galeotto from Rome in ASF, Otto di Pratica,
Responsive 19, cc. 447–448. It has a line and a half in cipher with the
decipherment at c. 450. This makes it a candidate for the previous letter.
The entry gives no time of day. Compare its address, closing and subject
with [doc. 728](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134171)
before identifying the two dispatches as consecutive. The seven cipher lines
on 11 January still lack a verified plaintext.

## What to photograph and test

1. Start with 19, cc. 447–448 and 450. Check whether the clear text on 450
   covers the cipher passage alone. Align repeated signs and keep ambiguous
   values separate.
2. For a longer sample use [19, cc. 492–495](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=392)
   of 14 January. The beginning and addressee are lost. The inventory infers
   the Otto as recipients. Reserve [16 and 18 January](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=393)
   as tests of any proposed values before applying them to 728.
3. For [catalogue 2395](https://cyphersolver.com/solve/2395.html), compare the
   [29 March and 1 April pairs in filza 24](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=446)
   with [3 April in filza 22](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=426).
   The 1 April date comes from the decipherment. The 3 April dispatch was held
   until 4 April. Doc. 733 travels in the opposite direction. A shared key
   remains untested for both targets.

## Reading the table

[early_pairs.tsv](early_pairs.tsv) records 15 selected pairs from the
inventory. Each entry date belongs to the dispatch. For a passage the
cipher location gives the containing folios. For a separately filed addition
it gives the actual leaf. Watch for these cases.

- [Item 197](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=390)
  is undated. Both Rome and the author are editorial attributions.
- Item 212, c. 432, is an unsigned, undated postscript about Cardinal
  Petrucci’s departure for Siena. Its attachment to 9 January is tentative.
- [Item 269](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=394)
  pairs 562 with 563. The section relates to 14 January and probably came
  with the 27 January letter. Note 79 cites the reply in Otto di Pratica,
  Legazioni e Commissarie 15, c. 35r. Filing order alone would put it
  between the letters of 29 and 30 January.
- [15 March](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=423)
  occurs twice. The addition on 74 and decipherment on 73 go with item 32.

## Reproduction

Source: M. Taiuti and R. M. Zaccaria (eds.), *Otto di Pratica. Responsive*,
III*, Strumenti CCVII (2025). From this directory with Python 3 and Poppler:

```sh
curl -fL https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf -o /tmp/otto-III.pdf
python3 early_pairs.py /tmp/otto-III.pdf | diff -u early_pairs.tsv -
```

The script checks the PDF digest, locates the selected entries by sender,
place and footnote number, and extracts dates, dispatch ranges and
decipherment locations. Selection, separate leaves and qualifications were
entered by hand. This is an inventory check. No manuscript images were
obtained for this comparison and no sign values have been assigned.
