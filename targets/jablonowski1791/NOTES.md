# Prince Jabłonowski at Berlin to Stanisław August, 1791-1792 (Cyphersolver catalogue no. 430)

Status: in progress (write-up sweep, 9 Dec 2026: not written up). The outcome is a key, not a reading: key v3 (560 codes, S 159, P 59, T 295, N 47) decodes 72.5%, 68.5%, 68.4%, 63.9% and 70.3% of the groups of the five blind 1792 pairs (Nos 5, 7, 8, 9, 10; pooled 2,311 of 3,311, 69.8%), far under the 95% read bar, so the class stays not read and no page is made. The contents themselves are known from Warsaw's decipherments of the time and are cited in print. What is still workable (No 11, the unsurveyed scans, a second check of the `?` groups) needs the AGAD scans on szukajwarchiwach.gov.pl, which this session's network refused.

Made by AI agents (Claude, claude-opus-5-5) on 3-4 Dec 2026. **No person has checked the transcriptions, the key, the
scores or these notes.**

## Summary

- AGAD Warszawa, Zbiór Popielów (zesp. 12) sygn. 63 is online since 2025: szukajwarchiwach unit 17715882, 277 scans
  (https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/17715882). Image ids and md5s: `images/IMAGES_ZbPop63.tsv`.
  No images are shipped.
- The cipher is a one-part alphabetical syllabic nomenclator in figures (about 70 to 2160, plus name groups 37xx), with
  small letters under some groups. The King's draft on scan 183 (Warsaw, 21 March 1792) tells Jabłonowski: "Że zaś
  osobney cyfry z WPanem nie mam, odsyłam Go do klucza JPana Zabłockiego" ("as I have no separate cipher with you, I
  refer you to Mr Zabłocki's key"). Despatch No 9 of 11 June 1791 (scan 27) says Zabłocki added codes to the copy of
  the key he gave Jabłonowski. So this is the legation's earlier code; it is not the later 1789-93 Berlin code.
- **The content is not new.** Warsaw deciphered every piece on receipt: the 1791 cipher passages carry the decipherment
  between the lines, and each 1792 cipher despatch is followed in the unit by a Warsaw clear copy. Kucharski and Nawrot
  (2000) cite the 1791 despatches from this unit (PRIOR_ART.md).
- **What is new is the key.** It was rebuilt from those decipherments of the time (outcome method: key recovered based
  on adjacent plaintext) and tested on despatches whose clear copies were transcribed blind.
- **Blind test, per despatch (key v3, strict S+P):** No 5 900/1242 = 72.5%, No 7 477/696 = 68.5%, No 8 431/630 =
  68.4%, **No 9 195/305 = 63.9% (under the 65% line)**, No 10 308/438 = 70.3%. Four of five meet 65%; No 9 does not.
  Pooled only as a labelled extra: 2311/3311 = 69.8%. Every pair ranks 1 of 5,001 against key and ciphertext shuffles
  at both seeds. No 12 (339/481 = 70.5%) is a non-blind check, not a held-out test (see Tests).

## Key

