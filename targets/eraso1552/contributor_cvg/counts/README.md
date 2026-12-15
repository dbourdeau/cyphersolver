# Eraso 1552 and Figueroa 1548

Count cipher words only. A word counts as sure only when the entire word is sure. Each probable, restored or unresolved word counts as one hole, including a word with a single letter in one of those classes.

The Eraso list preserves the original token numbers. Token 327 is a standalone comma with no cipher sign. It appears separately in `eraso_punctuation.tsv` so the original tally can be replayed. The corrected denominator excludes it. The same 20 words became sure under either tally. Each changed row gives its supporting evidence.

Figueroa uses the published divisions in `documents/1548-figueroa-to-alba/spanish.md`. The sign addresses are image, cipher line and position in `tokens_final.tsv`. A sign spanning two words appears in both rows. A wholly supplied word has an empty group field and an insertion location.

From the repository root, run `python3 counts/count.py`. Expected output follows.

```text
Eraso baseline including comma: 2331/2537 (91.88%)
Eraso baseline, cipher words: 2330/2536 (91.88%)
Eraso reviewed including comma: 2351/2537 (92.67%)
Eraso reviewed, cipher words: 2350/2536 (92.67%)
Figueroa: 822/852 (96.48%)
```
