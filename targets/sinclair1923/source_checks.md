# Sinclair’s itinerary and the search for the telegram code

Harry Sinclair’s April 29, 1922 telegram mentions Thursday. He reached New York the following Thursday, May 4. News reports trace the trip day by day, but the news reports say his son’s illness prompted the journey home. The reports establish where he went. They supply neither the intended meeting place in Saturday’s wire nor a translation of its codewords. The later telegrams also remain unread. [April 29 telegram](https://texashistory.unt.edu/ark:/67531/metapth1891750/) · [May 4 arrival, reported May 5 on p. 1](https://gateway.okhistory.org/ark:/67531/metadc78086/m1/1/)

## What happened after the April wire

| Date | Evidence |
|---|---|
| April 29, Saturday | The U.S. chargé reported that Sinclair had arrived in Mexico City on April 23 and taken part in petroleum negotiations. Sinclair sent his telegram from Mexico City to Zevely in Washington. [Diplomatic dispatch](https://history.state.gov/historicaldocuments/frus1922v02/d591) · [Telegram image](https://texashistory.unt.edu/ark:/67531/metapth1891750/m1/1/) |
| April 30, Sunday | A Mexico City dispatch says Sinclair left at noon with J. W. Van Dyke for New York because his son was seriously ill. [Wichita Daily Times, May 1, p. 2](https://newspapers.swco.ttu.edu/bitstreams/fab11519-6ed7-4b78-9d97-c428e744b694/download#page=2) |
| May 2 and 3 | His car passed through Palestine, Texas, on Tuesday. He reached St. Louis on Wednesday morning and left at noon, expecting to reach New York the next day. [May 2 dispatch](https://newspapers.swco.ttu.edu/bitstreams/adc039a2-48c0-4416-beee-ca85f992284c/download#page=1) · [May 3 dispatch](https://newspapers.swco.ttu.edu/server/api/core/bitstreams/656fa891-3afe-426b-896d-92d69d33a082/content#page=1) |
| May 4, Thursday | A New York dispatch reports his arrival and quotes him about the unfinished Mexico City meetings. The report gives no four-o’clock appointment with Zevely. [Morning Tulsa Daily World, May 5, p. 1](https://gateway.okhistory.org/ark:/67531/metadc78086/m1/1/) |

In the October 1, 1923 wire, the addressee’s presence in Cheyenne can be explained independently. On September 25 Zevely wrote Fall that the motion to dismiss the Taylor case would be heard there on October 1. His letter also discusses other business. It does not reproduce the document quoted in Wahlberg’s wire. [Zevely’s letter, second page of text](https://texashistory.unt.edu/ark:/67531/metapth1891731/m1/3/) · [Wahlberg telegram](https://texashistory.unt.edu/ark:/67531/metapth1891738/)

## Test of a contemporary oil-industry code

Charles E. Stubbe’s *1919 General Cipher Code* lists cable addresses for Standard Oil offices. Its printed rules prescribe five-letter words for U.S. domestic telegrams. Two five-letter words can be combined into ten for international use. The permitted change of the fifth or tenth letter to A leaves that length intact. The October wire alone has 34 distinct coded forms of lengths other than five or ten. The book cannot give an ordinary direct decoding of the message. The 1920 ABC sixth edition likewise specifies five-letter words. [Stubbe’s rules, PDF p. 6](https://tile.loc.gov/storage-services/public/gdc/00400512528/00400512528.pdf#page=6) · [Cable addresses, p. 7](https://tile.loc.gov/storage-services/public/gdc/00400512528/00400512528.pdf#page=7) · [ABC sixth edition, introduction and printed specimen](https://jmcvey.net/cable/scans/ABC.htm#32101068315314)

We checked all three five-letter forms in the 1923–24 telegrams against the alphabetical entries in Stubbe. Each lies between two consecutively numbered entries. None ends in A.

| Received form | Entry before | Entry after | Printed page |
|---|---|---|---|
| FIBEL | 053763 fibdw | 053764 fibeu | [179](https://tile.loc.gov/storage-services/public/gdc/00400512528/00400512528.pdf#page=189) |
| KUBEL | 103933 kubcm | 103934 kubfg | [358](https://tile.loc.gov/storage-services/public/gdc/00400512528/00400512528.pdf#page=382) |
| VYMOR | 206591 vymnz | 206592 vymox | [666](https://tile.loc.gov/storage-services/public/gdc/00400512528/00400512528.pdf#page=694) |

GLADSOMELY is the only ten-letter codeword in the April wire. Even allowing a pair of five-letter words, neither half works. GLADS falls between 063477 *gladi* and 063478 *glafe*. OMELY falls between 138014 *omelg* and 138015 *omemd*. Neither half ends in A. This rules out the proposed book without guessing the place Sinclair wanted Zevely to meet him. [Stubbe p. 213](https://tile.loc.gov/storage-services/public/gdc/00400512528/00400512528.pdf#page=223) · [p. 448](https://tile.loc.gov/storage-services/public/gdc/00400512528/00400512528.pdf#page=474)

## Which printed matches carry meaning?

Two scans of the fourth edition of the ABC code match **9 of 12** distinct April spellings after allowing the four spelling alternatives used by Dudout. The printed test is decisive. Entry 01308 gives ARROGANCE as “Do not assist”. On the wire that would follow MONDAY, THURSDAY and MONDAY again. Entry 01955, BLAMEFUL, concerns cleaning a ship’s bottom in port. Neither gives connected sense. [ABC fourth edition, p. 27](https://archive.org/details/abcuniversalco00clau/page/27/mode/1up) · [p. 40](https://archive.org/details/abcuniversalco00clau/page/40/mode/1up)

Three unusual words in the October wire occur in George Ager’s *The Telegram Code*, third edition, **1880**. ANCHORA appears in a miscellaneous table, FIBEL in a table of margins, and RESUDINO in a table for orders, prices and sales. The printed entries in this copy provide words and numbers. Their presence cannot tell us what Wahlberg meant by them. The telegraph bureau subsequently distributed a list of earlier commercial works whose admissible words had been incorporated into the 1901 Berne vocabulary. Identifying a shared vocabulary in the wire therefore does not establish which book supplied its meanings. [Ager p. 94](https://archive.org/details/telegramcodecon00unkngoog/page/n122/mode/1up) · [p. 358](https://archive.org/details/telegramcodecon00unkngoog/page/n386/mode/1up) · [p. 509](https://archive.org/details/telegramcodecon00unkngoog/page/n537/mode/1up) · [Bengal Chamber of Commerce report, PDF p. 166](https://www.granthsouthasia.in/upload_files/collectionData/attachment/BCCI_Report_1903_Vol%20II.pdf#page=166)

## Reproduce the word search

Run `python3 screen_words.py /path/to/ocr --fetch` from this directory. The [manifest](screen_words.tsv) gives every Internet Archive identifier, the SHA-256 of the OCR bytes, and the words found. A dash denotes no matches. Omitting `--fetch` checks an existing local copy.

I searched 106 public OCR files, including repeat scans of the same edition. On December 11 the Archive metadata query below returned 117 records. I obtained 105 files under the standard identifier-based OCR filename and added the separately located Ager volume. The other twelve records were not tested. Some search records cover specialized trades or related works. This is a word search across the entire OCR, including ordinary prose and the plaintext side of code tables. A hit qualifies a book for inspection only. OCR errors can conceal a printed match.

The metadata query was:

```text
mediatype:texts AND (subject:"Cipher and telegraph codes" OR title:("telegraphic code" OR "cable code" OR "cipher code" OR "telegraph code")) AND date:[1850-01-01 TO 1925-12-31]
```

The April column counts each received word at most once, accepting the four alternatives set out in the script. The later column uses 65 distinct, unambiguous codeword spellings shared across the October and January lists. It excludes the three uncertain January transcriptions. Six later words is the largest overlap in this search. These results extend [Dudout’s November screen](codebook_screening.md). The counts of cipher words read on the three wires remain 0/15, 0/56 and 0/18.
