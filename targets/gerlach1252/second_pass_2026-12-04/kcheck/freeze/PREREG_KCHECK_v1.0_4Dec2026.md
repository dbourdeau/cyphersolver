# Blind recheck of the o-with-hook = k call, Gerlach batch O: pre-registration v1.0 (4 Dec 2026)

Target gerlach1252 (Wellcome MS.309, Gerlach, *Occulta scripta chymica*), batch O (pp.171-178), PR #1226, branch
`gerlach-batchO-second-pass-4dec2026`, head 5ac7db7a. Malcolm McBratney's project, working with Claude (Anthropic).
Written and frozen before any crop is cut and before any judge is run. The hash of this file is to be posted on
issue #1023 before judging starts.

## 1. The question

The batch O second pass (`O2/reading_O_pass3.md`, v1.1) changed 20 signs that the blind reader wrote ARW (g) to OAR (k),
on the reading that "an o with a rising pointed hook is the k sign, not the g sign, which is an o joined to a
flat-topped 7". The reader knew the labels and the reading when it made that call. The batch figure rests on it:

- with the k call: 800 / 832 = 96.15% (bar ceil(0.95 x 832) = ceil(790.4) = 791; passes by 9);
- without the 17 counted words resting on it: 800 - 17 = 783 / 832 = 94.11% (fails by 791 - 783 = 8).

Batch G's second pass found the opposite for its pages: "the g and k signs are drawn alike (an o with a hook)", and left
every g/k slip a hole (`G2/reading_G_pass2.md` line 11; `G2/SLIPCHECK_G.tsv`, rows marked "g/k sign, not separable").

The test asks one thing: **on the O pages, do judges who know nothing of the key, the language or the reading see the
disputed signs as the hand's k, and the hand's sure g signs on the same pages as g?** If both, the shape distinction
the call relies on is real on these pages. If judges cannot separate them, the 17 words rest on sense alone and are
counted as holes, as batch G did.

Malcolm's decision of 4 Dec 2026 holds batch O at "read in part" until this test is done.

## 2. Items (frozen in `SELECTION_KCHECK_v1.0_4Dec2026.tsv`, made by `select_kcheck.py`, seed 20261204)

Positions are given as page, line and decode sign index (0-based count of signs in the line of
`O2/O_pass3_v31.tsv` / `L2/L_pass2_v31.tsv`, word separators not counted).

**Disputed, 21 instances (all of them, no sampling):** every sign labelled OAR on the O pages (20: each was ARW in the
blind pass and changed in the slip check) plus 178 L07 sign 18 (ARW, 'dick', left slip-undecided). Of the 20 OAR:
18 sit in the 17 counted words (175 'kranckheiten' carries two), 2 in words that are holes for another sign
(175b L23 'kleinst', 177 L16 'klein').

**Controls, 42 instances, all from the O pages (same hand, same scans, same imaging):**

| letter | sign forms | pool | drawn |
|---|---|---|---|
| g | ARW | 20 | 12 |
| k | HRT (heart) | 11 | 6 |
| o | NINE, LEO | 57 | 6 |
| l | OL, 4L | 72 | 6 |
| h | C, PLUS | 42 | 6 |
| d | SIG | 99 | 6 |

Total controls 12 + 6 + 6 + 6 + 6 + 6 = 42. Total crops judged: 21 + 42 = 63.

A sign enters a control pool only if all of these hold: its decoded letter is the control letter; its label has no
'?' in the second pass and is the same label in the blind first pass (`O_v31.tsv`); its word is counted read in
`reading_O_pass3.md` (not `<...>`, `word?` or `[?]`); the line's word count matches between the decode and the reading;
and no row of `doubts_O.tsv`, `IMAGE_CHECK_O.tsv` or `SLIPCHECK_O.tsv` for that line names its label. Draw: Python
`random.Random(20261204*100 + i).sample(pool, n)`, pools sorted by page, line, index, i = 0..5 in the table order.

