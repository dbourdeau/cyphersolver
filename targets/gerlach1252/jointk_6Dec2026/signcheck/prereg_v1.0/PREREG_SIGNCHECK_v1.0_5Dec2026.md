# Blind recheck of eight second-pass sign readings, Gerlach MS.309: pre-registration v1.0 (5 Dec 2026)

Target gerlach1252 (Wellcome MS.309, Gerlach, *Occulta scripta chymica*), second passes of 4-5 Dec 2026, sections D, E, F, H,
M, N, P1-P5 (and G, I, J for the k and x calls). Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic).
Malcolm approved one blind recheck round of these readings on 5 Dec 2026, 08:18 Brisbane. Modelled on the batch O k recheck
(`/home/claude/kcheck/`, PREREG_KCHECK v1.0, sha256 0b1494e2...; result CONFIRMED, controls 30/30, disputed 21/21, g controls 12/12).

Written and frozen before any crop is cut and before any judge is run. The sha256 of this file is to be posted on issue #1023
before judging starts. Nothing in sections 1-7 changes after this freeze; any departure is written in a dated DEPARTURE note.

## 1. The questions (one per call; never pooled)

In each second pass an image reader who knew the labels and the decode changed blind labels to a sign of Kohn's key. Each call
below is tested on its own: **do judges who know nothing of the key's use, the language or the reading see the changed signs as
the letter the second pass gave them, while they read sure signs of that letter, and sure signs of the rival letter, correctly?**

| call | second-pass reading (label) | what the blind reader wrote | rival letter tested | changed signs (pool) | read words resting on it, by section (record) |
|---|---|---|---|---|---|
| z | dagger: stem with crossbar and small left triangle = z (ZH) | DQ, DQ?, VQ (d, q) in D; 4R?, 4R (r) in E, P3 | d (DQ) and r (4R) | 82: D 38, E 43, P3 1 | D 38, E 36, P3 0 |
| y | flat # / Roman II = y (II) | HASH (m) | m (STAR, E's m) and n (H) | 8: E 8 | E 5 |
| q | barred or reversed 3 = q (QQ) | SEVENX? (p) | p (SEVENX) | 47: F 26, H 21 | F 18, H 20 |
| k | o with a rising pointed arm = k (OAR) | ARW, ARW? (g), OL, OL? (l), SIG, SIG? (d) | g (ARW) and l (OL) | 138: F 23, G 2, H 6, I 18, J 30, M 3, N 12, P1 29, P2 11, P3 3, P4 1 | F 21, G 2*, H 7, I 17, J 24, M 3, N 11, P1 26, P2 10, P3 3, P4 1 |
| x | 4X / curled 4 / Jupiter-like = x (4X) | 4L, 4L? (l), 4C?, #, HASH, G | l (4L) | 45: F 11, G 6, H 7, I 9, J 5, P2 1, P3 4, P4 2 | F 10, G 6*, H 7, I 7, J 4*, P2 1, P3 4, P4 2 |
| u | closed printed 4 with straight stem = u (4U), not the kite 4 = r | 4R, 4R? (r), 4L, 4L? (l) | r (4R) and l (4L) | 418: D 3, E 1, M 34, N 75, P1 168, P2 96, P3 20, P4 18, P5 3 | D 3, E 1*, M 32, N 72, P1 156, P2 93, P3 20, P4 18, P5 3 |
| p | 7 with a mid bar = p (SEVENX) | SEVEN, SEVEN? (e) | e (SEVEN) | 20: M 8, N 3, P1 2, P2 3, P3 4 (+ I 1, not in scope) | M 8, N 3, P1 2, P2 3, P3 3 |
| s | S3 / angular pi with stroke through the flat top = s (S3) | MM, MM? (f), # , II?, HASH? | f (MM) | 76: M 5, P1 8, P2 19, P4 20, P5 24 | M 5, P1 8, P2 18, P4 20, P5 21 |

Pool = every row of the section's frozen `IMAGE_CHECK_<sec>.tsv` whose new label is the call's label, whose old label (without
'?') differs, and whose class contains 'changed'. Words "record" = the section's own frozen sensitivity count (NOTES or sens
output); * = no section record, this check's full enumeration (`WORDS_ON_CALLS_v1.0_5Dec2026.tsv`). The full figures and
what each section's figure becomes without them are in section 5.4 (`CONSEQUENCES_v1.0_5Dec2026.md`).

