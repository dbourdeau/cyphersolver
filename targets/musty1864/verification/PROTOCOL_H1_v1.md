# Held-out test H1 of the Musty figure key (written before the training run)

Written 2 Dec 2026, about 22:10 Eastern, by an AI agent of ours (Claude Opus 5.5), before `heldout_musty.py train` was run.

## What is already known, and what this test can show

The key (figures 1-9 = a e i o u l m n r, every other letter plain) was first found the same day by a hill-climb over the
whole diary, and seven of its nine values had been published in 2018 by the Clements Library from two words in Musty's
letters. So the answer is known before this test. What the test adds is narrower: that the same mechanical search,
run on the first half of the diary only, gives a key that reads the second half far better than any other assignment
of its letters. It is a check that the key is not fitted to the text it was found on; it is not a blind solution.

## Tokens

- Words that hold at least one figure 1-9 and that the two blind transcribers (AI readers who worked without the key
  and without each other's files) wrote identically. These carry no bias towards the key. Some are misread (the
  settled transcription corrects 43 of them on the image); misreadings can only lower the score.
- Training: diary pages 2-6 (entries of 25 June to 31 July 1864), 271 tokens, `train_tokens_v1.txt`.
- Held out: pages 7-12 (6 Aug to 16 Sept 1864), 320 tokens, `heldout_tokens_v1.txt`.

## Steps

1. `python heldout_musty.py train`: 40 random-start hill-climbs (seed 1) on the training tokens only; the best key is
   written to `key_v1.tsv`. Whatever it gives is frozen as it is.
2. Freeze protocol, token files, key and script with `tools/holdout/freeze.py` into `MANIFEST_H1_v1.sha256`; send only
   the manifest's SHA-256 to FreeTSA (RFC 3161) and keep the reply `MANIFEST_H1_v1.sha256.tsr`; commit.
3. `python heldout_musty.py measure`, once: share of held-out tokens whose decoding is in the word list
   (/usr/share/dict/words, web2, plus "a" and "i"; hash fixed in `PROTOCOL_H1_v1.json`). The null is every other
   assignment of the nine frozen letters to the nine figures (362,879), scored exactly, not sampled.
4. Pass: score at least 0.75 and no other assignment scoring as high. A miss is reported as a miss.

The upstream `tools/holdout/measure.py` is not used for the score because its controls shuffle the values of every
code in the passage; here most letters are written plain and only the nine figures are substituted, so the fair null
permutes the nine figure values and leaves the plain letters alone.
