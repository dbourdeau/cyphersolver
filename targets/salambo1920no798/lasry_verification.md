# Verification of George Lasry's reading of 6721 (30 December 2026)

**What was checked.** George Lasry's reading of catalogue 6721 on ww1ciphers.com (m/15310), copied in
[ww1ciphers_lasry.md](ww1ciphers_lasry.md), was checked word by word against the key output of our transcription.

- **Same groups.** His 145 groups are the 725 received letters of `ciphertext.txt`.
- **Key output used.** The output is `decryption.txt`, made with the frozen Key 93 of `key.json` and the 1-cell drop at
  offset 365. `replay.py` re-ran it.
- **His read-out order is not ours.** His order is ours plus one, with our 23 written as 0. Applied to our stream with
  our long-column rule, it gives broken rows. His reading follows our grid, so it was checked on our grid.
- **How each word was tested.** Each of his words was transliterated in our scheme and searched in the key output at
  its place. A word counts only if the key gives every letter, with no lost cell.

**Result.** None of his new words is given by the key.

- **Already ours.** The words he reads exactly (между, и, как, о, с одной, если, слышал) were already exact in our count.
- **The same restorations.** Most of his further words repeat our bracketed restorations, and the key letters differ.
- **Readings that differ from ours.** These also need letters the key does not give: Грабским for our Домбским,
  иностранных дел, польско-французских, продолжает, позитивно, Франция, представит, безнадежно, оказывать
  материальную помощь, последнее and американского.
  - Some cross lost cells of Sheet III.
  - Four could not be placed in the output at all.

| Message | Ours before | His claim | Verified after |
|---|---|---|---|
| 6721 | 12 of 70 words exact (17.1%) | 38 of 54 words | 12 of 70 (17.1%): 0 key-verified, 34 plausible, 0 rejected |

**Note for the maintainer.** Stanisław Grabski is usually named as chairman of the Sejm foreign-affairs committee at
this time (not checked here against a source), so his Грабским may be the better restoration of `ta?bskim`. It is
still not counted.

**State.** The text stays "decoded, not read", and the class stays "not read".