Out of scope, recorded: key_v3.1 rules R3 (batch F 4R read u) and R4 (batches F, H MM read s) are key rules made before the
second passes, not second-pass readings, and are not tested here; the de call (SIG + SEVEN) is not one of the eight; batch I's
one SEVENX change is outside the named sections.

## 2. Items (frozen in `SELECTION_SIGNCHECK_v1.0_5Dec2026.tsv`, made by `select_signcheck.py`, seed 20261205)

259 items: 148 disputed, 111 controls. Per-item table with section, page.line, token, labels, decoded word and whether that word
is read in the reading: `SAMPLE_TABLE_SIGNCHECK_v1.0_5Dec2026.md`. The selection script is the rule; it was run during
development to check pool sizes, and the file frozen here is the output of the frozen script. No item was chosen or swapped by hand.

**Disputed signs.** All of the pool if it holds 24 or fewer (y 8, p 20); otherwise 20, stratified by section: one to every
section with a changed sign, the rest by largest remainder in proportion to pool size (if a call has more sections than items,
the largest sections first), then `random.Random(20261205*100 + i).sample` within each section, i = call index 0-7 in the
order z y q k x u p s, pools sorted by section, page, line, token.

| call | disputed drawn | by section |
|---|---|---|
| z | 20 of 82 | D 9, E 10, P3 1 |
| y | 8 of 8 | E 8 |
| q | 20 of 47 | F 11, H 9 |
| k | 20 of 138 | F 3, G 1, H 1, I 2, J 3, M 1, N 2, P1 3, P2 2, P3 1, P4 1 |
| x | 20 of 45 | F 4, G 3, H 3, I 3, J 2, P2 1, P3 2, P4 2 |
| u | 20 of 418 | D 1, E 1, M 2, N 3, P1 5, P2 4, P3 2, P4 1, P5 1 |
| p | 20 of 20 | M 8, N 3, P1 2, P2 3, P3 4 |
| s | 20 of 76 | M 2, P1 2, P2 5, P4 5, P5 6 |

Sum 20 + 8 + 20 + 20 + 20 + 20 + 20 + 20 = 148.

**Controls (secure signs).** A sign is secure only if all hold: its label is the same, with no '?', in the blind first pass and
the second pass, at the same token of a line whose token count did not change; key_v3.1 decodes it to the control letter with no
rule; no `IMAGE_CHECK` row on that line names its label (old or new); its decoded word stands unmarked, as one word, in the
section's reading line; the line's position is known (line map or listed strip). Drawn from the call's disputed sections, in
proportion to the disputed draw; where those sections hold fewer than 6, from all eleven named sections (fallback, marked
below). 6 per control letter, same seed stream.

| call | same letter (form) | rival letter(s) (form) | controls |
|---|---|---|---|
| z | z: EPS 6 (no secure ZH or ZX exists: every ZH is a changed sign) | d: DQ 6; r: 4R 6 | 18 |
| y | y: UPA 2 (fallback, H and P3; the only secure y signs; no secure II exists) | m: STAR 6 (E's m; E wrote HASH only for the disputed sign); n: H 6 (fallback, E 1, F 3, N 2) | 14 |
| q | q: QQ before u 6 (fallback, M, N, P2, P3, P5; F and H have no secure q) | p: SEVENX 6 (F, H) | 12 |
| k | k: OAR 6 | g: ARW 6; l: OL 6 | 18 |
| x | x: LX 1 (fallback, E; the only secure x sign; no secure 4X exists) | l: 4L 6 (G, P2-P4) | 7 |
| u | u: 4U 6 | r: 4R 6; l: 4L 6 | 18 |
| p | p: SEVENX 6 | e: SEVEN 6 | 12 |
| s | s: S3 6 | f: MM 6 | 12 |

Sum 18 + 14 + 12 + 18 + 7 + 18 + 12 + 12 = 111. 148 + 111 = 259.

Where no secure sign of the tested form exists (ZH, II, 4X), the same-letter controls are other forms of the letter, as the
batch O check used HRT for k. The x call therefore has almost no same-letter control (1); its validity rests on the rival l
controls (section 6).

## 3. Crops

- **Line position.** Line centre y and text-block x range from the section's frozen line map (`linemap.json`, `linemap_I.json`) or,
  for E, F and J, from the line strips listed in `CROPS_<sec>.tsv` and `tmp/centres_<page>.json` (equal on every line where both
  exist: E 90, F 146, J 162 lines checked, all 0 px apart). Page to scan as in each section's FETCH_LOG.
- **Search strip.** One per line holding an item: IIIF region x = block left - 60 to block right + 60, y = centre +- 100 px,
  `https://iiif.wellcomecollection.org/image/b19695561_<scan>.jp2/<x,y,w,h>/full/0/default.jpg`, plain GET, one at a time,
  1 s apart, no retries unless the reply is not HTTP 200 (then once), md5 and sha256 logged (`FETCH_LOG_SIGNCHECK.txt`).
  248 strips. Strips are working files, never shown to judges.
- **Locating.** The estimated x of token i is placed by its share of the line's ink extent (the `sign_P.py` rule of the second
  passes: units sign 1.0, ',' 0.55, '=' 0.5, '.' ';' ':' 0.4; ink = grey < 110 in centre +- 70 px). The cutter (Claude, who knows
  the labels; this cannot be avoided) views each item's neighbourhood on a review sheet and records the sign's centre (x, and
  y if it stands off the line centre) in `MARKS_SIGNCHECK.tsv`, with a note when the estimate was off by a sign. For disputed
  signs, the IMAGE_CHECK crop the call rests on (region listed in `CROPS_<sec>.tsv`) is recorded beside the item, and the marked
  centre must fall inside that listed region; if it does not, that is logged.
