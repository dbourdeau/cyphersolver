# Höpken–Carlson three-digit code, dispatch of 9 April 1740 (Riksarkivet I/9/25, R0003628): protocol

Written 14 Dec 2026 before any transcription. Reader and analyst: Claude Opus 5.5 (one reader).

**Sources.** The glossed copy, images 93–95: the chancery struck through each cipher passage and wrote Swedish above it. The bare copy, images 97–99: the same passages without a gloss (pairing by shimakaze-maker, issue #2048; checked by Daniel Bourdeau). Images in `sources/raw/hopken_3digit_2026-12-14/` with SHA256SUMS.

**Split.**
- Training: every glossed passage on images 93 and 94.
- Held-out: every glossed passage on image 95.

**Steps, in this order.**
1. Transcribe images 93 and 94, passage by passage: the groups and the gloss above them. Doubtful digits are checked against the bare copy and marked.
2. Build the key from the training passages only (`build_key.py`). A value is *confirmed* when it is seen at least twice and all its readings agree, and *single* when seen once.
3. Freeze `key_frozen.tsv` and `build_key.py`. Record the SHA-256 of both in `FREEZE.sha256` before step 4.
4. Transcribe image 95: groups and gloss, complete, before running any decoder on it.
5. Run `heldout.py` once. It decodes the image 95 groups with the frozen key and compares each group with the aligned gloss letters.

**Pass mark, fixed now.** On the held-out passages, among groups whose value is in the frozen key:
- at least 60% decode to the gloss letters exactly or as a spelling variant (e/ä, o/ö, single or doubled consonant);
- and that share beats the best of 1,000 controls. In each control the frozen key's values are shuffled among its groups.

A miss is reported as a miss. Coverage (the share of held-out groups that have a value at all) is reported separately and has no pass mark.

**Not claimed by this test.** The bare copy repeats the same text, so it is a second witness for the digits only, never a held-out text.
