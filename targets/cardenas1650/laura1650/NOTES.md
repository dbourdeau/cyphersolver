# laura1650: Diego de Laura, Genoa, to Pedro Coloma, two duplicates in cipher of 18 March 1650 (AGS EST,LEG,3605,103 and 107)

Status: no write-up (2 January 2027). Both letters have a clear copy of the same day in the same bundle (nos. 102 and 106), so there is no new reading, and the cipher is one that is held: table A of `../key_A.tsv`, which is K2 of [albornoz1648](../../albornoz1648/NOTES.md). Carlos Ortega (coforfe), with Claude, issue #6037, 1 January 2027; CC BY 4.0, repository [carta-laura-1650](https://github.com/coforfe/carta-laura-1650).

## Documents

| | shelfmark | PARES | state |
|---|---|---|---|
| cipher | AGS EST,LEG,3605,103, image 1 | 3679283 | already solved at the time: clear copy 102 |
| clear | EST,LEG,3605,102 | 3679276 | copied by the contributor |
| cipher | EST,LEG,3605,107 | 3679325 | decoded, not read: the clear copy 106 was not opened |

Images seen by the contributor in the PARES viewer. None is in this folder, and none was opened in the review.

## What letter 103 says

The Marquis of Caracena, governor of Milan, has asked the Republic of Genoa to arrest some men who killed a soldier of the castle of Tortona. The Republic would be glad to, but remarks that he did not write to it himself. He answers that the governors before him did not write either, because of the form of address that the Republic claims, and that he will change nothing without an order of the King. Diego de Laura is secretary of the embassy in Genoa; Pedro Coloma is secretary of the Council of State in Madrid.

## The key

The contributor made his table (`key_laura.tsv`) from 103 against 102 alone and froze it. Then he compared it with the published keys of 1640 to 1652 and found that it is table A. His plan said to stop there, so the test on 107 against 106 was not run.

- Of 105 signs, by his count: 65 have the same value as in table A or K2, 5 differ in spelling only, 10 stand in table A without a value, 2 differ (136, and the sign f, probably a miscopied *p*), 23 are in neither table.
- **23 is too high.** The crossed x, *que*, is already in `../../albornoz1648/key_K2b_additions.tsv`, where it is written as a cross. The same file has *y* = f, which may be his small g with a curl. K2b was not in his comparison.
- Five values, 153 *orden*, 179 *quenta*, 180 *quanto*, `hac` *haviendo* and `p` *x*, were also found in the letters of Cárdenas with their decipherments (issue #5969).
- The table stays in this folder. `../key_A.tsv` is not changed: the counts of the letters of Cárdenas are replayed from it.

So the secretary in Genoa, Cárdenas in London and the Albornoz embassy in Rome had the same cipher. That it was a general cipher is inferred.

## Counts

| | signs | table A alone | `key_laura.tsv` |
|---|---|---|---|
| 103, against 169 words of 102 | 348 | 78 words; 97 signs without a value | 163 of 169 words; the other six differ only in spelling (*Carazena*, *ofreze*, *desseavan*, *inobaba*, *V.m.*) |
| 107 | 270 | - | 46 signs without a value, 31 when table A fills in; about 95 of about 126 words whole, by eye |

The figure for 103 is no test: the table was made from that text. `decryption_107.txt` has phrases in sensible Spanish ("compañia de Juan Bautista", "partiendo ... obligado del aprieto en que se hallaba"). K2 and K2b give two more values there: 12 = d (*Juan Andrea*) and 15 = g (*grandes*). They are not in his table.

## Transcription doubts

- `g`, `g&`, `g~` (103 and 107) - read: three signs; checked: image (contributor, second look), decode; see `corrections.md`.
- `f` in *excelencia* (103, one place) - read: x; checked: decode; probably a miscopied `p`.
- `En?` (107, l. 1) - read: not decided; checked: image (contributor); may be a clear word.

## Remaining gaps

- 107 against its clear copy 106. Blocker: workable. It would be a real test of `key_laura.tsv`, which was closed before.
- The images against the copies. Blocker: workable; one AI agent made them, and no person has checked.

## Files

`transcription_103.txt`, `transcription_107.txt`, `clear_102.txt`, `key_laura.tsv`, `compare_keys.tsv`, `decryption_103.txt`, `decryption_107.txt`, `corrections.md`, `PROTOCOL.md`, `translation.md` (ours).
