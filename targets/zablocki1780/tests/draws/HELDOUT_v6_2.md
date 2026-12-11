# HELDOUT_v6_2: fresh held-out despatches for the key v6.2 test. Drawn BEFORE any new transcription for key v6.2 (no crop viewed, no page fetched, no part written by the drawing agent).
# Drawn 2026-12-03T08:16:56Z. Python 3.13.18, random.seed(7); random.sample(sorted remaining candidates, 3). Written by an AI agent; not checked by a person.
# Candidate list: HELDOUT_v6_candidates.tsv (81 rows, md5 dea2c8f2e55bc5a424b08f5c41af1819, frozen with HELDOUT_v6, unchanged). Its own rule (set before the first draw) already leaves out the barred
#  scans of ZbPop 14 (25-35, 58-68, 80-92, 134-145, 182-194), the despatches in them and the last despatch before each barred range.
# Exclusion rule for this draw (set by the main chat before the draw):
#  (1) USED: Nos 119, 176, 205 (held-out set v6, tested once with key v6.1, stamped 08:15Z). They are out for testing AND for training.
#  (2) TRAINING: every No from 199 to 208 (in the candidate file: 199, 201, 207, 208; 205 is already under (1); 200, 202, 203, 204, 206 are not in the file).
#  (3) ADJACENT: any despatch next to (1) or (2). Read here as the neighbour by despatch number (No - 1, No + 1), which is also the neighbour in the cipher volume and in the clear-copy volume:
#      118, 120, 175, 177 (in the file, removed) and 198, 209 (not in the file). This reading of "adjacent" is the drawing agent's; a wider one (e.g. two numbers either side) would need a new draw.
# 81 candidates - 11 excluded (119, 176, 205; 199, 201, 207, 208; 118, 120, 175, 177) = 70 remaining. Full enumeration is in the script output below.
#
# CODE (scripts/draw_v6_2.py, run as: python3 -I scripts/draw_v6_2.py HELDOUT_v6_candidates.tsv)
    # Fresh held-out draw for the key v6.2 test. Reads HELDOUT_v6_candidates.tsv (frozen, 81 rows); prints the exclusions and the draw.
    import random, sys
    rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])][1:]
    USED = {119, 176, 205}                    # held-out set v6, tested with key v6.1: used up
    TRAIN = set(range(199, 209))              # training block Nos 199-208 (199, 200, 201, 202, 207, 208 read or to be read)
    ADJ = {n + d for n in USED | TRAIN for d in (-1, 1)} - USED - TRAIN   # neighbours by despatch number: 118, 120, 175, 177, 198, 209
    out = [r for r in rows if int(r[0]) in USED | TRAIN | ADJ]
    keep = sorted([r for r in rows if int(r[0]) not in USED | TRAIN | ADJ], key=lambda r: int(r[0]))
    print('candidates in file:', len(rows))
    print('excluded:', len(out), ' '.join(r[0] + ('(used)' if int(r[0]) in USED else '(train)' if int(r[0]) in TRAIN else '(adjacent)') for r in out))
    print('adjacent numbers not in the candidate file:', sorted(ADJ - {int(r[0]) for r in rows}))
    print('remaining:', len(keep), ' '.join(r[0] for r in keep))
    random.seed(7)
    pick = random.sample(keep, 3)
    print('draw order:', ' '.join(r[0] for r in pick))
    for r in sorted(pick, key=lambda r: int(r[0])): print('\t'.join(r))
#
# OUTPUT (run twice, same output both times)
    candidates in file: 81
    excluded: 11 118(adjacent) 119(used) 120(adjacent) 175(adjacent) 176(used) 177(adjacent) 199(train) 201(train) 205(used) 207(train) 208(train)
    adjacent numbers not in the candidate file: [198, 209]
    remaining: 70 66 67 69 70 71 72 73 81 82 83 85 88 89 96 97 98 105 106 107 108 109 111 114 115 117 121 123 125 129 130 131 148 149 150 151 152 153 157 158 160 161 162 171 172 178 180 181 182 183 184 185 187 188 189 192 196 214 215 216 220 222 224 228 232 234 236 237 239 240 243
    draw order: 162 108 185
    108	1790-05-29	ZbPop 372 s596	ZbPop 14 s99
    162	1791-01-15	ZbPop 373 s153	ZbPop 14 s177
    185	1791-04-05	ZbPop 373 s254	ZbPop 14 s221
#
# THE DRAW
no	date	clear_copy	cipher_start
108	1790-05-29	ZbPop 372 s596	ZbPop 14 s99
162	1791-01-15	ZbPop 373 s153	ZbPop 14 s177
185	1791-04-05	ZbPop 373 s254	ZbPop 14 s221
#
# PAGES NOW CLOSED (from the two header inventories: start scan to the scan before the next header; derived from thumbnails, not confirmed at full size)
#  No 108: cipher ZbPop 14 s99-100; clear copy ZbPop 372 s596-601 (next header, No 109, at s602).
#  No 162: cipher ZbPop 14 s177-179 (inventory gives 177-178; next header, No 163?, at 180-181; s179 closed as well to be safe); clear copy ZbPop 373 s153-158 (annexe to No 162 listed at s155; next header, No 163, at s159).
#  No 185: cipher ZbPop 14 s221-222; clear copy ZbPop 373 s254-256 (next header, No 186, at s257).
# Rule: these pages are not fetched at full size, not cropped, not transcribed and not used for training by anyone until key v6.2 is frozen and stamped. The neighbours
#  107, 109, 161, 163, 184, 186 should also stay out of the v6.2 training pairs (same adjacency rule, applied forward); the training pairs asked for are 1790-91 despatches outside both held-out sets.
# None of these pages is on disk at full size (raw/max14, raw/max372, raw/max373 listed by file name at the draw: none of the scans above is there). Thumbnails of them are in raw/mid14,
#  raw/mid372, raw/mid373 from the inventory; the drawing agent has not opened those folders.
#
# LIMITS AND DISCLOSURES
#  - Header readings are from thumbnails by one AI reader. Each pair (same number and date on both sides) must be confirmed from the two headers at full size AFTER the v6.2 freeze and before decoding.
#    A pair that fails is reported as failed, not replaced silently. Replacement rule: the next candidate from a second draw on the same 70 with random.seed(8), taking the first No not already drawn.
#  - No 162: the cipher header was read as "11? Jan 1791" and the clear copy as 15 Jan 1791. Cipher and clear headers have differed in the date before (No 201 Juin/Juillet, No 202 2/5 Aout), so this
#    may be nothing, or the pairing may be wrong: it is the pair most likely to fail the header check. No 162 is also the despatch before No 163, which the first rule kept out as the boundary of a
#    barred range (barred scans start at s182; No 162's pages end at s179 at the latest).
#  - As in HELDOUT_v6.md: the inventory header strips showed the top 8-12% of every thumbnail, so the first one or two lines of continuation pages (372 s597-601; 373 s154-158; 373 s255-256) were on
#    screen at thumbnail size for the earlier inventory agent, for all despatches alike. Scorer rule A12 (with and without those lines) should be applied to these pages in FREEZE_v6_2.
#  - The cipher start pages were seen by the earlier agents as 300 px thumbnails and header strips only (no group legible, by their log). The drawing agent has viewed no image at all in this run.
#  - Spread: No 108 is May 1790, Nos 162 and 185 are Jan and Apr 1791; the training pairs so far are Jul-Aug 1791. Hands change inside ZbPop 14, so the three should be reported separately.
#  - The seed (7) and the method were given by the main chat before the draw; the draw was run once for the record (and once more only to confirm the same output). No other seed was tried.
