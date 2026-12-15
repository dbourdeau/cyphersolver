# wangqinquan1933: frozen plan for the replay (14 Dec 2026, before the real-key run)

Files frozen below: `transcription.txt` (keys and ten worked examples as on the images) and `decode.py`.
`decode.py --pre` was run first (`verification/pre_freeze_2026-12-14.txt`):
- Plants: 3,000 of 3,000 round trips.
- Controls: 1,000 random keys (random grid labels, random digit substitution, random add/subtract keys). They give
  0 of 10 examples exact in 953 cases. The best is 3 of 10, because the five grid examples share one plain code.

Stated before the run: while reading the images the agent noticed that two examples may not follow their own keys.
- S1 (統密): 0352 is written as giving 7543. The written table gives 7593.
- A2 (報密): 5234 is written as giving 5964. The written key -0570 gives 5764.

The transcription keeps what is written.

Test, one run: count the examples whose encipherment equals the cipher written on the image, and the digits that
agree. Pass mark: at least 8 of 10 examples exact, and more than the best control (3 of 10). Every example that
differs is listed with its digits. Nothing in the transcription is changed after this freeze.

b8b0ab30a3c6a50121e67a39260b81cf7b271d2668aa9ac4492aa5e6da3d2ea7  transcription.txt
01d9f67b9c495af21e29f9f255013363619accab4138e93a40ce239a757a69e7  decode.py

