# Viktor Kopp to Georgy Chicherin, SALAMBO radiogram 513, 18 November 1920 (Cat. 6900)

Status: in progress. Read in part (11 of 39 cipher words exact = 28.2%, 23 bracket-marked Morse/clerk repairs, 5 doubtful spans; 0.0% unmarked replay diffs; resolves Family 21 tail pair `(6, 19)`).

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Summary

CAW-WBH, NDWP Division II, `I.301.8.660` part 7, PDF pp. 29–30 (Toruń station reception `2814`, Berlin relay `nr 151 w 93 20/11`, `Funkspruch nummer 513 vom 18 november 1920`, boxed `salambo`, spoken indicator `dva odin tri piat schest stop` = `21356`, signed `kopp`).

Applying the frozen 26-column SALAMBO Family 21 transposition order from `targets/salambo1920no546/key.json` (`21997`) unchanged to the 356-cell stream immediately yields continuous Russian diplomatic text concerning representatives of the Central Committee of the Printing Industry requesting the immediate purchase of monotype paper (1–2 months' supply, 100,000–250,000 marks). Moreover, because `send_24` (`aatkuuhartivky`, 14 cells) and the start of `send_25` (`ls`, 2 cells) survive in `#6900`, this dispatch independently resolves the previously interchangeable Family 21 tail pair `(6, 19)` from `salambo1920no546` to `send_24 = col 6` and `send_25 = col 19`.

## Transcription doubts

- `terd tok` before `tered tokiz` (p. 29 line 1): radio/clerk stutter immediately re-transmitted as `tered tokiz`; dropped so all subsequent columns align to the exact cell.
- Short groups `aaa` (p. 30 line 3, 2 missing cells in col 7), `oats` (p. 30 line 4, 1 missing cell in col 5), `vaii` (p. 30 line 5, 1 missing cell in col 11), and 11 missing tail cells at the end of col 19 (`send_25`) before `kopp`: represented as `?` to match the declared indicator length `356`.
- Standard Polish/German cursive intercept slips (`p/r`, `c/e`, `k/l`, `o/g`, `a/d`, `u/n`) are kept verbatim in `ciphertext.txt` and bracket-marked in `alignment.tsv`.

## Remaining gaps

- damaged-or-missing: 15 missing cells (`?`), including 11 lost tail cells in column 19, plus 5 short doubtful spans (`[Nelishev?...]`, `[...kharin...]`, `perferieo`, `[...narkom...]`, `yokay?tql?x`).

## Escalation

- [x] print: transcribed directly from high-resolution scans of `I_301_8_660_7.pdf` pp. 29–30.
- [x] known-keys: matched indicator `21356` to Family 21 (`targets/salambo1920no546/key.json`, `21997`) and resolved the `(6, 19)` tail pair.
- [x] siblings: verified 0 collisions for `#6900` / `21356` across `origin/main` and GitHub PRs.
- [n/a] clear-pages: no clear companion sheet in the intercept file.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp, Berlin, to Georgy Chicherin, Moscow, 18 November 1920](https://www.ww1ciphers.com/m/15320). 73% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
