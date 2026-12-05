# Paulmyer bare passages, near-miss pass of 5 Dec 2026: result

Malcolm McBratney, with Claude. Jean de Paulmyer (Paris) to Hannibal Sehested, 1664-65; Rigsarkivet Copenhagen, TKUA Frankrig,
unit 261294. The seven bare (unglossed) cipher passages listed in this folder's NOTES "Remaining gaps".

## Bottom line

Five of the seven bare passages reach the 65% line at word level. None reaches the 95% read bar. All seven stay
"decoded, not read". Each letter is scored on its own; the letters are never pooled.

## Results (from `score/s4_count/RESULT.txt`, counted by `_scorer_count/count_words.py`)

S = sense, E = error (recognisable word with a slip), N = no sense or holds a hole. Strict = S / (S + E + N), per letter.

| letter | images | S | E | N | words | arithmetic | strict | 65% line | 95% bar | sign units listed |
|---|---|---|---|---|---|---|---|---|---|---|
| 18 Apr 1664 | 144R | 21 | 2 | 5 | 28 | 21 / (21 + 2 + 5) = 21 / 28 = 0.7500 | 75.00% | at or above | not met | 70 |
| 23 May 1664 | 154L | 5 | 1 | 0 | 6 | 5 / (5 + 1 + 0) = 5 / 6 = 0.8333 | 83.33% | at or above | not met | 15 |
| 26 Jun 1664 | 162L-R | 18 | 2 | 2 | 22 | 18 / (18 + 2 + 2) = 18 / 22 = 0.8182 | 81.82% | at or above | not met | 53 |
| 31 Mar 1665 | 189R-190L | 2 | 0 | 5 | 7 | 2 / (2 + 0 + 5) = 2 / 7 = 0.2857 | 28.57% | below | not met | 19 |
| 14 Apr 1665 | 191-192R | 18 | 1 | 13 | 32 | 18 / (18 + 1 + 13) = 18 / 32 = 0.5625 | 56.25% | below | not met | 94 |
| 15 Sep 1665 | 195 | 6 | 0 | 2 | 8 | 6 / (6 + 0 + 2) = 6 / 8 = 0.7500 | 75.00% | at or above | not met | 13 |
| leaf 150R (1664) | 150R | 4 | 0 | 1 | 5 | 4 / (4 + 0 + 1) = 4 / 5 = 0.8000 | 80.00% | at or above | not met | 5 |

Letters at or above 65%: 18 Apr 1664, 23 May 1664, 26 Jun 1664, 15 Sep 1665, leaf 150R = 5 of 7.
Below 65%: 31 Mar 1665, 14 Apr 1665 = 2 of 7. Highest figure 83.33% (23 May 1664, 6 words), under 95%.

## Trail on issue #1023 (all before or at the result, in this order)

1. Plan: https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7438554683
2. Scoring declaration (word rule, unit of record): https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7438995511
3. Clarification on four-digit numerals: https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7439069194
4. Result: https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7439113508

## Method

- Readers: three blind readers, each given only the packet (11 images, `packet/README.txt`, `packet/SIGN_CHART.txt`,
  `packet/TEMPLATE.txt`) and no key, decode, reading or expected words. Fable (main chat, `readers/`); Gemini and GPT-6 Astra,
  both via Perplexity with web search off (`readers_in/`, with sha256 files). Transcriptions frozen and timestamped before
  combining (`readers_stamp_fable/stamps/`, `amend1/stamps/`, FREEZE files).
- Combination: a token stands where at least 2 of the 3 readers agree; otherwise it is a hole (`_scorer/combine.py`,
  `score/s1_combine/`). Alignment page by page and line by line, tokens aligned by difflib as declared in `SCORING_PLAN.md`.
- Key: key v7 unchanged (`../key_v7.tsv`; the frozen copy used is byte-identical, git blob ef4713db370aa96b112073cd165b81fa87df910d).
  Decoded once with this folder's `scripts/decode.py` after mechanical label conversion (`_scorer/paulmyer_convert.py`,
  `score/s2_decode/`).
- Judge: a fresh judge that saw only each letter's decode and `score/JUDGE_BRIEF.md`; no reader output, consensus, key or earlier
  figures. Tables frozen before counting (`score/s3_judge/`).
