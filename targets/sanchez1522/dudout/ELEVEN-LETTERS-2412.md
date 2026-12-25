# Eight letters copied again by sign form, and read with the adopted table (24 December 2026)

`TABLE-ADOPTED-2412.md` left eleven letters unconverted, because their transcriptions merge look-alike signs. Eight of them were copied again from the images and decoded with `../sign_table_forms.tsv` and `../key_codes.tsv`. **No sign or code value was changed.** R9638, R9643 and R9655 are not converted: we hold no image of them, and none was requested.

**Later the same day:** the images of these three were taken and the letters copied and read in the same way (`THREE-LETTERS-2412.md`). The figures below do not change.

## Method
Same as for the earlier letters (`protocol/eleven-letters-2412/PROTOCOL.md`, in French, written before the copies):
1. Two AI agents copied every line by sign form, without the key, the repository, the earlier transcription or each other's work. They agree on 97.2 % (R9647, mostly `ql` against `qp`) to 99.7 % of the signs.
2. A third agent settled the differences and doubtful signs on the image. The result was hashed, then decoded by `../decode_forms.py`.
3. Two blind agents divided the decoded text into words, without seeing the earlier readings.
4. Strict count: a word is sure if the key spells it exactly, with no code marked "?", no doubtful sign, and both readers giving the same word.

## Results
| letter (1522) | count until now | new copy, old table | new copy, adopted table | the same without names |
|---|---|---|---|---|
| R9607, 14 May | 1,132 of 1,554, 72.8 % | 976 of 1,492, 65.4 % | 1,336 of 1,492, **89.5 %** | 1,294 of 1,437, 90.0 % |
| R9610, 2 June | 693 of 1,137, 60.9 % | 739 of 1,133, 65.2 % | 1,044 of 1,133, **92.1 %** | 1,002 of 1,084, 92.4 % |
| R9633, undated | 1,032 of 1,755, 58.8 % (not counted) | 1,122 of 1,734, 64.7 % | 1,559 of 1,734, **89.9 %** | 1,512 of 1,678, 90.1 % |
| R9636, 30 Sept.-3 Oct. | 754 of 1,193, 63.2 % | 773 of 1,190, 65.0 % | 1,081 of 1,190, **90.8 %** | 1,052 of 1,147, 91.7 % |
| R9639, 15 October | 1,349 of 2,227, 60.6 % | 1,475 of 2,234, 66.0 % | 2,023 of 2,234, **90.6 %** | 1,979 of 2,180, 90.8 % |
| R9640, 23 October | 712 of 1,200, 59.3 % | 764 of 1,199, 63.7 % | 1,079 of 1,199, **90.0 %** | 1,047 of 1,158, 90.4 % |
| R9647, 8 November | 666 of 1,072, 62.1 % | 738 of 1,121, 65.8 % | 1,007 of 1,121, **89.8 %** | 987 of 1,091, 90.5 % |
| R9651, postscript of 13 Nov. | 91 of 146, 62.3 % (counted on R9655) | 92 of 138, 66.7 % | 127 of 138, **92.0 %** | 122 of 129, 94.6 % |
| R9651, 8 November, second copy of R9647 | 685 of 1,099, 62.3 % | 731 of 1,129, 64.7 % | 996 of 1,129, **88.2 %** | 975 of 1,098, 88.8 % |

No letter reaches 95 %, so all are "read in part". R9633 was "decoded, not read" at 58.8 %. It now passes the 60 % bar and enters the count, as the protocol had fixed beforehand.

**fraction_read 0.786 -> 0.904** (20,596 of 22,775). Every counted cipher letter now uses the adopted table. Without R9633 it would be 0.905 (19,037 of 21,041).

The words that are not sure are mostly code groups without a value, words touched by a doubtful sign, and words the tagger does not grade: a code that stands for several words (*Rey de Francia*) counts as three words that are not sure, as in the earlier letters.

## R9647 and R9651's letter of 8 November are one letter
The repository counted both. Their decodes align on 98.9 % of the letters; two different letters of this batch align on 4 to 10 %. The protocol set the bar at 80 %. The letter is now **counted once, by R9647**, as R9643 is with R9640. Counting both would also give 0.903 (21,592 of 23,904).

The pair gives a check of the table that was **not planned**. The two copies often write the same letter with different signs. Aligned on the sign labels alone, a single sign faces a different single sign at 111 places, and the adopted table gives **the same letter at 109** (`protocol/eleven-letters-2412/R9647_vs_R9651.txt`). This covers 15 pairs of signs, for instance `Y0`/`qq` = s (24), `Zt`/`n` = a (13), `&`/`t4` = n (12). It shows that these signs are equivalent, not which letter they stand for.

## Corrections to the record
- **R9647 is dated 8 November**, not 7: the clear line reads *a viij° de nouiembre* (258v.30), like R9651.
- **R9640 is dated 23 October**, not 22: *a xxiij de otubre* (141r.23), like its duplicate R9643.
- **Lines missing from the earlier transcriptions:** R9607 f. 65v line 23, and R9647 f. 258v lines 13 to 15. The new files number the written lines, so references after these points shift.

