# Three new letters of 1809 (inv. 250, N° 10, 17, 19): rules fixed before the run

Written on 26 December 2026 and hashed in `FREEZE.txt` on our machine (no third-party time stamp) before `inv250.py` was run. The table tested, `../merged_key.tsv`, is the one hashed in `../FREEZE-4.txt`, made before these pages were transcribed.

**Known beforehand.** The three letters and their decipherments were located by Team CIARA (issue #3908). Nobody had published a transcription. The cipher pages were copied before the clear pages were opened, apart from the part of scans 63R, 78R and 49R seen beside the cipher when the scans were displayed, and without the key. No decoding was tried.

## 1. Test (`inv250.py test`), one run

Same measures as `../PROTOCOL.md`, part 5: groups with a sure value; sure values in place; words covered in full. Tables: v4, v5, the merged table.

**Main test:** the sure values the merged table adds to v5, on the three letters together. Passed if at least 0.60 of their occurrences are in place, and more than the 99th percentile of 200 permutations of the added values among themselves. Each letter is also given alone, for information.

## 2. Then, whatever the result: new values

- `open`: the codes left open in `../union.tsv` and met in the three letters are judged again by the rule of `../PROTOCOL.md`, part 3, on all 30 letters. Codes already decided are not judged again.
- `extend`: `hae.extend`, unchanged, on the 30 letters (the 23 training letters, the four former test letters, the three new ones), from the union table. Result: `../merged_key_v2.tsv`. `../merged_key.tsv` is not changed. Every sure value that changes or is lowered is listed.
- `leaveout`: each new letter is left out in turn, the table is extended on all the others, and measured on the one left out. This is the only measure of the new table on pages it has not seen.

No value is changed by hand, and the copies are not corrected after the run. A copying error found later is reported.
