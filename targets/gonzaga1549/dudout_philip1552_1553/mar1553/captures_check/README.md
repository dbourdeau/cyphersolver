# 14 Mar 1553, cc. 35r-35v and 40r-40v: sign-by-sign check on screenshots taken by hand (22 Dec 2026)

Brice Dudout opened the letter in the library's public viewer (Lodovico) and took these screenshots by hand. The check uses them and nothing else. They are not in the repository.

| screenshot (1794 x 943) | SHA-256 |
|---|---|
| c. 35r, lower part | d47bbfb81f8dcb46f4557efae1030cbedbfa804a3b0bc2eb846a219b752b0110 |
| c. 35v, upper part | b3dab55e01894e9dc627113f1a10875c4b630dd3f88318eecb3fe2d1e7171916 |
| c. 35v, lower part | 2a3a0b8553f0b2ef957320bd24761f0e45b487fba36f2b13562f154bfed20b03 |
| c. 40r, top | cb763f960810d536d35dcd70f2c5d93f32f3b326e9d0cb8e07c229427e78933e |
| c. 40r, middle | 781bdae736291c4c85bd447f70fc65ee50745512527d1dbae8630931141bd591 |
| c. 40r, bottom | 7a6534a31adc42ba07edec14646defdc8274281ef0b5c14e60a9720ff50f5cfe |
| c. 40v, top | f5ce88a127b6835fdabdcd11deaaa18d601fb5a9125d505c1d2a614e1ee3800d |
| c. 40r, top, viewer caption 0040r | 6bbe08445d81cf3c762a35d8ea5511ab91cc2cf37373a3e9f69a21494c142a9a |
| c. 40r, middle, with caption | 028bc618dfdf89e932b98e68b072b996dae3b89827ff4667a2a82b66a26d2edc |
| c. 40r, bottom, with caption | 10c5f8803d3487eaf31cc20ff85ccf28fa7b80b0c51de58d662f17ae32dc3d47 |
| c. 40v, top, viewer caption 0040v | 684e35c73079772747c971e77dce6d06259aeb5ff68186bdc518bdb0823e7d71 |

The four files with the caption were used only for the folio numbers.

## Coverage
All 64 cipher lines of our transcription are on the screenshots: 15 on c. 35r, 18 on c. 35v, 23 on c. 40r, 8 on c. 40v. On c. 40r, line 12 (B30) is cut between two screenshots and the viewer's banner hides the lower half of B30.11-19, so marks below those signs could not be seen. The top of cc. 35r and 35v is not shown; our first reading has only clear text there. The clear sheet cc. 37r-38r was not checked: it is quoted from Andrew Beling's transcription.

## What was done
1. cc. 35r-35v: an AI agent (Claude Opus 5.6) wrote down the lines by shape, with no values, before opening our sign file, reading or key (`blind_shapes_c35.txt`).
2. cc. 40r-40v: the same agent had by then opened our signs, so a second, fresh agent (same model) did this part from the images alone (`blind_shapes_c40.txt`). Headers and notes in both files are in French. Hashes and times: `FREEZE.txt`, our own record.
3. `compare.py` aligned both with `../signs_reader1.txt` (`compare_output.txt`). The places that differ were looked at again at 6x, not blind.

## Result
- Same signs in the same order on all 64 lines, apart from the nine places in `corrections.tsv`. Three change the text: *no solo* (not *no i solo*), *manera* (not *minera*), *mano pues* (not *mano ni pues*). In all three the Spanish sheet agrees with the correction.
- One change goes against the sheet: C37.11 is not the sign for r, so the cipher has *enbia[r]* with a sign that has no value.
- Counts, before and after: 1,340 signs, 38 cancelled, 5 sentence strokes; now 1,338 signs, 39 cancelled, 6 strokes.
- `../signs_reader1.txt` is left as frozen, and the score of record (0.926) was measured on it. On the corrected file `../signs_checked.txt` the same measure gives 0.927 (0.9263 before, 0.9266 after). That is not a new test.

## Notes on shapes
- B02.11 `DC`: the two dots near it belong to the cancelled sign of the line above (B01.15). The numeral itself has no dots.
- A02.9 (`o+`, ge) is a small ring crossed by a slanting stroke; B01.14 and B17.10 have a horizontal bar. The value fits the sheet (*gente*).
- A05.1 and A13.6 have the same wavy crossed bar with a loop; the first reading has to and pro, by the sense.
- B29.13 (`y+`) is written over and blotted; C47.3 (`T+`) is written over another sign; C38.18 (`8p`) has an open upper loop. The first reading is kept.
- A14.18 is a plain n sign: *Antonin* is the clerk's.

## Limits
- All transcriptions are by the same AI model. They are not a human check.
- The blind passes name shapes only; they are not a second blind reading of the words. The status stays "decoded, not read".
- The second look and the corrections were made with the first reading in view.
