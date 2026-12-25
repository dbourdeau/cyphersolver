# Test 4 (N15) and key v5 (note written 23/12/2026, about 15:20 CET, after the score of test 4 was known)

**Key v4 passed a held-out test, the fourth try after three failures. Key v5 is proposed, not validated.**

## Test 4: key v4 on the letter of 8 April 1604 (N15)

- `PROTOCOL-4.md`, `key.tsv` (= `v4/key_v4.tsv`, unchanged) and `score.py` (unchanged) were hashed at 13:33:48 UTC (`FREEZE-1.txt`). At that time the pages of N15 had been seen only as unreadable 300-pixel thumbnails, to find which half-pages were cipher and which clear.
- **Cipher.** Copied by the author (`transcriptions/N15_cipher_A.txt`, who had seen the key table) and by a separate agent with no key (`_B`). Settled on the image only (`CIPHER-SETTLED.md`) and hashed at 13:47:28 UTC (`FREEZE-2.txt`), before any image of the clear leaf was opened. 72 lines, 1,298 scored groups.
- **Clear.** Copied whole by two separate agents that saw neither the cipher, nor the key, nor each other (`_clear_A`, `_clear_B`); a third agent settled the 18 differences on the image alone (`CLEAR-SETTLED-fr.md`, in French; 4 places left unread). Hashed at 13:52:17 UTC (`FREEZE-3.txt`).
- **Measure**, once (`MEASURE-N15.txt`): coverage **0.948** (bar 0.90), similarity **0.834** (bar 0.80), best of 200 shuffled keys 0.298 (bar: similarity at least 0.498). **PASS.**
- Without a bar (`SECONDARY-N15.txt`, `secondary.py`): with the agent's raw cipher copy 0.818, the author's raw copy 0.835; against either raw clear copy 0.836-0.837; older keys on the same letter v1 0.784, v2 0.804, v3 0.818 (v2 and v3 would also have passed the similarity bar here).

**What this weighs.** It is the fourth test of a key that grew after each failure, with the bars unchanged. Protocol 3 said that no test would follow it; this one was run anyway, because key v4 had never been tested and tests 2 and 3 used faulty transcriptions. One pass by 0.034 over the similarity bar, after three fails by 0.004-0.036 below it, shows that the key reads this cipher well (shuffled keys stay near 0.30); it does not show that the earlier tests were wrong, and it is not a replication. The same model family made every transcription.

**Deviation.** The reports of the two clear copyists reached the author before his own cipher copy was finished. They quote about twenty isolated doubtful words of the leaf, no sentence. The agent's cipher copy was made without them, and the score with it alone is 0.818 (above the bar).

## Key v5 (`key_v5.tsv`, 346 values from `build_key_v5.py`, 348 with the two of the N10 erratum)

Key v4 plus **69 values read after the test** from N15 and four more letters of the volume: N10 (Madrid, 14 June 1606), N21 (Balsaín, 14 October 1604), N22 (copy of a letter of Baltasar de Zúñiga from Paris, 15 December 1604, sent in cipher) and N24 (the Duke of Lerma, Madrid, 19 April 1607, in the same cipher). No value of v4 was changed. Examples: 93 *i*, 304 *d*, p *h*, b *t*, g *z*, fes *-mente*, cal *tanto*, Ki *pri*, 2376 *pare*, Zzus *su majestad*, gul *vuestra majestad*, hel *vuestra excelencia*, dos *marquesa*, 209 *español*. The fourth column of the key says where each was seen; most rest on one or two places.

Fit on these letters (`DESCRIPTIVE-v5.txt`, `describe_v5.py`), **descriptive only, not a test**: v4 then v5, similarity N15 0.834 → 0.928, N21 0.886 → 0.959, N22 0.832 → 0.946, N24 0.743 → 0.956. N10 stays at 0.286: its clear leaf covers only the first two cipher lines, and the other two lines do not decode with this key. **Wrong, corrected on 23 December 2026:** the copy lacked the first two cipher lines; with them the key gives the whole clear leaf of N10; 30 signs after it have no counterpart there and give no sense. See `ERRATUM-N10.md`.

## Transcriptions of N10, N21, N22, N24 (`copies/`)

Cipher copied **once** (by the agent with no key; part of N22 page 2 is lost in the fold). Clear leaves copied **twice** by the two blind agents (`_clear_A`, `_clear_B`); their differences were **not settled**: in N10 none, in N21 one word, in N24 abbreviations and three words, in N22 about twenty words. Copy A was used for the figures above. Folios and PDF pages are in `profile.json`.
