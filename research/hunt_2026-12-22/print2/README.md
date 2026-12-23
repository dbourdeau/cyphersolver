# Lane print2, 22 Dec 2026: the archive.org volumes left by lanes print and inventories

Output: `ready.json` (6), `held.json` (12), `left_ids.json` (51 ids without a readable text).

## What was read

1,820 archive.org ids: the 1,330 in `print/left_ids.json`, 369 journal volumes and 37 other ids from `inventories/sources.json` (45 of its 414 journals were already in the first list),
and 84 volumes of Archivio storico italiano (25) and the Colección de documentos inéditos (59) that lane print had not scanned.
The OCR text of 1,769 was downloaded and scanned. Many are second copies of the same volume.
Nobody read the volumes through: patterns were run and the hits read in context.

- Patterns: lane print's (a cipher word near a word for "not deciphered", "no key" or "lines follow", in some twelve languages), plus Venetian spellings (zifra, zifre) for Sanudo and Archivio veneto. Every hit was read.
- Runs of eight or more numbers: only those within 1,500 characters of a cipher word were read (70 of 2,579); the rest were passed over as probable index or table entries. Not run on Sanudo.
- OCR that garbles the word for cipher is missed.

## Ready

1. Papers in an undeciphered Spanish cipher, MS Clarendon 74, about 1661-64
2. Morland (?) to Hyde, 30 March 1660, MS Clarendon 71
3. Durini to Cardinal Durini, Warsaw, 21 October 1767
4. Aubery du Maurier to Marbault, 17 November 1613
5. Blumenthal to the Elector of Brandenburg, Vienna, 27 July 1651
6. Schlezer to the Elector of Brandenburg, Stockholm, 10 April 1652

The printed page was opened as a scan for all but 4, which rests on OCR text. No ciphertext was seen for any of the six.

## Second reader, 22 Dec 2026

Seven records checked: six corrected, one moved to `held.json` (`verified.json`).

- Held: the letters from Bologna to Cardinal Madruzzo, 1548. They have no shelfmark, the 1902 article is unseen, and they may be catalogue 11812.
- Schlezer's first name was wrong (Adolf Friedrich, not Johann Friedrich, his brother).
- Durini: a dispatch of the same day to Rome, printed deciphered (Acta Nuntiaturae Polonae LII/1, no. 154), is a crib. The copy at Como may have the passage in clear. The editor of 1904 does not say that he could not read it.
- Morland: Hyde had the letter in April 1660, and the pencil notes on ff. 86-87 are still unseen. No decipherment is calendared.
- DECODE was searched in the stored dumps only. A web search limited to Cryptiana returned no pages, so that site counts as not checked. Lasry: one or two web searches, except for Morland, where it is not checked.

## For the coordinator (nothing changed by this lane)

- The sweep of 11 Nov 2026 filed *Urkunden und Actenstücke* VI under "single unresolved groups"; items 5 and 6 come from that volume.
- The spy "Nicolò Bolognese" (10 July 1470, held) belongs with catalogue 2628: his key is DECODE R5347.
- Key lead: a cover-name key of Salis-Soglio, end of 1813, is printed in Anzeiger für schweizerische Geschichte 17-20, pp. 213-217 (`anzeigerf171819191920bern`). No letters using it were found.

## Excluded, with the reason

- Sanudo's diaries: letters "in zifra" are mentioned, no ciphertext is given.
- Stockmans to Roose, 1650 (Compte rendu de la Commission royale d'histoire): number cipher printed and read by the editor from interlinear words.
- French ambassadors' despatches from Venice, 1554-66: solved by Pasini. Bernis, Bichi, Knyphausen, Bermúdez de Castro: deciphered in print.
- Lando, Rome, 11 September 1688: a few numbers only.
- Bornstedt 1743, Lustrier 1626-27, Hoverbeck 1662, Nassau and Weiman 1661, and the Hamilton letters Gardiner left out in 1880: already in the catalogue or a target.
- Single unresolved names in Urkunden und Actenstücke I, VII, IX, XII and XXIII.

## Left

- 23 lending-only volumes and 28 ids with no OCR text (`left_ids.json`).
- Archivio trentino after 1902 for an answer to the appeal about the Madruzzo letters (held): a title search on archive.org gave only an index of the journal.

## Hosts

First pass: only archive.org, through one script with 2.5 s between requests and a stop at the first 403 or 429. Neither occurred. Twenty-six ids gave HTTP 500 at first; all came through on a later try.

Second reader: archive.org (a few page images), pau.krakow.pl, italianisti.it, repcyfr.pl, czasopisma.upjp2.edu.pl, bibcom.trento.it, books.fbk.eu and heyjoe.fbk.eu, one request at a time.
iris.unitn.it answered 403 twice (Siracusano or Ioppi on Madruzzo not read); not tried again.
