# kwadrat1921no1445: Second Army relay 1445, RAK and 6 NG, 19 November 1921 (catalogue 6982)

Status: in progress. Decoded, not read: the published Kwadrat table gives a letter or figure for 61 of 72 pairs, but only a few words can be recognised.
Method: read after matching with key from external sources (the table of `targets/kwadrat1921`, applied unchanged).

## The document

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.664, part 3, [PDF p. 109](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=109), ink folio 386: typed strips, Polish Second Army relay no. 1445 of 19 November 1921, 16.50. The operator writes "poczatku brak" (the beginning is missing). 36 six-figure groups are left. The service line has tok nr 1452/ch. The scan is linked, not copied.

[Transcription](transcription.txt) · [key](key.tsv) · [output](decryption.txt)

## Key

In a group abcdef the two pairs are (b-a)(c-f) and (d-a)(e-f), each figure modulo 10; 313734 gives 89 49, од. This is the Polish bureau's rule (I.301.8.664/3 p. 53). `key.tsv` is the table of `targets/kwadrat1921` with nothing added. `python decode.py` writes the output.

Eleven pairs have no value: 80 and 11 twice, 05, 07, 62, 70, 75, 92 and 95 once. 

`gloss_607_600.txt` has the bureau's pencil letters on 664/3 p. 140 (radio 607, part 4) and 664/4 pp. 9 to 13, 501 groups, copied by the contributor (issue #3973, 27 December 2026, CC BY 4.0) in the form of `targets/kwadrat1921/gloss.txt`. Counted again by the review: where `key.tsv` has a value, the pencil agrees 846 times of about 870. For pairs without a value the file gives 97 = к (14 times), 34 = the figure 6 (9 of 10), 13 = н (5 of 6), 62 = the figure 4 (2 of 3), 50 = the figure 5 (2 of 3). 80 is е once and а once, so it stays open. 62 = ч, given here before, was a misreading. Of the eleven open pairs of this wire only 62 gets a likely value, and 95 = а stands once. 05, 07, 11, 70, 75 and 92 have none. The glosses were not compared with the scans, and `key.tsv` is unchanged.

## Test

`python control.py`, review of 26 December 2026:

- The 63 values dealt anew 5,000 times: 2 of 5,000 score as well as the table (z 3.8, a Russian three-letter model).
- The six figures of each group taken in all 720 orders: the bureau's order covers 61 pairs, the mean is 46.6; one other order covers as many. The bureau's order has the best score.

So the table fits. The text is short, and this is not a reading.

## What can be recognised

- выезжа[92]т, "leaves", if 92 is е.
- сн оя яб ря has the letters of ноября, "of November", with one я too many.

The rest does not make sentences. пр[62][70]зд looks like приезд or проезд, but 62 is probably the figure 4. село ("village"), named here before, rested on 80 = е, which is doubtful.

## Transcription doubts

- 533594 (group 17) - read: 533594; checked: image (contributor); 533394 cannot be ruled out and would give ов for о[05].
- 531918 (group 26) - read: 531918; checked: image (contributor); the third figure is an irregular 1, perhaps typed over; only the first pair depends on it.
- 577614 (group 8) - read: 577614; checked: image (contributor); the first 5 has a faint top bar.
- 846421 (group 11) - read: 846421; checked: image (contributor); the third figure is a 6 with a short top, not a 0.

## Prior art

None found: the catalogue entry had no match to a table. The contributor searched the repository, its issues and pull requests on 25 December 2026. A cover sheet on p. 88 (folio 365) says "Zapewne nie Kwadrat" (probably not Kwadrat); it does not say which sheets it means.

## Remaining gaps

- Eleven pairs with no value, and the words around them (62 = 4 and 43 = 9 now verified from George Lasry's reading, below; 92 = е and 11 = ы one-place values) - blocker: workable; more glosses of the bureau may stand on other Kwadrat sheets. Those of 664/3 p. 140 and 664/4 pp. 9 to 13 (`gloss_607_600.txt`) do not settle them.
- The missing beginning - blocker: needs-physical-access; another copy of the wire.

## Escalation

- [x] siblings - compared by the contributor, 27 December 2026. Radio 600 (664/4 p. 8, tok nr 1450/ch) goes to 5 SS and is another message of the same morning. Relay 1496 (664/3 p. 110) is part 2 of a message from RAK to 6 NG; this table does not read it.
- [x] clear-pages - no writing between the lines on this sheet (catalogue entry).
- [x] known-keys - the Kwadrat table fits.
- [ ] print - not searched.
- [x] key-rebuild - the glosses of p. 140 and of 664/4 pp. 9 to 13 copied; new values for other pairs, only 62 for this wire.
- [x] retry - with 62 = 4 no further word can be recognised.

## Credit

Tarruck Wheeler (Tarrucks), with Claude (Anthropic), issue #3973, CC BY 4.0: transcription and match of the key. Table: Craig Vander Galien, `targets/kwadrat1921`, from the work of the Polish cipher bureau of 1921. No person has checked the figures, and the review did not compare them with the scan.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- CAW-WBH, I.301.8.664/3, p. 109, 19 November 1921: https://www.ww1ciphers.com/m/2926 (Groups read: site 36 of 41; Cyphersolver 0 read (letters decoded, not read)). Credit asked: Modern decryption by George Lasry, December 2026, after a decoding by Tarruck Wheeler (Cyphersolver, 25 December 2026) with the table of the key word КВАДРАТ of Craig Vander Galien

## Verification of George Lasry's readings (30 December 2026)

His reading of this wire (ww1ciphers m/2926: "[…] сдачи […], который выезжает 19 […] ноября […]") was checked pair
by pair: `decode.py` and `key.tsv` on our `transcription.txt` (`lasry_verification.tsv`, `lasry_verification.md`).

- Every pair he reads where `key.tsv` has a value gives his letter. He goes further on 8 pairs.
- Verified: 62 = 4 (the bureau's glosses give the figure 4, 2 of 3) and figure 43 = 9 (19 against the clear date
  19/11 of the sheet).
- Plausible, not verified: 92 = е (one place, выезжает) and 11 = ы (two places, only one makes a word).
- Not taken: 80 = о at two places (the glosses give е and а, and neither place makes a word); 05 = в, which rests on
  his reading 533394 of our 533594 (group 17, already listed under Transcription doubts).
- Counts: ours 61 of 72 pairs with a value, no words read; his claim 36 of 41 groups; verified 2 pairs more (63 of 72).
  The output still does not make sentences, so the wire stays decoded, not read; there is no fraction_read to raise.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.664/3, p. 109, 19 November 1921](https://www.ww1ciphers.com/m/2926). 50% of the words of his text stand without brackets. Our own key on our own transcription gives 12% letter for letter. State kept.
