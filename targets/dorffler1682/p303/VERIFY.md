# How the transcription was made and checked

All readers were AI sessions (Claude) given only the page image, with no key, no decode and no other file.

1. Readers A and B each transcribed the whole page (27 lines, 352 groups). They agreed on 332 of 352 groups. Reader C read the 15 lines where they differed. Files: `work/blind/A.txt`, `B.txt`, `C.txt` (each also has the reader's reading of the clerk's interlinear line).
2. Rule, fixed before decoding: the first reading of a group is the one most readers gave first (A where no two agree); every other reading any reader gave is kept after a slash (`work/blind/consensus.py`). That text was frozen: `work/transcription.txt`, SHA-256 `0db5df31312b4eb20e38278a38bb9c20d4f967fdfdf4c50240731eb129c74875`. 57 groups carry an alternative.
3. The key was applied. In 8 places the first reading gave no word and another reader's reading did; that reading is taken (`work/edits.tsv`, kind `alt`).
4. The crop readers A to C had was cut at the binding. Reader D read the first group of every line and twelve lines in full on a wider crop, after the first decode but without key or decode (`work/blind/D.txt`). One reading is taken from it (kind `later`: R19 group 1, 231 for 31).
5. Six groups give the word only with one digit changed against what every reader saw (kind `slip`). They are not changed in `transcription_1682-12-06.txt`; the reading marks them.
6. A person (Andrew Aymeloglu, 9 Dec 2026) read 15 doubted places from enlarged crops that showed no candidate reading (`work/places.tsv`, `work/human.tsv`). He read 96 and 346 (R16), read 34, 63 and 34 at three slip places as the AI readers did, read `87.92.59.131.26` (R11) and `88.34.60` (R20) as frozen, read 45 at the start of R20 (so 215, und, is not taken), and could not see a digit before the 3 at the start of R19.

`python3 work/verify.py` checks the hash, every edit against the frozen text, that `work/words.txt` is exactly the key output, and the word counts (`work/counts.json`).
