# External records checked on 13 December 2026

The [Cryptoole API](https://cryptoole.satoru.net/api.html) returned 7,070 unique cipher records. I requested type=cipher, sort=date and limit=200 in steps of 200 starting at zero. Filtering for status=open and excluding records with cyphersolver among their sources left 108. Three source IDs were absent from the local 644-record snapshot. None supports an additional calendar entry.

| Cryptoole ID | Source | Disposition |
|---|---|---|
| IT1584-6 | [Milanese ciphers](https://cryptiana.web.fc2.com/code/unsolved.htm#:~:text=Milanese%20Ciphers%20in%20BnF%20it.1584) | The collection-level pointer overlaps [solved item 236](../../SOLVED_CATALOGUE.md), which covers 16 letters in BnF italien 1584, ff. 13–143. Check individual folios against the clear copies before proposing any remainder. |
| XX1628-14 | [DECODE R4336](https://de-crypt.org/decrypt-web/RecordsView/4336) | The [Rusdorff investigation](../../targets/rusdorff1625/NOTES.md) dates this to 1625 and records the reading. See solved item 188. |
| XXXXXX-184 | [Cryptiana WWI pointer](https://cryptiana.web.fc2.com/code/unsolved.htm#:~:text=WWI%20Messages) | The [WWI repository](https://www.ww1ciphers.com/messages/undeciphered) has 873 distinct message links in this capture, all present in the preceding 881-link capture. Removal from the list alone does not establish a solution. |

## A specific partial reading

[ADM 223/762, 2 December 1917, no. 4](https://www.ww1ciphers.com/message/tna-adm223-762-19171202-no4-afb) is absent under that exact URL from the catalogue. The repository reports a single body assignment out of 67 positions and identifies Beachy Head in the decryption table. The address is annotated separately. Hold as partly read under [the vetting rules](../VET.md), even though the series browser includes it among undeciphered messages.

## Comparison fingerprints

SHA-256 over unique strings sorted in Unicode order, UTF-8, one LF after every line. Cryptoole uses the id field. The WWI lists use the original href strings containing /message/.

| Set | Count | Digest |
|---|---|---|
| Local Cryptoole IDs | 644 | e762102fd2b16c40beb743cea0a2cdacb7cf4a829a6ae7af0da67b2289844110 |
| External open Cryptoole IDs | 108 | dac2984dcf2bf56d73147e00dae925a741afe72c0f5a823b5aba81ef37f43428 |
| Earlier WWI links | 881 | e5556ee73873b0b8d20ad5ecb118130b70f5ccf1783c508133b4d14fe8de99b9 |
| Current WWI links | 873 | aa722e678182e7a05e1b2bb978c4fa07d19cfb9227848eebbbb32ea17a2976ad |