- **Window.** A square of side = the median line pitch of that page (median gap between line centres), centred on the marked
  centre; the cutter may set side x 1.25 when the sign is taller or wider than 0.8 of the side (logged). Neighbouring ink is left.
- **Final crop.** Each window is refetched by its own IIIF region URL (plain GET, one at a time, 1 s apart), converted to
  greyscale, resized to 300 x 300 px (Lanczos), saved as PNG with no metadata: `crop_X###.png`. Box (scan, x, y, w, h), URL,
  bytes and sha256 of every crop in `BOXES_SIGNCHECK_v1.0.tsv`, written before any judge runs.
- **Recut and drops.** A crop whose window does not hold the whole sign at its centre is recut once by the same rule, logged. An
  item whose sign cannot be found on the image is dropped, logged with the reason, and not replaced; the thresholds of section 5
  are then taken on the items that remain (same ceil rule).
- **Neutral ids.** 'X' + 3 digits, `random.Random(20261205 + 7).sample(range(100, 1000), 259)`, assigned in selection-file order.
  The id map (item, id, call, role, true letter, page, line) is kept sealed outside the judge folders.

Second freeze before judging: the box table, the 259 crops, the sealed id map, the judge folders (instructions, candidate lists,
orders, crops) and the scoring script, hashed (md5 + sha256 + `date -u` in one command) and stamped
(`/home/claude/stamps/stamp.sh`). Its hash also goes on #1023.

## 4. Judges