Why these letters. The brief named sure k, o, l and h. Two more are added: **g**, because g is the rival reading and
the test cannot tell "the disputed signs are k" from "every o-with-hook looks like k to a judge" without sure g signs
from the same pages; and **d**, because the hand's d (SIG, an o with a tail rising to the right) is the nearest other
o-based shape. o (NINE/LEO), l (OL, an o with a cross-arm) and h are the easy and o-based distractors. k controls are
HRT because no sure o-hook k exists on the O pages: all 20 are the disputed ones.

**Reference sheet, 33 exemplars, from batch L (pp.110-119, scans 0103-0112; read at 919/955 = 96.23%), outside batch
O:** 3 exemplars of each sign form, drawn by the same pool rules from `L_pass2_v31.tsv`, `L_v31.tsv`,
`reading_L_pass2.md`, `doubts_L.tsv`, `IMAGE_CHECK_L.tsv` (seed `20261204*1000 + i`): k: HRT 3, OAR 3; g: ARW 3, G 3;
o: NINE 3, LEO 3; l: OL 3, 4L 3; h: C 3, PLUS 3; d: SIG 3. Total 11 x 3 = 33. One rule is waived and recorded here:
batch L has no blind-labelled OAR, only 6 OAR made by a sighted image check (pool after the read-word rule: 4), so the
k o-hook exemplars (110 L19 'konnet', 110 L22 'gedecket', 119 L04 'erkalten') carry the same kind of sighted call as
the disputed signs. The inference therefore rests on the discrimination rule in section 5 (disputed signs against sure
g signs from the same O pages), not on the reference labels alone. Kohn's 1889 key sheet is not shown: it is in
another hand.

## 3. Crops

- Source: the full-size Wellcome IIIF images already fetched (`O2/img/full0174-0183.jpg`, `img/full0103-0112.jpg`,
  md5 in the two `FETCH_LOG.txt` files; native 3386-3393 px, the public ceiling). Any image refetched is a plain GET,
  one at a time, logged with md5.
- Locating: the cutter (Claude, who knows the labels; this cannot be avoided) finds each sign on its line strip by its
  index in the line and marks the sign's ink box: the main body and every stroke touching it or within 0.15 line pitch
  of it, up to the neighbouring sign's ink. For the disputed signs and the ARW controls the box must include any
  stroke to the right of the ring, whatever its form, so that a hook or a 7 is never cut off.
- Window: a square of side equal to the median line pitch of that page (gap between line centres), centred on the
  ink-box centre; if the ink box is wider or taller than 0.8 of the side, the side is set to 1.25 x the larger box
  dimension. Neighbouring ink inside the window is left, not erased.
- Processing, the same for every crop and every reference exemplar: greyscale, no contrast or sharpening change,
  resized to 300 x 300 px (Lanczos), JPEG quality 92, metadata stripped.
- Every box (scan, x, y, w, h in native pixels, usable as a IIIF region) is written to `BOXES_KCHECK_v1.0.tsv` before
  any judge runs. A crop whose window does not hold the whole sign at its centre is recut once by the same rule, and the
  recut is logged; no crop is dropped after cutting except for that reason, and any drop is logged with the reason.
- Neutral ids: the 63 crops get ids 'X' + a 3-digit number, `random.Random(20261204 + 7).sample(range(100, 1000), 63)`
  assigned in selection-file order. The file name is the id. The id map is kept sealed outside the judge folders.
- Reference sheet: one image, one row per letter (k, g, o, l, h, d), the exemplars of each form side by side and
  labelled only with the letter. No words, no page numbers, no sign names.

Second freeze before judging: `BOXES_KCHECK_v1.0.tsv`, the sealed id map, the 63 crops, the reference sheet, the
judge instructions and the scoring script, hashed (md5 + sha256 + `date -u`) and stamped. Its hash also goes on #1023.

## 4. Judges