The older files keep the old dates and numbers. The dates are corrected in `../profile.json`.

## Seen, not applied
- `vud` (ducato) at R9610 132v.03 and 133r.11 does not fit. On the image the last sign is the large curled `dd`, so the group is `vu` + `dd` = *di·e*: *dieron*, *respondieron*. This is a word division of the copyists, not an error of the key. It was seen after the count, so both words stay marked `†`.
- Meanings suggested by the sense to more than one blind reader, for groups without a value: `him` Rome, `go` Holiness, `yec` a papal brief, `na` show, `hag` release or give back, `mag` particular. They are in no file as values.

## Limits
- Copyists, arbiters and readers are AI agents of one model family. **No person has checked the signs.**
- The author had seen the earlier counts and a few lines of the old transcriptions. The agents had not.
- The hashes were not published beforehand, so they have no outside witness.
- The code values were not tested again.
- The signs file of the first four letters was hashed twice before decoding: the first program dropped the additions written above the line in R9607, R9640 and R9647.
- One reader's notation (`{letra-†}` for `{letra†}-`, once in R9607 and once in R9633) stopped the counting program. It was corrected in a working copy; the hashed reading is unchanged.
- One reader of R9651 gave five groups a meaning against the instruction. They are marked `†` and not counted as sure.
- The English translations (`*_en.md`) were not redone. They follow the older readings, which have more gaps.

## Files
`Rxxxx_forms_signs.txt`, `_forms_decode.txt`, `_forms_reading.txt` (count of record) and `_forms_text_es.md`. R9651 has one signs file and two sets of readings, `R9651_8nov_` and `R9651_13nov_`. The older files are unchanged. Copies, settled places, both readers' texts, counts, programs and hashes are in `protocol/eleven-letters-2412/`. Local paths were taken out of the programs and of `CONSIGNE-ARBITRE.md`.

Images: DECODE files collected on 12 November 2026 through Brice Dudout's browser, probably by an automatic loop in it; our log does not say whether robots.txt and the site's conditions were read first. No request was made for this work. No image is in the folder.

## Credits
Key and drawn alphabet: S. Tomokiyo (2025). Code pairings first tried by minimumnz. Calendar: G. A. Bergenroth (1866). The cipher was already known; nothing here is a new cipher.

## Hashes (SHA-256) of the files of record
- `R9607_forms_reading.txt` `1ca5a7e113c158d1d4408cd5361a3f01aca425a83b8299b2d7cf3936808091b6`
- `R9607_forms_signs.txt` `ad1bcc440b3782f50f3f5e0bfbef1be7729626f65fbc47ba83f8e7d4933587de`
- `R9610_forms_reading.txt` `5edbda9d6366ef5d664ab5f43f0611d5b4d883e6390d11ad52edc75c36002fe3`
- `R9610_forms_signs.txt` `08b59982461eb23382fbc5d34b1ba51089ac85c30a7a9c9f3bdfb4149cb7d87c`
- `R9633_forms_reading.txt` `246bde1476d6ed703de2f1f4900c6e92341b75c77df2c15466b4a08b8ad139d0`
- `R9633_forms_signs.txt` `70767f4d1ca6f7ac7815ce303d106b6c68e44ae1aee4f2df1958ddc1378bcbca`
- `R9636_forms_reading.txt` `6e09e49b37f18ccee6c3aa2d118fa30f604d402cfbf6d9e3cf40cc5fa8b69b31`
- `R9636_forms_signs.txt` `c0809edb8c1fda1ad8e36f46eb6c84da14207c349b9720ca3a7fbe58d52e4a0c`
- `R9639_forms_reading.txt` `84229c2e8703b317af5b6266c4e45b89c9a8a47768f5fd017ccee5984774c469`
- `R9639_forms_signs.txt` `68377619c34292cbf677d9ce1fd62a660acf6a0dbd8ba5cd639c95ecdca60abc`
- `R9640_forms_reading.txt` `59c67127d34350151e662b56861e955c1973d393064f94801cd8992900cc7793`
- `R9640_forms_signs.txt` `83c5974897ea5ac4881005a932fcb514089eefff86568ac7cdb75ef87b32e54c`
- `R9647_forms_reading.txt` `a0a3fc128b8dc1d6e731c9070884b5fd932a138f9b41483383cd6160594bbe51`
- `R9647_forms_signs.txt` `0d946ff448808a839e5ae07754381c119b84c76e4b40fb457e5bc88e0a693831`
- `R9651_13nov_forms_reading.txt` `b82f1f540a0b2d82d213c4333cd2249a9f28b643367573a0c8b1eadddebc6ce9`
- `R9651_8nov_forms_reading.txt` `36c341f202bb7934e42c47933634656b38d3d0d7dff749b81e28ca25071808af`
- `R9651_forms_signs.txt` `7fba0fee8be1b6abd15e4651adeaa9a1fa505ac68037a54b4f313136c236b556`
