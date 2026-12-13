# The Vancouver bond telegrams, 1916

The [National Archives of India, Foreign and Political, Deposit Cypher 1917 no. 19](https://www.abhilekh-patal.in/Category/ItemDetails/ItemDetails?itemId=9fad20f7-ab22-45f0-9d7a-01bc8da0f2de) holds copies of telegrams intercepted by the Canadian censorship authorities. The year of filing differs from the year of the messages. Lead 2471 in the project's Abhilekh Patal sweep suggested checking for ordinary Chinese telegraph code. That suggestion works for two numerical messages. The four-letter traffic discussed by Colonel Church on scan 12 is a separate problem.

## How to read the copies

Read scan 31 (reference 140511) and scan 22 (32387) from left to right and down the page. Keep leading zeros. Join the groups of five and split in fours starting at digit one. The identical first 24 digits give 中國領事舘鑒, “To the Chinese Consulate”. Both bodies end with 公債局, a day character and 印, the seal. The clear signature on scan 22 names the Bureau of National Loans, while scan 31 says “No signature”. The coded ending supplies that missing information.

Run `python3 decode.py` from this directory. It uses the public [Unihan-derived telegraph table](../sunyatsen/tw.csv) unchanged and writes the raw Chinese, the subsets of codes used and the position tables. No key was recovered and no held-out test was run. The final three and four zeros respectively are outside the reading. Their interpretation as padding is an inference.

The [Academia Sinica day table](https://archives.sinica.edu.tw/freePage/150/32) gives 支 for the fourth and 馬 for the twenty-first. Each falls one day before the date on its intercepted copy. 支電 in the second cable points to a telegram of the fourth. The shared office and day make the May cable a candidate, but there is no explicit month in that reference.

## Transcription doubts

- Scan 31, character 47, starts at digit 185. The last digit of 66394 and the first three of 33758 make 4337, 磺. In 交通磺行 the expected name is 交通銀行. The table gives 6892 for 銀. All four digits differ. The translation marks the candidate and the count excludes it. Scan 31 reads 62 of 63. read: 磺, kept as the marked candidate and left out of the count (交通銀行 expected). checked: image (a GPT-6.2 Sol reader saw 66394 33758 at 300% zoom on the archive scan), decode (tw.csv gives 4337 as 磺 and 6892 as 銀), transcription (the duplicate records PR_000006080323 and PR_000006010493 repeat the same digits).
- none for scan 22: no doubtful sign, 29 of 29 read including the seal, and two readers (Codex and GPT-6.2 Sol) transcribed it independently.

## Remaining gaps

Look for the original or a second copy of scan 31 and check the bank name against the codebook then in use. A GPT-6.2 Sol reader checked selected pages of both duplicate records, [PR_000006080323](https://www.abhilekh-patal.in/Category/ItemDetails/ItemDetails?itemId=bc03228d-58f0-4ef2-9c30-82afc4f6e901) and [PR_000006010493](https://www.abhilekh-patal.in/Category/ItemDetails/ItemDetails?itemId=51e729e1-f890-4850-9717-e3f0632f4bd9). The same sequence 66394 33758 is visible on scan 31 at page scale. Scans 25 and 35–37 repeat the references to Slips A and O. The slips did not appear in the sample. These are parallel scans of the same papers. The best independent check would be the enclosures sent to the India Office with Grant’s letter of 21 September 1916 in the mail packet of 22 September. The separately transmitted alphabetic messages are outside these two texts.

## Earlier work

The Foreign Office letter on scan 29 credits the General Staff of the Indian Army with decoding Vancouver telegrams. The General Staff notes on scans 25 and 35 bear Black’s signature. They record translations on 4 and 8 September respectively. The draft on scans 36–37, A. H. Grant to Sir Arthur Hirtzel, Simla, D.O. 199 G.C., 21 September 1916, places the June telegram in the packet marked Slip A and identifies the 5 May translation as Slip O. Neither slip was found among the 71 scans. The notes establish transmission of the translations but do not establish who personally translated these two wires. No first break is claimed. Andrew Beling directed the search. OpenAI Codex and GPT-6.2 Sol independently read scan 22. Sol transcribed scan 31 and checked the group 33758 at 300% zoom. Codex applied the table, and a second Sol reader reran the script and checked both readings offline. A further GPT-6.2 Sol reviewer checked the numerical records against the saved transcripts and repeated both scripts on 12 December 2026. Scans 53 and 64 are supplementary. Images remain at the archive.

## Supplementary copies

[Scans 53 and 64](OTHER_WIRES.md) cover a job offer and a probable recruitment cable for opera performers. Their readings are provisional and do not enter either document count.
