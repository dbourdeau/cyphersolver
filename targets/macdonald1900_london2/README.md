# British Legation Peking, May–June 1900 — Second London Code (`macdonald1900_london2`)

## Summary

Three enciphered diplomatic telegrams sent by Sir Claude MacDonald (British Minister in Peking) to the Marquess of Salisbury (Foreign Office, London) between 29 May and 4 June 1900, preserved in the German Foreign Office intercept file **PAAA RZ 201/18497**:

| Catalogue ID | Document ID | Archive Reference | Date | Telegram No. | 5-Fig Groups | 4-Digit Units | Read Units (excl. `[saw?]`) | Contemporary Parallel |
|---:|---|---|---|---:|---:|---:|---:|---|
| 12453 | `img015` | PAAA, RZ 201/18497, images 15, 17 | 29 May 1900 | No. 83 | 54 | 67 (+2-digit pad) | 52/67 (77.6%) | Blue Book China No. 3 (1900), No. 52, p. 30 |
| 12454 | `img017` | PAAA, RZ 201/18497, image 17 | 29 May 1900 | No. 84 | 42 | 52 (+2-digit pad) | 39/52 (75.0%) | Blue Book China No. 3 (1900), No. 53, p. 30 |
| 12457 | `img093` | PAAA, RZ 201/18497, images 93, 95 | 4 June 1900 | No. 94 | 52 | 65 | 41/65 (63.1%) | Blue Book China No. 3 (1900), No. 66, p. 34 |
| **Total** | | | | | **148** | **184 (+2 pads)** | **132/184 (71.7%)** | |

*Doubtful singleton `7889` (`[saw?]` in `img093`) is counted as a hole per the repository read bar (52 holes total across 184 full 4-digit units: 51 unmapped + 1 doubtful). Counting the two 2-digit trailing pads (`19` in No. 83, `10` in No. 84), coverage is 132/186 (71.0%). Unmapped codegroups are left strictly bracketed `[..]` without forced guessing.*

## Cipher System

- **British four-figure diplomatic code ("second London code")**, distinct from both the main British London code and the British consular code used at Peking in May–June 1900.
- The telegraph transmission is serialized in 5-figure groups solely as a telegraphic writing convention; concatenating the digits and cutting in 4-figure units from the first digit yields unenciphered 4-digit codegroups (`0000`–`9999`) from a two-part (non-alphabetical) codebook.
- Two additional PAAA RZ 201/18497 telegrams belong to the same Second London Code series—catalogue `#12455` (`img057`, 31 May 1900, No. 88, 42 five-figure groups) and `#12456` (`img061`, 31 May 1900, No. 89, 68 five-figure groups)—but have no printed Blue Book counterpart; only isolated known words (`7360` Peking, `8211` Chinese, `0981` foreign, `0684` Mission, `1623` the, `1257` to, `8186` line, `3834` has, `7923` that, `9455` together with) appear there, so they are excluded from the read corpus here.

## Prior Art and Verification

- **Prior solution**: George Lasry published the transcriptions, 4-digit cuts, and codegroup alignments against Blue Book China No. 3 (1900) on *The WWI Cipher Repository* (`ww1ciphers.com`, December 2026). This repository entry is a verification and formal replay package (`first_break: false`), not an original break.
- **Cross-message internal anchors** (0 conflicts across 120 distinct mapped 4-digit codegroups):
  - `5562 1141 7360` ("miles from Peking") in both `img015` (No. 83) and `img093` (No. 94)
  - `9995 1623` ("on the") in `img015` and `img093`, with `9995` ("on") also in `img017` (No. 84)
  - `1257` ("to") twice in `img017` and once in `img093`; `3834` ("has") in `img015` and `img093`
  - Within-message repetitions: `8186` ("line") ×2 in `img015`, `3942` ("meeting") ×2 in `img017`, `8211` ("Chinese") ×2 in `img093`.
- **Replay check** (`python docs/_replay.py macdonald1900_london2 --check`): 131/131 lexical units exact (100.0%), 0 unmarked differences (`0.0%`), 2 punctuation units (`2537`, `4713` = full stop), 51 unmapped 4-digit codegroups + 2 trailing pads marked as open codes.
- **Uncertain reading (`img093`, `1638 3834 7889`)**: `img093` yields *"he has [saw?] his body"* where Blue Book No. 66 prints *"he saw his body"*. Because `7889` is a singleton occurring only here, it is flagged `doubtful` in `key.tsv` and marked `[saw?]` in `notices/img093_reading.txt`: `7889` may be *"seen"*, or one of `1638` (*"he"*) / `3834` (*"has"*) is off; Lasry's 4-digit cut should be checked against the archival scan.
- **Permutation control** (`python targets/macdonald1900_london2/control.py`): 5,000 random permutations of the fitted 120-entry codegroup table scored by summed word-order LCS against Blue Book Nos. 52, 53, and 66 yield observed LCS = 109 vs. null mean = 21.94 (SD = 2.59, max = 31), **z = 33.62**, **0/5,000** exceedances. **Honest caveat**: 110 of the 120 mapped entries occur only once (only 10 codegroups repeat across or within these three telegrams), so `z = 33.62` shows consistent alignment of a fitted table rather than independent support for individual singleton values; it is not a blind holdout test.

## Open Follow-up Telegrams

Two additional telegrams in **PAAA RZ 201/18497** use the same Second London Code but have no printed counterpart in Blue Book China No. 3 (1900), so they remain open follow-up targets outside this read corpus:

- **`#12455` (`img057`, 31 May 1900, MacDonald No. 88, 42 five-figure groups)**
- **`#12456` (`img061`, 31 May 1900, MacDonald No. 89, 68 five-figure groups)**

Only isolated known words (`7360` Peking, `8211` Chinese, `0981` foreign, `0684` Mission, `1623` the, `1257` to, `8186` line, `3834` has, `7923` that, `9455` together with) currently appear in them; locating Foreign Office or Admiralty clear copies, or expanding the codebook, would enable partial readings later.
