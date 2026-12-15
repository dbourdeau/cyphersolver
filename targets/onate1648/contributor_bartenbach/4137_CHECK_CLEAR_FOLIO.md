# 4137 clear-folio check — reproduction record (2026-12-08)

Reproduces the figures posted in issues #1504 and #1506 (NOTES "Tests"). One command:

    scripts/check_4137_folio.sh results/cs4135/key_v5.json     # seed 0 (default)

Setup: reader M's transcription of the 4137 cipher (f218, f219, f222) with the 4135-hand homophone map applied
(`transcriptions/cs4135/scribe_map.json`), decoded with `--min-prob 0.3` (the same threshold as the line-by-line
decryption), compared letter by letter with `results/cs4137/submission/clear_copy_f220-221.txt`;
300 shuffled-key controls, seed 0.

| key | coverage | letter accuracy | controls (mean / best) | independent of the folio? |
|---|---|---|---|---|
| v5 | 94% | **82.1%** | 12.5% / **22.3%** | yes (posted figure, reproduced exactly) |
| v6 | 96% | 85.4% | — | no: took values from the folio |
| v7 | 96% | 86.4% | — | no (contains v6); the 11 new v7 values come from other letters' margins |

Note: without the scribe map and at the default `--min-prob 0.5`, coverage drops to ~70% and accuracy to ~60%;
that is a different setup, not a discrepancy. Seed sensitivity of the best control (v5): 21.1–23.8% over seeds
0, 2, 3, 7, 42, 2026, 12345.

Input SHA-256:
- f218_cipher.txt a6f8169ff714a986216e8bdee91569c8bcab7fd576423c743a35ae39f2715df4
- f219_cipher.txt 962f7ef68b9304ded8f9e5667efb01560821fa2f99f0faddead30786c2ab73ff
- f222_cipher.txt 06e00ec0e0a698b42c97d4235b335a8c99545a88e58635288150f2cf96a8fa85
- scribe_map.json 10aa9b6eb54f2629d6dc5a6f8fcb8e0a1b145ecf304f52b68bb828f4f10a0cc5
- clear_copy_f220-221.txt 0d9aa7720737652f56cca62c0b80ad447e3d8d8cb114896f30ff13d4243901f6
- key_v5.json 0f5c2aaadc912bf20fb785e5b01c642dcdde762719999e7edacdc9a894551646
- key_v6.json d6b5e7c2db9a5ccded1a9478d50ebef92915419c2d8c6f066669af818ed7fb2e
- key_v7.json a453bfbc0dc9a56f8d9b368b73f240d9b8623606018641b07e152d09b64c8599

Model: claude-opus-5-5 (medium effort).
