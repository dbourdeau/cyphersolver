# Verification of George Lasry's reading of 6720 (30 December 2026)

**What was checked.** George Lasry's reading of catalogue 6720 on ww1ciphers.com (m/15164), copied in
[ww1ciphers_lasry.md](ww1ciphers_lasry.md), was checked word by word against our own key output.

- **Same key and stream.** His key is ours: the 25-column prefix-05 order of Andrew Beling, with the same read-out
  order as `key.json`. His 181 groups are our 903-cell working stream (`ciphertext.txt`), with the same `?` fills.
- **Same output.** `replay.py` re-ran the transposition, and the decryption is `decryption.txt`.
- **How each word was tested.** Each of his words was transliterated in our scheme and searched in the key output at
  its place. A word counts only if the key gives every letter, with no lost cell.

**Result.** Only one new unit is verified.

- **The new word.** His opening **от**: the key gives `ot` at cells 1-2, followed by the separator `x`
  (`otxlepiuok?go…`).
- **The rest of his reading** needs letters the key does not give. Most of it is the same restoration as our bracketed
  words (u for n, b for h or d, lost cells). The words where he differs from us, such as Лапинского, французского
  посла, по возобновлении, с Польшей, мирных отношений and Продолжение следует, need corrections just the same.
- **One rejected word.** His не replaces ей, which the key gives exactly as `ei`.

| Message | Ours before | His claim | Verified after |
|---|---|---|---|
| 6720 | 19 of 83 words exact (22.9%) | 42 of 49 words | 20 of 84 words exact (23.8%): 1 key-verified, 29 plausible, 1 rejected |

The count went from 83 to 84 words because the opening span was split into от, the separator and the rest of the span.

**State.** The text stays "decoded, not read", and the class stays "not read".
