# CONTROL_PREREG v1.0: word-level control for ZbPop 317, Polish 1772 series (key_v1 unchanged)
Written and stamped BEFORE the next held-out page is drawn, transcribed or decoded. Applies to that page only. s221R (failed: strict 57.5%, controls not rank 1) stays the figure of record for its page and is not re-scored under this rule.

## Lexicon (independent of our decode and of the key)
- Source: Stanisław Staszic, "Przestrogi dla Polski" (1790), Wolne Lektury plain text, file corpus/przestrogi.txt (md5 recorded in the stamp manifest), body text only (cut at the Wolne Lektury footer line "-----").
- Lexicon = every word type of length >= 4 after normalisation. Nothing from key_v1, the decodes, the readings or Krasicki/Niemcewicz verse is added.
- Normalisation (applied identically to lexicon and decode): lowercase; strip diacritics (ą→a, ć→c, ę→e, ł→l, ń→n, ó→o, ś→s, ź→z, ż→z); j→i; y→i; v→w; keep letters a-z only.

## Metric J (junction words)
Decode the first 120 groups (page order, transcription as frozen) with key_v1 and its rules; drop nulls and no-value groups; normalise each value; concatenate, remembering the boundaries between values.
A "junction word" is a span of the string that (a) is a lexicon word and (b) contains at least one value boundary strictly inside it. Choose the set of non-overlapping junction words that maximises total covered letters (dynamic programming). J = covered letters / total letters.
J rewards only words built ACROSS code values: a single-value word (e.g. "Minister") scores nothing, so shuffles that keep whole-word values gain nothing from them.

## Controls
- 5,000 key shuffles (values permuted among the codes of key_v1) and 5,000 ciphertext shuffles (the 120 groups permuted), at seed 20261112 and at seed 7 (Python random.Random(seed); key shuffles drawn first, then ciphertext shuffles, as in controls.py).
- Rank of the real J = 1 + number of shuffles with J >= real J.

## Pass rule (all must hold)
1. Ledger strict S / all scored groups (120) >= 65% (as the common brief).
2. Real J rank 1 among 5,001 for key shuffles AND for ciphertext shuffles, at BOTH seeds.
Otherwise the page fails. No change of metric, lexicon, normalisation or key after this stamp.

## Draw rule for the next page
List = the 1772 letters of HELDOUT.md: items 1, 2, 3, 4, 5, 6, 7, 11, 13, 14 (items 8 and 12 already drawn; 9, 10, 15 are 1774 and key_v1 is not shown to fit that series). "Next value of seed 20261204": R = random.Random(20261204); R.sample(range(1,16),2) (reproduces [8,12]); then R.choice([1,2,3,4,5,6,7,11,13,14]). If the drawn letter has fewer than 120 legible cipher groups on its scans, that is recorded and the following R.choice value (without replacement) is used.