- **Three judges, J1, J2, J3, one folder each:** `/home/claude/sj2_a`, `/home/claude/sj2_b`, `/home/claude/sj2_c`. Each holds eight
  set folders `set1`-`set8`, one per call. Set numbers: `random.Random(20261205 + 11).sample(range(1, 9), 8)` in the call order
  z y q k x u p s: z set2, y set4, q set8, k set5, x set7, u set6, p set1, s set3 (this map is not in the judge folders). Each
  set folder holds only `INSTRUCTIONS.md`, `CANDIDATES.md`, `ORDER.txt` and `crops/` (that call's crops). Folder and file names
  carry no letter. Order: `random.Random(20261205 + 100*j + n).shuffle` of the set's ids, judge j = 1-3, set n = 1-8.
- **Each judge run is a fresh, isolated Claude agent (Opus), started with nothing but the set folder's INSTRUCTIONS.md** as its
  prompt: one run per set per judge (24 runs), tools Read and Write only, no MCP, no project settings, no web, no session
  persistence (`run_judge.sh`, the batch O runner with `--model opus`). Judges see only the crops and the candidate list. They are
  not told the manuscript, the language, any word, any reading, the decode, the question, which items are controls, or how many
  of each letter a set holds.
- **Forced choice** among the set's candidate letters, with confidence 1-3 and a note of up to ten words. A blank or any other
  letter is scored as wrong for every item.
- **Isolation audit:** each transcript is checked after the run. A run that opened any file outside its set folder, searched the
  web or ran code is struck and replaced once by a fresh run on the same folder; the strike is logged.

Candidate letters per set (alphabetical; the call letter is not marked):

| call | set | candidates |
|---|---|---|
| z | set2 | d, q, r, z |
| y | set4 | m, n, s, y |
| q | set8 | e, p, q, w |
| k | set5 | d, g, k, l |
| x | set7 | l, m, r, x |
| u | set6 | l, r, u, x |
| p | set1 | e, f, p, q |
| s | set3 | f, n, s, y |

Shapes shown for each letter (verbatim in every CANDIDATES.md where the letter is a candidate; drawn from Kohn's key of 1889,
MS.309 pp.260-261, as tabulated in key_v3.tsv, reworded without page references or reader notes; Kohn's sheet itself is not
shown, as in the batch O check, because it is in another hand):

- d: a vertical stem with a small triangle or loop on its left side; or a small o with a tail rising steeply to the upper right.
- e: a figure 7; or an 'st'-like joined sign.
- f: a rounded cursive m (arches like a written m, nothing standing above it); or a tall flag or hook; or an F-like sign with two bars.
- g: a small o joined by a level bar to a 7-like hook with a flat top; or a '2e'-like sign.
- k: a small o with a stroke ending in a pointed peak or arrowhead (no flat top); or a heart.
- l: an open figure 4: two separate strokes, the top not closed; or a small o with a cross-arm to the right; or a figure 4 with a curled foot.
- m: a hash sign #; or an asterisk.
- n: an H: two posts joined by one bar, often slanted; or an x.
- p: a figure 7 with a crossbar through it; or a crossed double l.
- q: a reversed 3, or an E, with a middle bar; or a down-pointing triangle on a long stem.
- r: a closed figure 4 with the stem through the middle, its bottom ending in a point (like a kite, or a triangle on a cross); or a euro-like sign (a c with two bars).
- s: an angular pi- or m-like sign with a vertical stroke rising through its flat top, often crossed; or a pi; or an h with a bar; or an 'rt'-like joined sign.
- u: a closed figure 4 of printed form: a small closed triangle at the upper left, a bar running right, a straight stem with a flat foot, no point; or a circle with a long vertical stroke.
- w: a rhombus or slanted square; or a figure 3.
- x: a figure 4 with a loop at the top, or a 2-like curve crossed by a stem; or a script capital L.
- y: a Roman II: two level bars with two short posts between them (a pi without overhang); or an upward arrow.
- z: a stem with a crossbar, its foot hooked like a reversed J; or an epsilon; or a cross with a bar on top.

Judge prompt (verbatim, the same for every set; FOLDER, N_LET, LETTERS, N_IMG filled per set by `briefs.py`):

> You are judging handwritten signs from an old manuscript, one sign per image. Work only with the files in FOLDER; do not open
> any other file or path, do not search the web, and do not run any code that reads anything outside FOLDER. FOLDER/CANDIDATES.md
> lists N_LET candidate letters (LETTERS) and, for each, the shape or shapes of its sign in the key of this cipher. FOLDER/crops/
> holds N_IMG images, each showing one sign at its centre (neighbouring ink at the edges is not part of it). Take the crops in the
> order listed in FOLDER/ORDER.txt. For each, compare the centre sign with the shapes in CANDIDATES.md and say which of the
> candidate letters it is. You must choose one of LETTERS for every image. Write FOLDER/ANSWERS.tsv with a header line and one row
> per crop: id, letter, confidence (1 = guess, 2 = probable, 3 = sure), note (up to ten words on the shape you relied on). Judge
> each image on its own shape; do not try to make the letters spell anything.

## 5. Scoring and decision rule (per call; never pooled across calls)

Each crop's verdict is the letter given by at least 2 of the 3 judges; otherwise "split" (wrong for every item).

For call c with n_d disputed items and n_c controls:
- **A** = disputed items whose verdict is the second-pass letter c.
- **C** = controls whose verdict is their true letter (same-letter and rival controls together).
- **CONFIRMED** if A >= ceil(0.80 x n_d) and C >= ceil(0.90 x n_c). Otherwise **NOT CONFIRMED**, reported with its reason:
  "controls failed" (C under the bar: the judges could not do the task for this call, so the test says nothing either way) or
  "disputed signs not seen as c" (C met, A under the bar).

| call | n_d | A needed | n_c | C needed |
|---|---|---|---|---|
| z | 20 | ceil(16.0) = 16 | 18 | ceil(16.2) = 17 |
| y | 8 | ceil(6.4) = 7 | 14 | ceil(12.6) = 13 |
| q | 20 | 16 | 12 | ceil(10.8) = 11 |
| k | 20 | 16 | 18 | 17 |
| x | 20 | 16 | 7 | ceil(6.3) = 7 |
| u | 20 | 16 | 18 | 17 |
| p | 20 | 16 | 12 | 11 |
| s | 20 | 16 | 12 | 11 |

**5.2 Section rule.** Where a section holds 5 or more of a call's sampled disputed signs, that section keeps the call only if the
call is CONFIRMED and the section's own agreement is at least ceil(0.80 x its count): z D 9 (8), z E 10 (8), y E 8 (7), q F 11 (9),
q H 9 (8), u P1 5 (4), p M 8 (7), s P2 5 (4), s P4 5 (4), s P5 6 (5). Sections with fewer sampled signs take the call's outcome.

**5.3 What follows.**
- CONFIRMED (and the section rule met): the call is supported blind on its sample; the section figures of record stand. The
  unsampled signs are not tested one by one; the result speaks for the shape distinction on these pages.
- NOT CONFIRMED in a section: every read word in that section resting on the call becomes a hole in the record; the section figure
  becomes the "without" line below. No per-sign credit is given back (the unsampled signs were not judged). For "controls failed"
  the figure of record also falls to the "without" line, the failure is reported, and any retest needs a new pre-registration.
- Whether a section then moves class is Malcolm's call; the test only supplies the figures.

**5.4 Section figures without each call** (`CONSEQUENCES_v1.0_5Dec2026.md`; need = ceil(0.95 x words)):

| call | section | words / read | need | words on call | without | share | against need |
|---|---|---|---|---|---|---|---|
| z | D | 993 / 971 | 944 | 38 | 933 | 93.96% | fails by 11 |
| z | E | 747 / 724 | 710 | 36 | 688 | 92.10% | fails by 22 |
| z | P3 | 969 / 940 | 921 | 0 | 940 | 97.01% | passes by 19 |
| y | E | 747 / 724 | 710 | 5 | 719 | 96.25% | passes by 9 |
| q | F | 830 / 796 | 789 | 18 | 778 | 93.73% | fails by 11 |
| q | H | 928 / 898 | 882 | 20 | 878 | 94.61% | fails by 4 |
| k | F | 830 / 796 | 789 | 21 | 775 | 93.37% | fails by 14 |
| k | G | 857 / 813 | 815 | 2* | 811 | 94.63% | fails by 4 (fails already) |
| k | H | 928 / 898 | 882 | 7 | 891 | 96.01% | passes by 9 |
| k | I | 1133 / 1073 | 1077 | 17 | 1056 | 93.20% | fails by 21 (fails already) |
| k | J | 1206 / 1142 | 1146 | 24 | 1118 | 92.70% | fails by 28 (fails already) |
| k | M | 416 / 403 | 396 | 3 | 400 | 96.15% | passes by 4 |
| k | N | 893 / 852 | 849 | 11 | 841 | 94.18% | fails by 8 |
| k | P1 | 959 / 918 | 912 | 26 | 892 | 93.01% | fails by 20 |
| k | P2 | 992 / 963 | 943 | 10 | 953 | 96.07% | passes by 10 |
| k | P3 | 969 / 940 | 921 | 3 | 937 | 96.70% | passes by 16 |
| k | P4 | 890 / 864 | 846 | 1 | 863 | 96.97% | passes by 17 |
| x | F | 830 / 796 | 789 | 10 | 786 | 94.70% | fails by 3 |
| x | G | 857 / 813 | 815 | 6* | 807 | 94.17% | fails by 8 (fails already) |
| x | H | 928 / 898 | 882 | 7 | 891 | 96.01% | passes by 9 |
| x | I | 1133 / 1073 | 1077 | 7 | 1066 | 94.09% | fails by 11 (fails already) |
| x | J | 1206 / 1142 | 1146 | 4* | 1138 | 94.36% | fails by 8 (fails already) |
| x | P2 | 992 / 963 | 943 | 1 | 962 | 96.98% | passes by 19 |
| x | P3 | 969 / 940 | 921 | 4 | 936 | 96.59% | passes by 15 |
| x | P4 | 890 / 864 | 846 | 2 | 862 | 96.85% | passes by 16 |
| u | D | 993 / 971 | 944 | 3 | 968 | 97.48% | passes by 24 |
| u | E | 747 / 724 | 710 | 1* | 723 | 96.79% | passes by 13 |
| u | M | 416 / 403 | 396 | 32 | 371 | 89.18% | fails by 25 |
| u | N | 893 / 852 | 849 | 72 | 780 | 87.35% | fails by 69 |
| u | P1 | 959 / 918 | 912 | 156 | 762 | 79.46% | fails by 150 |
| u | P2 | 992 / 963 | 943 | 93 | 870 | 87.70% | fails by 73 |
| u | P3 | 969 / 940 | 921 | 20 | 920 | 94.94% | fails by 1 |
| u | P4 | 890 / 864 | 846 | 18 | 846 | 95.06% | passes by 0 |
| u | P5 | 523 / 504 | 497 | 3 | 501 | 95.79% | passes by 4 |
| p | M | 416 / 403 | 396 | 8 | 395 | 94.95% | fails by 1 |
| p | N | 893 / 852 | 849 | 3 | 849 | 95.07% | passes by 0 |
| p | P1 | 959 / 918 | 912 | 2 | 916 | 95.52% | passes by 4 |
| p | P2 | 992 / 963 | 943 | 3 | 960 | 96.77% | passes by 17 |
| p | P3 | 969 / 940 | 921 | 3 | 937 | 96.70% | passes by 16 |
| s | M | 416 / 403 | 396 | 5 | 398 | 95.67% | passes by 2 |
| s | P1 | 959 / 918 | 912 | 8 | 910 | 94.89% | fails by 2 |
| s | P2 | 992 / 963 | 943 | 18 | 945 | 95.26% | passes by 2 |
| s | P4 | 890 / 864 | 846 | 20 | 844 | 94.83% | fails by 2 |
| s | P5 | 523 / 504 | 497 | 21 | 483 | 92.35% | fails by 14 |

Each line is one call alone. Where two calls both fail in one section, the words resting on both are counted once (overlaps are
taken from the section's sensitivity lists when the result is written; they are not added here).

## 6. What is reported

Whatever the result, per call and per section, never pooled across calls: every judge's answers; each item's three letters and
verdict; A, C, the thresholds and the outcome with its reason; per section the disputed agreement (count and share) and the
section-rule outcome; a confusion table of true letter against verdict for the controls; per-judge agreement; the confidence
spread; the isolation audit; and each section's figure after the outcome, with the arithmetic. No item, judge, threshold or rule
changes after this freeze.

## 7. Known limits

- The cutter knows the labels; the box rule, the published box table and the listed-region check are the guard.
- Judges see text descriptions of Kohn's shapes, not images of sure signs (the batch O check showed a reference sheet from batch L).
  This is harder than batch O's task; the controls measure whether the judges can do it, per call.
- No secure sign of the tested form exists for z (ZH), y (II) and x (4X); same-letter controls are other forms of the letter (y 2,
  x 1). For x, validity rests on the 6 rival l controls; for y, on 6 m and 6 n controls.
- Fallback controls (y, q, and the y n controls) come from other sections than the disputed signs; the same scribe, scans and
  imaging, but other pages.
- The judges are the same model family as the reader that made the calls, though with no context; their errors may be correlated.
- 20 signs per call tests the shape distinction on a sample, not each changed sign. The u call (418 signs) is tested on 20.
- Neighbouring ink inside a window can carry shape cues; it is left in the same way for every item.
- The test does not test whether the words are the right German or Latin.

## 8. Files in this freeze

`PREREG_SIGNCHECK_v1.0_5Dec2026.md` (this file); `SELECTION_SIGNCHECK_v1.0_5Dec2026.tsv` (259 items; not shown to judges);
`SAMPLE_TABLE_SIGNCHECK_v1.0_5Dec2026.md`; `WORDS_ON_CALLS_v1.0_5Dec2026.tsv` (full enumeration per call and section);
`CONSEQUENCES_v1.0_5Dec2026.md`; scripts `common.py`, `select_signcheck.py`, `words_on_calls.py`, `consequences.py`,
`sample_table.py`, `briefs.py`. Inputs read (sha256 in the freeze file): for each section the BLIND pass-1 and pass-2 files,
`IMAGE_CHECK`, `CHECK_DRAFT` (D, H, M, N), `CROPS`, the pass-2 decode, the reading body, the line map and `FETCH_LOG`.
