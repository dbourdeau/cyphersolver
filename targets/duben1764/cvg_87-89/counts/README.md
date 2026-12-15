# K 259, images 87–89

Count cipher words only. A word counts as sure only when the entire word is sure. Each probable, restored or unresolved word counts as one hole, including a word with a single letter in one of those classes.

The 411 rows in `k259.tsv` use the earlier word divisions. Compare `baseline_class` with `class` for the 65 accepted promotions. The proposed basis and the review decision are recorded on the same row. For values taken from other binder letters, look up the group number in `key_attestations.tsv` for the cipher and clear locations. For ink decisions, `ink_verifications.tsv` records the image and native pixel crop. The reviewed class in the word list gives the final decision.

Rows 87, 108 and 249 depend on the spellings göra, gorde and ei in the contemporary clear. The earlier spellings giöra, giorde and ej leave those words probable.

From the repository root, run `python3 counts/count.py`. Expected output follows.

```text
Earlier recount: 327/411 (79.56%)
Contemporary clear spellings: 392/411 (95.38%)
Earlier spellings: 389/411 (94.65%)
```
