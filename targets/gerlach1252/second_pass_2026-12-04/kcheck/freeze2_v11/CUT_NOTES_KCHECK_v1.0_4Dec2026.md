# KCHECK crop set v1.0 (4 Dec 2026): how the crops were cut, and every departure from PREREG_KCHECK v1.0

PREREG_KCHECK v1.0 (sha256 0b1494e2469c25fc96f03a81cf97bdfcb737bee8aea15fae8a8698f27186b2c3) was posted on issue #1023
by the coordinator at about 04:07Z, before any crop was cut.

## What was done

- Images: the full-size Wellcome scans already on disk (`fr_gerlach/O2/img/full0174-0183.jpg`, `fr_gerlach/img/full0103-0112.jpg`);
  nothing was refetched. Their sha256 values are listed in `FREEZE_CROPSET_KCHECK_v1.0.txt`.
- Line centres: an ink-profile peak finder (`lines_k.py`, the same method as `fr_gerlach/scripts2/composite2.py`).
  Where the peak count did not match the blind line count, the list was set by eye from a 1/5 preview (`ylists.json`):
  172 (a missed short line 2 added at y 915; the ruled line dropped), 177 (header peak dropped), 117 and 118 (the
  full list kept; checked against the decoded words of the lines used).
- Locating (the cutter is Claude, which knew every label and role): for each of the 96 signs the cutter marked the
  sign's horizontal ink span on the scan (`marks_v6.tsv`, columns xl, xr). This took several passes: the first marks
  were read off half-size strips and many were 50-250 px out, so each sign was found again on 1:1 context strips with a
  pixel ruler (`ctx.py`) and the marks corrected until the sign sat in its window. These passes changed only where
  the sign is, never the window rule or the processing.
- Window and processing: exactly as frozen (`cut_kcheck.py`): ink box from the marked span, widened by ink touching its
  edges (at most 25 px a side), the row run of ink around the line centre (gaps up to 6 px); square side = median
  line pitch of the page, or 1.25 x the larger box side if the box is over 0.8 of the pitch; greyscale, 300 x 300 px
  Lanczos, JPEG quality 92, no metadata (JFIF header only).

## Departures from the frozen text

1. **Row band (13 of 96 signs).** PREREG section 3 gives no rule for a sign whose row run is captured by a ruled
   frame line or by the line above or below. For 13 signs the cutter gave an explicit row band (`band` column) and,
   for 7 of them, a corrected line centre (`y_override`; first or last lines of a page, where the peak finder sat on
   the ruled line). Three more signs have a corrected line centre without a band: 112 L01 tok6 (reference), 173 L23
   tok0 (g control) and 173 L23 tok1 (l control). The 13 with a band: 175 L05 tok10 (disputed), 174a L05 tok15 (disputed), 171 L14 tok16, 174 L09 tok6, 176 L13 tok17
   (o controls), 111 L01 tok1, 111 L24 tok8, 119 L23 tok2, 113 L01 tok11, 117 L15 tok19, 119 L02 tok0, 112 L06 tok13,
   112 L24 tok15 (reference exemplars). The window size and centring rule are unchanged.
2. **Recuts.** PREREG allows one recut per crop. Counted against the rule, every crop was cut by the same rule on
   corrected marks several times (locating, as above); the final set was cut once, in one run, from `marks_v6.tsv`.
   No crop was dropped. All 63 judged crops and 33 reference exemplars are present.
3. **Two disputed crops sit off centre**: 175 L05 tok10 ('schlagck') and 174a L05 tok15 ('koll') show the whole sign
   in the upper or lower half of the window, because a long stroke of a neighbouring line joins the row run. Kept as
   cut, by the rule, after a row band; the whole sign is in view in both.
4. **Neighbouring signs**: as frozen, neighbouring ink inside a window was not erased. In some crops (for example
   171 L02 tok4, where the CC circle sits beside the disputed sign) a whole neighbouring sign is in view; the judges'
   instruction names the centre sign.

## A point for the coordinator before judging

The judge folder paths frozen in PREREG section 4 (`/home/claude/kcheck_judge_J1` ...) contain the string "kcheck",
and the paths appear in each judge's `INSTRUCTIONS.md`. A judge could read "kcheck" as "k check", a cue toward k.
Kept as frozen. Changing the paths to neutral names before any judge runs would need a crop-set re-freeze (v1.1)
and a logged departure.

## Counts

- Judged crops: 21 disputed + 42 controls = 63 (ids X100-X999, `random.Random(20261204 + 7).sample(range(100, 1000), 63)`,
  in selection order; 63 unique).
- Reference exemplars: 33 (11 forms x 3), on `REFERENCE.jpg`, rows k, g, o, l, h, d; d has 3 exemplars, the others 6.
- Judge orders: `random.Random(20261204 + 100*j).shuffle` for j = 1, 2, 3; the three orders differ (md5 of ORDER.txt
  in the freeze file).
- Scoring script dry-run on synthetic answers only (no judge has run): all-k disputed with true controls gives
  CONFIRMED, 18 credited, 801 / 832; all-g disputed gives REJECTED, 783; g controls all judged k gives REJECTED, 783.
  Page sums equal the batch figure in each case.
