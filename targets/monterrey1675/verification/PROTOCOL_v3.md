# Held-out tests M3 and M4, Monterrey's Madrid cipher of 1675: written before the held-out page is fetched or read

Written 6 Dec 2026 about 02:30 UTC by an AI agent (Claude Opus 5.5) working for Andrew Beling. Local only.

## What is tested
- **M3:** `key_v2.tsv` (frozen and stamped 3 Dec 2026 06:45:08 UTC; = `key.tsv`), unchanged.
- **M4:** `key_v3.tsv` = the same monotone EM alignment as keys v1 and v2 (`scripts/build_key_v3.sh`: `em_align2.py`, the same 20 seeds, LMAX 4, null prior 0.2, 40 iterations; each code's value its majority Viterbi segment) run on the v2 training letters (24 Apr and 25 Sep 1675) plus the M2 held-out letter (20 Nov 1675, `holdout_v2.txt` against `reference_v2.txt`). M2 is burnt; that letter is training here. No other text is used. 219 codes (165 in v2; 12 values changed, 54 codes added).

## Held-out passage (fixed now)
Lead 3982's **marginal clear of Monterrey's letter of 8 May 1675** (Aranjuez), BNE Mss/2408 f. 139v (folio from the 4 Nov 2026 thumbnail pass, "approximate"; volume 1 image about 144 left). No agent of this task has seen the page. It will be fetched one page at a time (BNE asks not to be scraped). The held-out is every legible cipher group of that letter that the clear covers, and the reference is the clear itself, in the order of the cipher. If the clear does not render the cipher (for instance if it is a summary or another text), or the covered cipher has fewer than 40 groups, or the page is not in Monterrey's 1675 system, M3 and M4 are reported as not run; no other passage will be substituted.

Steps after this protocol and key v3 are frozen and stamped:
1. Two blind AI readers (reader C, reader D; they have never seen any key, decode or reading of this cipher) transcribe the cipher groups and the clear under the conventions of the earlier rounds.
2. Disputes settled on the image by the orchestrating agent (who built key v3), before any decode of the page; where the image does not decide, the pivot (reader C) stands. Naming unified as in the v2 addendum (`apply_settler.py` names).
3. Freeze (`tools/holdout/freeze.py`), FreeTSA stamp of the manifest, local commit, one run of `tools/holdout/measure.py` for PROTOCOL_v3.json (key v2) and one for PROTOCOL_v4.json (key v3).

## Metric and pass rule (fixed now; as M1 and M2)
- Metric `char`; **pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30**; seeds 16750508 (M3) and 16750509 (M4). The score against the README's 0.85 is reported too. A short marginal clear gives a noisy score; that is accepted now.
- A fail is reported first and kept.