- **3 judges**, each a fresh, isolated Claude agent with no history of this project, started with nothing but the path
  of its own judge folder (`/home/claude/kcheck_judge_J1`, `_J2`, `_J3`). Each folder holds only `INSTRUCTIONS.md`,
  `REFERENCE.jpg`, `crops/` (the 63 files) and `ORDER.txt` (that judge's order, a separate shuffle:
  `random.Random(20261204 + 100*j)` for judge j).
- They are not told the manuscript, the language, the key, any reading, the question being tested, which items are
  controls or how many letters each item set holds.
- Forced choice: one of k, g, o, l, h, d for every crop, with a confidence 1-3 and a note of up to ten words on the
  shape. No "none" or "unsure" option. An item left blank or given another letter is scored as not-k and not-g.
- Isolation audit: each judge's transcript is checked after it ends. A judge that opened any file outside its folder,
  searched the web or ran a decode is struck and replaced once by a fresh judge on the same folder; the strike is
  logged. The judge prompt is fixed below.

Judge prompt (verbatim, the same for all three):

> You are judging handwritten signs from an old manuscript, one sign per image. Work only with the files in
> FOLDER; do not open any other file or path, do not search the web, and do not run any code that reads anything
> outside FOLDER. FOLDER/REFERENCE.jpg shows sure examples of six letters as this scribe writes them: each row is one
> letter (k, g, o, l, h, d), and a letter may have more than one form. FOLDER/crops/ holds 63 images, each showing one
> sign at its centre (neighbouring ink at the edges is not part of it). Take the crops in the order listed in
> FOLDER/ORDER.txt. For each, compare the centre sign with the reference sheet and say which of the six letters it is.
> You must choose one of k, g, o, l, h, d for every image. Write FOLDER/ANSWERS.tsv with a header line and one row per
> crop: id, letter, confidence (1 = guess, 2 = probable, 3 = sure), note (up to ten words on the shape you relied on).
> Judge each image on its own shape; do not try to make the letters spell anything.

## 5. Scoring and pass rule

Each crop's verdict is the letter given by at least 2 of the 3 judges; otherwise "split" (neither k nor g).

1. **Validity gate (judges can do the task):** the 30 easy controls (k-HRT 6, o 6, l 6, h 6, d 6) correct by majority
   in at least 25 of 30 (83%). If not met: **INVALID**.
