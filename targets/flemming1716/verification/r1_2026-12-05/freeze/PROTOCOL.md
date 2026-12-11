# Frozen held-out test: Flemming-Manteuffel cipher 1716, key v1 (written 5 Dec 2026, before the held-out page was decoded)

AI agent (Claude Opus 5.5). Local only; nothing posted.

- **Key under test:** `scripts/key_v1.py`. Series 1 (1-100) and named codes copied from the 1925 key slip in the volume
  (HStA Dresden 10026 Loc. 695/03 frame 0005). Series 2 (107-126) continued alphabetically (no j) from the training letter.
- **Training (already decoded):** Manteuffel to Flemming, frames 0390-0391 (pp. 307-308), 19 runs, two blind transcriptions
  (358 of 370 aligned groups agree) settled on the image: `settle/settled.tsv`. Calibration with this scorer: 0.964 against a
  shuffled-key maximum of 0.674 (200 shuffles).
- **Held-out:** copy of Loss (Copenhagen) to Manteuffel, 15 Aug 1716, frame 0313 right page, 6 runs, 208 groups, two blind
  transcriptions (201 of 208 agree), settled on the image without any decoding: `settle/heldout_settled.tsv`. Five groups
  left doubtful are not scored (they break a run into segments). A different writer and letter from the training text.
- **Measure:** `scripts/test.py settle/heldout_settled.tsv 1000 1716`: share of decoded letters covered by a dynamic-programming
  segmentation into words (3+ letters from the lexicon `fr_words.json`, accents stripped, plus a fixed archaic list; 1-2 letter
  words only from a fixed list); codes and doubtful groups are left out. Null: 1000 keys made by shuffling the key's letter values
  over its numbers (seed 1716).
- **Pass mark (set now):** score >= 0.85 AND above the maximum of the 1000 shuffled keys. Anything else is a miss and is reported first.
- Run once. No change to key, transcription, scorer or lexicon after this freeze; any later change is a new version with its own freeze.