- Word rule (declared on #1023 before scoring): words split as the units fall, no emendation; a `{code word}` is one word; any
  word holding `[n]` or a hole is N. Figure of record is in words (`amend1/PLAN_AMENDMENT_1.md`); sign units are listed as
  secondary only.
- Count: `_scorer_count/count_words.py` (tests in `_scorer_count/tests/`), result in `score/s4_count/RESULT.txt`, timestamped.

## Packet images (not committed; fetch from the archive)

Image URL: https://api.rigsarkivet.dk/ao/v1/images/<id>. L/R = left/right 53% crop of the film frame, JPEG q92; whole = full frame.
sha256 of each packet file as built, from `PACKET_MANIFEST.txt`:

| packet file | archive image (id) | covers | sha256 |
|---|---|---|---|
| 01_144R.jpg | 144 right (48879493) | 18 Apr 1664 | a6ba1b0d83377a4689554e7774c225fc3231339c6dee14e7da401933b424cb11 |
| 02_150R.jpg | 150 right (48879499) | leaf 150 right (1664) | e5d2e25190d691de134adfa2c11f035b0202b8fb465c46dc9f703c6df86bc56c |
| 03_154L.jpg | 154 left (48879503) | 23 May 1664 | 4d26e2231555f56908f15223d462db681f367f1a1932aa575d8bbeaf489b6ba8 |
| 04_162L.jpg | 162 left (48879511) | 26 Jun 1664, p.1 | d94acc85620a50647998ccf72e7c790644e7a710a56e2be7284f7e0643e970e2 |
| 05_162R.jpg | 162 right (48879511) | 26 Jun 1664, p.2 | cf97aa79535700574199ecc60db303c09da40325b3fdbf485fa134dd1ad35887 |
| 06_189R.jpg | 189 right (48879538) | 31 Mar 1665, p.1 | 4be68fd31d4775eba7892233210743c5612c282fb46d0bb480e83426de8217d4 |
| 07_190L.jpg | 190 left (48879539) | 31 Mar 1665, p.2 | a0892e1f5a8e2ed901655998b694aeac83d97aab502ecc24b69b7d9d05101d98 |
| 08_191.jpg | 191 whole (48879540) | 14 Apr 1665, p.1 | 5213f171b902002a4c32c1b627e13639494689af453d1aa126d92bcbccc09a77 |
| 09_192L.jpg | 192 left (48879541) | 14 Apr 1665, p.2 | 38957f4da741581c27155313855263afb9e8f33a7fc64eda02345c636beb216d |
| 10_192R.jpg | 192 right (48879541) | 14 Apr 1665, p.3 | 30afc9618f01c5bfcdd3272064d37ab8de8fc2eac3b01de0faca82121750cd34 |
| 11_195.jpg | 195 whole (48879544) | 15 Sep 1665 | 2433cda7a758e108e98fb4a60dc7105ca44f34493cbc1fe4e0d53c636586f257 |

(Ids for 162 right and 192 right are the same frame as the left page: image id = 48879349 + image number.)

## Caveats

- Short passages: four of the seven have 8 words or fewer (5, 6, 7 and 8 words), so one word moves those figures by 12.5 to
  20 points.
- Gemini and Astra were both reached through Perplexity and may not be independent of each other; a 2-of-3 agreement between
  them may count one source twice.
- The earlier figures for these passages (blind16, 16 Nov 2026) were in sign units with key v5. They are not directly
  comparable with these word figures with key v7. This is a further pass on text already decoded once, and is disclosed as such.
- Four-digit numerals in clear (years and sums: 1665 on 189R, 191 and 195; 1500 and 2000 on 192L, 5 in all) are excluded from
  the count, as clarified on #1023 (`score/s3_judge/EXCLUDED_*.txt`).
- Transkribus was planned as a fourth reader and dropped because the service was offline (READ-COOP notice, 1 Dec 2026);
  any later Transkribus reading would be a separate declared pass (`amend1/PLAN_AMENDMENT_1.md`).
- No class change is proposed here; the class is the maintainers' call.

The checks were done with AI tools and no person checked each record by hand.