2. Let **K** = disputed instances with verdict k (of 21) and **Gc** = g controls with verdict g (of 12).
   - **CONFIRMED**: K >= 17 (81%) and Gc >= 10 (83%).
   - **REJECTED**: K <= 10 (under 50%) or Gc <= 6 (judges cannot tell the hand's g from its k on these pages).
   - **MIXED**: anything else (K 11-16 with Gc >= 7, or K >= 17 with Gc 7-9).
   For scale only (not a rule): if each judge's k/g choice were a coin toss, P(K >= 17 of 21) = 0.0036 and
   P(Gc >= 10 of 12) = 0.019.

**Word credit.** A counted word is credited back only if every disputed sign in it qualifies: under CONFIRMED a
majority k verdict; under MIXED a unanimous (3 of 3) k verdict; under REJECTED or INVALID nothing is credited.
'dick' (178 L07), a hole now, is credited as read only by the same rule; 175b 'kleinst' and 177 'klein' stay holes
whatever the verdict, because another sign in each is undecided.

**Batch figure** = 783 + credited words. Credited words can be 0 to 18 (17 + 'dick').

| outcome | credited | figure | share | against bar 791 |
|---|---|---|---|---|
| all 18 credited | 18 | 783 + 18 = 801 | 801 / 832 = 96.27% | passes by 10 |
| the 17 credited, not 'dick' | 17 | 783 + 17 = 800 | 800 / 832 = 96.15% | passes by 9 |
| bare pass | 8 | 783 + 8 = 791 | 791 / 832 = 95.07% | passes by 0 |
| one short | 7 | 783 + 7 = 790 | 790 / 832 = 94.95% | fails by 1 |
| REJECTED or INVALID | 0 | 783 | 783 / 832 = 94.11% | fails by 8 |

The batch passes if and only if at least 8 words are credited (783 + 8 = 791).

Per page (words; read with the k call; read without it; need = ceil(0.95 x words); counted k words):

| page | words | with k | without k | need | k words | passes without k | can pass |
|---|---|---|---|---|---|---|---|
| 171 | 99 | 97 | 97 - 5 = 92 | 95 | 5 | no | with >= 3 of its 5 |
| 172 | 82 | 79 | 79 | 78 | 0 | yes | yes |
| 173 | 101 | 101 | 101 - 4 = 97 | 96 | 4 | yes | yes |
| 174 | 91 | 89 | 89 | 87 | 0 | yes | yes |
| 174a | 88 | 84 | 84 - 1 = 83 | 84 | 1 ('koll') | no | with it |
| 175 | 84 | 80 | 80 - 4 = 76 | 80 | 4 | no | only with all 4 |
| 175b | 87 | 82 | 82 - 1 = 81 | 83 | 1 ('bekomet') | no | no (max 82) |
| 176 | 97 | 90 | 90 - 1 = 89 | 93 | 1 ('klein') | no | no (max 90) |
| 177 | 68 | 64 | 64 | 65 | 0 | no | no (max 64) |
| 178 | 35 | 34 | 34 - 1 = 33 | 34 | 1 ('klenen') + 'dick' | no | with either |

Check: without k, 92 + 79 + 97 + 89 + 83 + 76 + 81 + 89 + 64 + 33 = 783. k words 5 + 4 + 1 + 4 + 1 + 1 + 1 = 17.
pp.175b, 176 and 177 fail under every outcome.

**What each outcome does.**
- CONFIRMED: the call is supported blind; the figure is 783 + credited (800 or 801 if all qualify). Whether batch O
  then moves from "read in part" is Malcolm's call; the test only supplies the figure. Three pages still fail.
- MIXED: only unanimous-k words come back; the shape call is recorded as not established for this hand; the figure is
  783 + unanimous words, and the batch passes only if that is at least 791.
- REJECTED: the 17 words become holes in the record: 783 / 832 = 94.11%; batch O stays "read in part"; the slip-check
  note "o with a rising pointed hook = k" is withdrawn from the O reading, in line with batch G.
- INVALID: no change to the hold; the figure of record stays 783 / 832 = 94.11% with 800 as a sensitivity line; the
  failure is reported, and a redesigned test needs a new pre-registration.

Everything is reported: per-judge answers, per-item verdicts, confusion table of true letter against verdict for the
controls, K, Gc, the gate, the outcome and the arithmetic, whatever the result. No item, judge or threshold changes
after this freeze.

## 6. Known limits

- The cutter knows the labels; the box rule and the published box table are the guard.
- The k o-hook reference exemplars are sighted calls (section 2).
- The judges are the same model family as the reader that made the call, though with no context; their errors may be
  correlated.
- Neighbouring ink inside a window can carry shape cues; it is left in the same way for every item.
- The test settles the shape question for these 21 signs only. It does not test whether the reading's words are the
  right German.

## 7. Files in this freeze

`PREREG_KCHECK_v1.0_4Dec2026.md` (this file), `SELECTION_KCHECK_v1.0_4Dec2026.tsv` (96 rows: 21 disputed, 42 controls,
33 reference exemplars; not shown to judges), `select_kcheck.py` (the script that made it). Inputs read:
`/home/claude/fr_gerlach/O2/{O_pass3_v31.tsv, O_v31.tsv, reading_O_pass3.md, doubts_O.tsv, IMAGE_CHECK_O.tsv,
SLIPCHECK_O.tsv}`, `/home/claude/fr_gerlach/L2/{L_pass2_v31.tsv, L_v31.tsv, reading_L_pass2.md, doubts_L.tsv,
IMAGE_CHECK_L.tsv}`.
