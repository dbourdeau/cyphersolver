# Round-4 pre-registration (written before transcribing or closely viewing any of the pages below)
Date: 2026-12-03 UTC (frozen time in FREEZE_PREREG_R4.txt).
Pages already seen only as 800 px contact-sheet thumbnails and one 0.4x overview each (phase 1-2): s582, s584, s587. s584 lines 1-6 were transcribed in phase 1
(before the σ rule was known) and line 1 was decoded with the Spa key in the fit test; lines 2-6 were never decoded with the Spa key.

## Key (fixed)
keySpa/key_spa_v4.tsv, md5 bb259bf96f98c1f46e87e61c04550999. No change during the test. 688 has no value: printed "[688]" and counted unread.
Any other code without a value: printed "[code]", unread. Dash rule as frozen (dash under a group cuts its first letter).

## Pages (fixed order; all are WORKING pages not transcribed before, except s584 L2-6 as stated)
1. s587R (scan 587, right page)   2. s584 lines 2 to end (scan 584; line 1 excluded, used in the fit test)
3. s582L (scan 582, left page)    4. s582R (scan 582, right page). s585 is a second image of 582 and is not used.
Each page is a separate test unit.

## Transcription rule
Groups as written; '?' after a doubtful group; _x subscript; ^ dash under the group. The looped σ of this hand is an 8. The number of figures in a group
is the number of separate glyphs seen: "σσ" = 88, "4σ" = 48, "σo" = 80; three figures only when three glyphs are seen. No glyph is settled by meaning
and no decode is run until the page transcription is frozen. (The key is known to me, so this cannot be fully blind; disclosed.)

## Decode
Once, scripts/decode.py with key v4; output = decoded groups only.

## Scoring rule (figure of record per page)
A blind strict judge (a fresh agent, packet without scores or key labels) marks each non-null group sense / not sense. Nulls (rule 1 and 2 of the key)
are excluded. Groups whose value is cut to nothing by a subscript or dash are counted as non-null and shown as "∅"; their number is stated.
Strict sense share = sense groups / non-null groups. PASS per page: >= 65 %.

## Controls (fixed), script r4/control_r4.py (md5 in the freeze), run with python3 -I
Metric: word coverage = letters of the decoded stream covered by a maximum-coverage segmentation into words (length >= 2) of a lexicon built ONLY from the
12 Deboli 1789 despatches (corpus md5-of-md5s asserted = 9c41576acdf36f4ca8267b6222b4f8c2, 4,285 word forms).
Primary null A: 5,000 key shuffles at seeds 20261112 and 7, STRATIFIED by band (6-388 letters/syllables; 400-740 words; 800-840 months, days, punctuation;
900-958 numbers; 1000-1348 names): values are permuted only among codes of the same band.
Secondary: B 5,000 ciphertext-order shuffles; U 5,000 unstratified key shuffles (reported, not in the pass rule).
Pass rule for controls: real key rank 1 of 5,001 in A at both seeds (all four pages pooled, and reported per page).

## Why this control can tell a right key from a shuffled one, when the earlier word control could not
The earlier control (prereg, rank 415/389) shuffled values across ALL codes. Frequent syllable codes then received whole nomenclator words
("Konfederacya", "Petersburg"), which are Deboli lexicon words and are covered letter for letter; the stream gets longer and better covered by chance.
Stratifying keeps word codes giving words and syllable codes giving syllables, so the shuffled stream has the same mix of long and short values; only the
assignment within a band changes, and only the right assignment makes syllables join into words. Tested BEFORE freezing on WORKING pages only
(s586R tx v2 + s589R, key v4; r4/TEST_on_working_pages.json): real 0.7453; A stratified max 0.6999 / 0.6819, rank 1 / 1; U unstratified rank 486 / 480
(reproduces the old failure); B rank 1 / 1. The held-out pages were not used for this test.
