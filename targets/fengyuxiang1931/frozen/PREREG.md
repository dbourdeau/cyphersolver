# fengyuxiang1931: frozen plan for the replay (14 Dec 2026, before the real-key run)

Files frozen below: `transcription.txt` (the method section and its six worked examples as written) and
`key.json` (the rules as the method states them). `decode.py --pre` was run first and is kept in
`verification/pre_freeze_2026-12-14.txt`: plants 500 of 500 (random characters of the two specimen grids, random
marks, encoded and decoded back), and the controls (1,000 random relabellings of the rows and columns of both grids)
reach **6 of 6 in 34 of 1,000**, because five of the six examples encode the same character 木 on a 3 x 3 grid.

So no control bound can separate the real key from chance on these examples, and none is set. The test is a
consistency check only:

- Pass: `decode.py` decodes all 6 codes to the character written on the image AND re-encodes all 6 characters to
  the code written on the image (6/6 and 6/6). Anything less is reported as a failure, with the example named.
- The controls are reported as above, as a measure of how little six examples can show; no statistical claim is made.

efc02cb4d537bf7d8fdd2d53144bad7105d58e431a5f160a56a6093ead4ce650  transcription.txt
b960eb64033b10a936d144ac8dfdacb3d809d67bb940f24b2f9966503f5b927b  key.json
799fa6acfc2159ea497ceaf83ad1af251098cab46b6fa510750233ceb36847c1  decode.py

