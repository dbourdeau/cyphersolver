# SCORING PLAN: paulmyer_bare, near-miss pass 5 Dec 2026

Item: the seven bare Paulmyer passages, 1664-65 (Rigsarkivet TKUA Frankrig, unit 261294; packet images 144R, 150R, 154L, 162L-R,
189R-190L, 191-192R, 195). Same code as Petkum 1665-66 (upstream targets/petkum1665). Each letter is scored on its own.

## Previous figures (first blind pass, "blind16", 16 Nov 2026, key v5, strict one-pass judge per sign unit)

| passage | images | figure | status |
|---|---|---|---|
| 18 Apr 1664 | 144R | 61/71 = 85.92% | decoded, not read (filed, PR passages) |
| 26 Jun 1664 | 162L-R | 36/54 = 66.67% | decoded, not read (filed) |
| 14 Apr 1665 | 191R-192R | 58/80 = 72.50% on the 80 tokens transcribed; 10 tokens missing (crop of 191 cut the page) | decoded, not read (filed); first pass on what was transcribed, not a figure for the passage |
| 31 Mar 1665 | 189R-190L | 11/17 = 64.71% | failure recorded only (filed) |
| 23 May 1664 | 154L | 14/15 = 93.33% | not filed (JUDGE_NOTES_5pages) |
| 15 Sep 1665 | 195 | 10/10 = 100% (10 units only) | not filed |
| leaf 150R | 150R | 3/5 = 60.00% | not filed |

None has been decoded with key v7. Upstream: "decoded, not read". Read bar 95% per letter; never pool.
Disclosure: blind16 decoded these passages once (key v5), and an earlier unfiled KEY_v4 decode of six of them exists (51/95 = 53.68%);
upstream has published the blind16 transcriptions, decodes and readings of four. Readers can be file-blind, not history-blind.

## Frozen key

- Path: /home/claude/nearmiss_5Dec/paulmyer_bare/frozen/key_v7.tsv (byte copy of /home/claude/wt-petkum/targets/petkum1665/key_v7.tsv;
  identical to upstream cs_fresh HEAD 77a77f49 targets/petkum1665/key_v7.tsv)
- sha256 c44f5b560898538d299c4afe6e74c57f72b9c64a6a269a502ca6b0b79033fdea
- Key v7: from the chancery's contemporary glosses (Sehested and Petkum leaves); Brice Dudout's held-out test of key v7
  (PR #776): 0.881 against best control 0.324 on fresh glossed leaves 505/501 (our record, EN-DECISIONS-16Nov-pm4 line 159).
- Key v7 file header says "not frozen for any decode": this pass is its first decode of the Paulmyer bare passages.

## Decode and judge

- Decoder: frozen/decode.py, sha256 f7d7b0f4021dabb205d133d04438f918a49a6332fecc30ea96bdba20b5af513c
  (upstream targets/petkum1665/scripts/decode.py; usage `python3 -I decode.py KEY TRANSCRIPTION > DECRYPTION`; transcription lines
  'LINEID|text', cipher runs in <...>, tokens split by '.'). Marks: value of 3 letters or fewer as is; longer or 'et' = {code word};
  tier C = (value?); token not in key = [token].
- Label mapping (reader label -> key token), applied mechanically before decoding: S01 ct, S02 LL, S03 B, S04 X, S05 PSI, S06 BET,
  S07 MT, S08 QX, S09 LAM, S10 T, S11 Y, S12 G, S13 Q, S14 TH, S15 HSH, S16 U4, S17 HB, S18 PF, S19 DB, S20 FF, S21 PM, S22 E8
  (same order as the blind16 SHEET.md; PM and E8 are names for forms the key notes in Paulmyer's hand without a label: they decode
  to [token] unless key v7 has a row).
- Judge: the blind16 strict one-pass judge per sign unit, rules in frozen/JUDGE_NOTES_paulmyer.txt
  (sha256 05b38bcd2d1ac7a5d58b4aee04be99d45090f53b7d88f72fd080c276fb2fd01f) and frozen/JUDGE_NOTES_5pages.txt
  (sha256 0e2feb885393e3d78151b1a90d2b11f675154c1a4faa96332b08cbcab6c8b965): unit = one sign value, one {code word}, one (x?), one [n],
  one _; [n] and _ always N; S/E/N per unit; strict = S/(S+E+N) per letter; no emendation. The judge is a judgement step: the
  judge must not have seen reader outputs before the consensus is frozen; freeze the judge table before counting.
- Note for comparability: blind16 counted sign units, not words. The read bar is 95% of words; if the figure is to be in words,
  the word rule must be declared in the manifest before scoring (count both, declare which is of record).

## Readers (independent, label-blind)

Fable, Gemini, Astra, Transkribus. Each gets packet/ only (11 images, README.txt, SIGN_CHART.txt, TEMPLATE.txt).
Transkribus gives a text-recognition output, not a sign-label transcription: drawn signs it cannot label count as no vote for
that token (it can still agree on numbers and clear text).
## Combination rule (fixed, from RULES.md, 5 Dec 2026)

- Each reader transcribes independently and label-blind (never sees a key, a decode, a clear copy, a reading or expected words).
- For each token, if at least 2 readers agree, that value stands. If no 2 agree, the token is a hole.
- Alignment (needed to say which tokens are "the same token"): page by page, line by line on the readers' L-numbers; within a line,
  tokens aligned by position after a pairwise edit-distance alignment (Python difflib.SequenceMatcher on token lists); a token
  present in fewer than 2 readers is a hole; a doubtful mark (`?`) does not change the value but is reported. If readers number
  lines differently, lines are first matched by their token sequences. This alignment step is a proposal by the packet builder:
  the main chat confirms or replaces it in the manifest posted on Cyphersolver #1023 before any output is scored.
- A hole decodes as unknown, and the word that holds it cannot be counted read.
- One declared pass. Score once. The 65% line binds; the read bar is 95% of words. Never pool across letters.
- Disclosure: this is a further pass after earlier passes on the same text; say so with the result. Gerlach, Starhemberg and
  Magdeburg had been on "stop" and Malcolm reversed that on 5 Dec 2026 at 22:44 (Brisbane).
- With four readers a 2-2 split on different values can occur: no single value has a majority, so the token is a hole.