- `key/key_B_v3.tsv`: 560 codes. S 159, P 59, T 295, N 47 (159 + 59 + 295 + 47 = 560). Each row lists every aligned
  context (`evidence`: passage#position=aligned text); `key/alignment_v3.tsv` is the final alignment.
- Three values agree with the later Berlin legation code (catalogue 425-427): 433 = que, 2040 = la, 2042 = le. No
  other code carries the same value in both. The two codes are otherwise different systems.
- Build (`scripts/em_align_ab.py`, then `scripts/build_key.py`): EM alignment of each passage's groups to the letter
  stream of the decipherment of the time, then one rule for every code:
  - S: the modal aligned value seen at 3 or more places in 2 or more passages, share at least 0.6.
  - P: seen at 2 or more places, share at least 0.5.
  - T (proposal): one aligned place, or no agreement. T values are never scored.
  - N: aligned to nothing (null or punctuation candidate).
  - Alphabetical audit: an S or P value off the longest alphabetical run in its code section becomes T.
  No value rests on sense alone: every value comes from alignment with a decipherment of the time.
- The alignment uses a first-letter section table (code ranges for p, q, r, s ...). It was set from an earlier key
  version. Check on the training pages without the table: 52 of 53 S values fall inside their sections (exception
  2134 = t).
- Training: 18 page files (`training/`), all glossed pages of this unit, transcribed by one AI with the gloss visible.
  Four of them (`spent_*`) were held-out test pages for earlier key versions. Key v3 was frozen before any 1792 pair
  was transcribed (`stamps/s10_key_v3`).

## Tests (figures of record)

Rule: `python3 -I scripts/scorer_B.py key/key_B_v3.tsv <tx> <out> --controls`; all of them with
`bash scripts/run_all.sh` (results in `results/`, table by `scripts/summarise.py`, copy in `results/SUMMARY.txt`). A
group scores when its S or P value equals the clear text at its place on a monotone alignment; groups 70, 75, 78 and
776-999 are not scored. Controls: 5,000 key shuffles (values permuted within status) and 5,000 ciphertext shuffles, at
seeds 20261112 and 7.

**Where the 65% line was set (added 4 Dec 2026, audit of PR #1238, S1).** No frozen file of this folder states a pass
line: the freezes of the draw, the key and the join rules carry hashes and times only. The line comes from the common
brief the project's decode agents worked to, `BRIEF_DECODE_COMMON_v1.0_3Dec2026.md`, step 7: "A pass is >= 65% strict on
the held-out text and rank 1 at both seeds". That file (SHA-256
a6dea2f1204383d065dbc0b5cacd64b1e6f734e807a2e224e8ad59ccc2ef5963) is listed in a manifest (SHA-256
cafbb6c92c315ea47cfe3d0ecffe1c8bb7f42022291dd612458d17633ceed839) stamped by Sectigo and FreeTSA at 15:25:10 UTC on
3 Dec 2026. That is before the key v3 freeze (15:33:59 UTC), the pair freeze (15:52:32 UTC) and the scores (16:03:19
UTC). It is the same line as zablocki1780 (R at least 65% per despatch, `key/earlier/FREEZE_v6_1.txt`, frozen 07:52:10
UTC on 3 Dec 2026). The brief and that stamp are **not in this folder**: the brief holds workspace paths and
instructions for other targets. So here the order rests on the contributor's record. The brief, its manifest and the
two tokens can be supplied on request. A reader who does not accept that should read the five rates as measurements
with no pre-set line. The rates themselves do not change.

**Held-out protocol of 27 Nov 2026 (audit S5).** These tests ran on 3 Dec 2026, after README Conventions "Held-out
tests are frozen and published before they are measured (27 Nov 2026)" took effect, but they were not run in that
protocol: there is no `verification/MANIFEST_vN.sha256`, no `tools/holdout/measure.py` run and no `RESULT_vN.json`. The
order of freeze and score rests on the RFC 3161 stamps in `stamps/` (s09 to s14) and the contributor's record, not on
the protocol. The next test (a key v4 on No 11 or the 1791 bare pages, see Escalation) is to be run in the
`tools/holdout` format.

**Blind pairs, Nos 5, 7, 8, 9, 10 (14 Apr - 12 May 1792).** Cipher transcribed by one isolated AI agent, clear copies by
another, neither with the key (`tests/pairs_1792/`). The pairs were listed from 800 px headers before transcription
(`PAIRS_1792.tsv`); key v3 and the join rules (`scripts/build_tx.py`) were frozen before scoring.

| No | strict S+P | rate | values of 3+ letters | rank, both seeds |
|---|---|---|---|---|
| 5 | 900/1242 | 72.5% | 324/656 | 1 |
| 7 | 477/696 | 68.5% | 170/386 | 1 |
| 8 | 431/630 | 68.4% | 141/339 | 1 |
| 9 | 195/305 | **63.9% (under 65%)** | 63/166 | 1 |
| 10 | 308/438 | 70.3% | 90/216 | 1 |
| pooled (labelled extra, not a verdict) | (900 + 477 + 431 + 195 + 308) / (1242 + 696 + 630 + 305 + 438) = 2311/3311 | 69.8% | 788/1763 = 44.7% | 1 |

Best shuffle on No 5: 316 hits (key) and 364 (ciphertext) out of 1242. All shuffle maxima are in `results/`. Each
pair is judged on its own: four of five meet 65% (Nos 5, 7, 8, 10); No 9 does not (63.9%). The pooled 69.8% is shown
only as a labelled extra and is not a verdict (changed 4 Dec 2026 after the independent audit of PR #1238).

**No 12 (19 May 1792).** Cipher transcribed by the key builder and decoded with an earlier key before the clear copy
was found at scans 187-188; clear copy transcribed afterwards (`tests/No12/`). Scan 186 left (5 lines) was transcribed
after the clear copy was seen and is left out. Key v3: 339/481 = 70.5%; values of 3+ letters 103/236; rank 1 at both
seeds (best shuffles at seed 20261112: 138 key, 178 ciphertext).

**Training fit, not a test.** The four pages held out for earlier key versions are in the v3 training set. Key v3 on
them: 206/262, 53/69, 81/122, 49/69 (`results/trainingfit_*`). Their held-out figures under the earlier keys were 56.6%
and 56.5% (key v1, scans 132R and 36L) and 73.3% and 66.7% (key v2, scans 24L and 216R); a blind re-transcription of
the digits on 24L and 216R (`tests/heldout_history/*.blinddigits.txt`) gave 72.5% and 68.6% under key v2. Keys v1 and
v2 are not shipped (they drew on one glossed page outside this unit), so these figures do not reproduce from this
folder; their score files and timestamps are in `results/history/` and `stamps/`.

## Survey of the unit (800 px, scans 1-192 and parts of 199-252)

- 29 page sides with interlinear decipherment (1791 and early 1792); 63 bare cipher page sides.
- 1792: cipher despatches Nos 5, 7, 8, 9, 10, 11, 12 to the King, each but No 11 followed by a Warsaw clear copy
  (`PAIRS_1792.tsv`). No 6 has no cipher.
- Scans 79-129, 225-250: the King's drafts to Jabłonowski (clear, Polish and French).

## Transcription doubts

Added 4 Dec 2026 (audit of PR #1238, S4). README Conventions, "Doubtful signs are checked, not carried (20 Nov 2026)".
Counts are of tokens carrying a `?` mark, by script over each file (not by eye); `[?]` (illegible) is used nowhere.

| file set | units | `?` marks | state |
|---|---|---|---|
| `tests/pairs_1792/cipher/D1`-`D5` (blind cipher) | 1331 + 732 + 676 + 320 + 462 = 3,521 groups | 28 + 9 + 8 + 4 + 3 = 52 | open: not rechecked on the image by a second reader |
| `tests/pairs_1792/clear/K1`-`K5` (blind clear copies) | 2,569 words (`clear/TRANSCRIPTION_NOTES.md`) | 4 + 2 + 3 + 0 + 1 = 10 | open: listed by word in `clear/TRANSCRIPTION_NOTES.md` |
| `tests/No12/CIPHER_s183R`-`s185R` | 124 + 107 + 111 + 96 + 59 = 497 groups | 2 (both on s183R: 3753?, 1080?) | open |
| `tests/heldout_history/*.blind*.txt` | s024L 282, s216R 81 groups | blind 9 and 5; blinddigits 8 and 5 | open (spent pages, training fit only) |
| `training/` (18 pages) | glossed pages | 1 (s018) | not settled: one AI reader with the gloss in view marked almost no doubts, so the absence of marks does not show the readings are sure |

- How the scorer treats them: a group with `?` gets no value (`scripts/scorer_B.py`, docstring and line 38) and still
  counts in the denominator, so every doubtful group in D1-D5 that is scored at all counts as a miss. The doubts can only lower the rates
  of record, not raise them.
- The cipher transcriber's notes (`cipher/TRANSCRIPTION_NOTES.md`, "Telling digits apart" and "Odd things") give the
  shapes behind most doubts (3 against 5 under a faint bar, 0 against 8 in blotted groups) and name the struck or
  overwritten groups.
- Not done: a second reader checking each `?` group on the image, and a blind second transcription of the training
  pages. Both are in Escalation ("Retry").

## Remaining gaps

- 295 T and 47 N codes of key v3 - blocker: open-codes; more glossed text would raise them; all glossed pages seen have been used.
- No 11 (15 May 1792, scans 181-182): no Warsaw copy found between scans 146 and 188; not transcribed - blocker: needs-physical-access; the AGAD scans (szukajwarchiwach.gov.pl unit 17715882) were refused by the proxy from the write-up session (9 Dec 2026), and no image is shipped in the folder.
- 1791 bare cipher pages (scans 28-78) and scans 193-277: not surveyed in full - blocker: needs-physical-access; same host refused (9 Dec 2026).
- The small letters under groups: function not established - blocker: open-codes.
- Kucharski (2000) not seen - blocker: needs-physical-access; library copy only.
- Transcription doubts: 52 `?` groups in the blind cipher, 10 `?` words in the blind clear copies, 2 in No 12 and the training pages' unmarked doubts are not rechecked on the image (see Transcription doubts) - blocker: needs-physical-access; a second reader needs the AGAD scans, refused from the write-up session (9 Dec 2026).
- The proof that the 65% line came before the tests (the brief and its 3 Dec stamp) is outside this folder (see Tests) - blocker: needs-physical-access; held by the contributor, not in the repository.
- The tests are not in the 27 Nov 2026 `tools/holdout` format; the next one is to be - blocker: needs-physical-access; a new test needs new pairs transcribed from the scans.

## Escalation

- [x] siblings: the key is the legation's earlier code. Checked 9 Dec 2026: `targets/zablocki1780` holds the later Berlin code of 1789-1793 (catalogue 425-427), a different system (three shared values, see Key), so its key does not read these despatches; other legation files of 1789-1791 in the earlier code would add glossed text, none is worked here (AGAD scans unreachable from the write-up session).
- [x] clear-pages: every glossed page of the unit seen and the five 1792 Warsaw copies were used, the pairs as blind tests; training a v4 on them needs a fresh test text (No 11 or the 1791 bare pages), which needs the scans.
- [x] known-keys: no key table of the time was seen; the cabinet key units ZbPop 445-454 were not searched for this code (scans unreachable, 9 Dec 2026). Tomokiyo's list of undeciphered ciphers (local copy `unsolved.htm`, 9 Dec 2026) and George Lasry's GL.htm (local copy, `targets/gramont1529/GL.htm`) have no Polish or Jabłonowski entry.
- [n/a] print: Kucharski (2000) pp. 125-128 for the May 1792 despatches is a library copy only; Kucharski and Nawrot (2000) cite the 1791 despatches (PRIOR_ART.md).
- [x] key-rebuild: key v3 rebuilt by EM alignment against the decipherments of the time and frozen before the tests (see Key and Tests).
- [n/a] retry: a person's check of a sample of transcriptions and S values, starting with the `?` groups, needs the AGAD scans, refused by the proxy from the write-up session (9 Dec 2026).

## Files

- `NOTES.md`, `PRIOR_ART.md`, `profile.json`, `PAIRS_1792.tsv`
- `key/`: key with evidence (`key_B_v3.tsv`), the key file exactly as frozen (`key_B_v3_as_frozen.tsv`), final alignment.
- `training/`: glossed page transcriptions (format: `P` passage, `G` decipherment of the time, `C` cipher groups,
  `X` groups with no gloss; `_a` = small letter under the group).
- `tests/pairs_1792/`: blind cipher (`cipher/D1-D5`), blind clear copies (`clear/K1-K5`), joined files (`tx/`) with
  their freeze record. `python3 -I scripts/build_tx.py Dn Kn out` rebuilds each `tx/pairN.txt` (identical apart from the first line, which names the output file).
- `tests/No12/`, `tests/heldout_history/`.
- `scripts/`: `em_align_ab.py`, `build_key.py`, `build_tx.py`, `scorer_B.py`, `run_all.sh`, `summarise.py`.
- `results/`: score JSON per test (rerun from this folder); `frozen_run_4Dec/` the stamped run on the blind pairs (same figures); `history/` for the earlier keys.
- `measure/`: group lists measured for profile.json.
- `stamps/`: RFC 3161 tokens (Sectigo, FreeTSA) and OpenTimestamps receipts for each freeze, with `STAMPS.md`.
- `images/`: scan ids and md5s; other units consulted.

### Machine paths kept in frozen files

Added 4 Dec 2026 (audit of PR #1238, S3). A grep of every text file in the folder for `/home/`, `/tmp/`, `/Users/` and
drive letters finds the working path `/home/claude/bb_jablonowski/` on 13 lines in 12 files, all of them frozen and
listed in a stamped manifest. They are left as they were, because an edit would break the SHA-256 the stamp covers:

| file | line | stamp |
|---|---|---|
| `results/frozen_run_4Dec/log1.txt` to `log5.txt` | 2 (`"key"`) | s14_pairs_results |
| `results/frozen_run_4Dec/res_pair1_score.json` to `res_pair5_score.json` | 2 (`"key"`) | s14_pairs_results |
| `tests/pairs_1792/tx/FREEZE_PAIRS_SCORE.txt` | 7 and 8 (md5 of the key and the scorer) | s13_pairs_build_frozen |
| `tests/heldout_history/draw/draw_heldout.py` | 2 (reads `pages_G.txt`) | s01_heldout_draw_v1 |

Read `/home/claude/bb_jablonowski/` as this folder. The files meant and their md5s, checked against the committed
files on 4 Dec 2026: the key frozen as `key/key_B_v3.tsv` is committed as `key/key_B_v3_as_frozen.tsv`
(923d13d17690881406479a53f7f7c895; `key/key_B_v3.tsv` is the same rows with the evidence column added);
`scripts/scorer_B.py` 00f8ce65dc4846bb28bab2212b694ced; `tests/heldout_history/draw/pages_G.txt`
2bfc5882fe952541975c6c42788b2af8 (as in `FREEZE_HELDOUT.txt`).
To rerun the draw, run it from `tests/heldout_history/draw/` with that path changed to `pages_G.txt`. The scripts that
are not frozen (`scripts/*.py`, `scripts/run_all.sh`) carry no machine path and run from the folder as filed; the
`results/*.json` rerun files name the key by its path relative to the folder.
