# kwadrat1921no1445: Second Army relay 1445, RAK and 6 NG, 19 November 1921 (catalogue 6982)

Status: in progress. Decoded, not read: the published Kwadrat table gives a letter or figure for 61 of 72 pairs, but only a few words can be recognised.
Method: read after matching with key from external sources (the table of `targets/kwadrat1921`, applied unchanged).

## The document

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.664, part 3, [PDF p. 109](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=109), ink folio 386: typed strips, Polish Second Army relay no. 1445 of 19 November 1921, 16.50. The operator writes "poczatku brak" (the beginning is missing). 36 six-figure groups are left. The service line has tok nr 1452/ch. The scan is linked, not copied.

[Transcription](transcription.txt) · [key](key.tsv) · [output](decryption.txt)

## Key

In a group abcdef the two pairs are (b-a)(c-f) and (d-a)(e-f), each figure modulo 10; 313734 gives 89 49, од. This is the Polish bureau's rule (I.301.8.664/3 p. 53). `key.tsv` is the table of `targets/kwadrat1921` with nothing added. `python decode.py` writes the output.

Eleven pairs have no value: 80 and 11 twice, 05, 07, 62, 70, 75, 92 and 95 once. By the contributor, the bureau's pencil on 664/3 p. 140 (radio 607) has 80 = е (015811) and 62 = ч (287886), once each. These glosses were not checked in the review and are not in the key.

## Test

`python control.py`, review of 26 December 2026:

- The 63 values dealt anew 5,000 times: 2 of 5,000 score as well as the table (z 3.8, a Russian three-letter model).
- The six figures of each group taken in all 720 orders: the bureau's order covers 61 pairs, the mean is 46.6; one other order covers as many. The bureau's order has the best score.

So the table fits. The text is short, and this is not a reading.

## What can be recognised

- выезжа[92]т, "leaves", if 92 is е.
- се ло, село, "village", if 80 is е as on p. 140.
- сн оя яб ря has the letters of ноября, "of November", with one я too many.

The rest does not make sentences. пр[62][70]зд looks like приезд or проезд, but 62 = ч from p. 140 does not fit that.

## Transcription doubts

- 533594 (group 17) - read: 533594; checked: image (contributor); 533394 cannot be ruled out and would give ов for о[05].
- 531918 (group 26) - read: 531918; checked: image (contributor); the third figure is an irregular 1, perhaps typed over; only the first pair depends on it.
- 577614 (group 8) - read: 577614; checked: image (contributor); the first 5 has a faint top bar.
- 846421 (group 11) - read: 846421; checked: image (contributor); the third figure is a 6 with a short top, not a 0.

## Prior art

None found: the catalogue entry had no match to a table. The contributor searched the repository, its issues and pull requests on 25 December 2026. A cover sheet on p. 88 (folio 365) says "Zapewne nie Kwadrat" (probably not Kwadrat); it does not say which sheets it means.

## Remaining gaps

- Eleven pairs with no value, and the words around them - blocker: workable; the bureau's glosses on 664/3 p. 140 are not yet in `targets/kwadrat1921/gloss.txt`.
- The missing beginning - blocker: needs-physical-access; another copy of the wire.

## Escalation

- [ ] siblings - radio 600 part 3 (664/4 p. 8, tok nr 1450/ch) and relay 1496 (664/3 p. 110) are of the same traffic; not compared.
- [x] clear-pages - no writing between the lines on this sheet (catalogue entry).
- [x] known-keys - the Kwadrat table fits.
- [ ] print - not searched.
- [ ] key-rebuild - the glosses of p. 140 could give more values.
- [ ] retry - after new values.

## Credit

Tarruck Wheeler (Tarrucks), with Claude (Anthropic), issue #3973, CC BY 4.0: transcription and match of the key. Table: Craig Vander Galien, `targets/kwadrat1921`, from the work of the Polish cipher bureau of 1921. No person has checked the figures, and the review did not compare them with the scan.
