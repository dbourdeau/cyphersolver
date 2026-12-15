# Held-out test of 4135 key v7 on OSUNA,CT.8,D.5 frames 41-42 (letter of 10 July 1648)

Frozen before scoring. Nothing from frames 40-42 was used to build any key; key v7 is frozen as hashed below.

Key: results/cs4135/key_v7.json  sha256 a453bfbc0dc9a56f8d9b368b73f240d9b8623606018641b07e152d09b64c8599
Reader O: f041_cipher.txt a26c7f7ab8dcda46250f8e058e11fe357b56a267bf0e8bfa8661f5b6c9bb06f5
          f042_cipher.txt 54e27ec5005683a737e0bdca941e9b39bad05346741443edf879cde64f82b8eb
          f041_margin.txt e78c0665e4654b7ed8cef434679536bcf597e65df31273299e48d61d3444db7c
          f042_margin.txt 8d36601afae5e26e52525f2eaa80257281d49a30d2205a76b474848e89bd1154
Reader P: f041_cipher.txt 5e49079aa94a70501a1832e3da9ee80b67de031f5852f64be2ecff06ed91fad9
          f042_cipher.txt a24ffdd94218a209c555003bf52a99b1e22314b26e422d45664a7fcb9228c4b2
          f041_margin.txt 2e094f2c4b1f4002756747c047228044f5c6422d0032c66d90fa0335c1a51fff
          f042_margin.txt 3fbd08f79ef487413d7f347956e2f0dfdddecbe210b9a356d1c47c5f75aa475c

Command (for R in O, P; each reader's own cipher against that reader's own margin):
  python -m cipherlab decode transcriptions/osuna_ct8_d5_f040-042/reader_R/f041_cipher.txt transcriptions/osuna_ct8_d5_f040-042/reader_R/f042_cipher.txt --key results/cs4135/key_v7.json --min-prob 0.3 --controls 1000 --seed 1 --plain transcriptions/osuna_ct8_d5_f040-042/reader_R/f041_margin.txt transcriptions/osuna_ct8_d5_f040-042/reader_R/f042_margin.txt

Measure: letter accuracy of the key-decoded text against the margin; 1,000 shuffled-key controls (same pieces
dealt at random), seed 1. One measurement per reader, run once; the block is then spent.
Pass if, for both readers: accuracy >= 0.634 AND accuracy >= best control + 0.30.
The level 0.634 = 0.85 x 0.746, the mean in-sample accuracy of key v7 on the ten readings of the letters it was
built on (results/cs4135/fuller_v7/NOTE.md), calibrated and declared before this freeze, as in the #1023 convention.
Declared in advance: frames 41-42 are in the clerk's hand, not the 4135 copyist's, so no scribe map is applied;
the two readings are scored separately (no arbitration). Nothing has been decoded on frames 41-42.
Code: cipherlab at commit 0c691a48a233d24d2f6035b704c18030ea53d2d8 (before this manifest)
  cipherlab/cli.py b0d44741dd9b6a840d87c1bf9b442c006e88cbf9e2be791b0e652f03e634c643
  cipherlab/keyfile.py eb4d7154445eb46c69808a402581eadfd5e2c57e77b2c4846aaa60a7bbaa1a40
  cipherlab/crib.py 19108d2f8121698f2ca619397e1b98fdcc240d3636df6f362e0720072d90baf2
Files are in a private repository and will be published with the result.
