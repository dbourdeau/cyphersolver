# HELDOUT_H1_H2: held-out sets for the key v7 test (H1) and, only if built, the key v8 test (H2). v1.0 4Dec2026
# Drawn 2026-12-03T21:56Z (4 Dec 2026 07:56 Brisbane), BEFORE any new pair was fetched, opened or transcribed, and before key v7 exists.
# Written by an AI agent; not checked by a person. PRIVATE: nothing sent, posted or filed.
# Python 3 random.seed(20261207) (draw), random.seed(20261208) (replacement order). Script scripts/draw_h1h2.py, frozen (md5 + date -u, one command)
# BEFORE its first run: DRAW_SCRIPT_FROZEN_BEFORE_RUN.txt. Run twice; outputs draw_run1.txt and draw_run2.txt are byte-identical (cmp).
# Inputs (text only): READING_TARGETS.tsv md5 003b3dc0abb9bb9143b0a7e5e31cea47; PARALLEL_TEXTS.tsv md5 3a0bb74d4ef56a4f6395513d8a37bfb9;
#   POOL_ALL.tsv (from scripts/pool.py) md5 b9501e2ff42731d255c9cf586d987c7d. Copies of the scripts and of POOL_ALL.tsv sit in this folder.
#
# THE DRAW
set	no	date	stratum	cipher (inventory)	clear copy (inventory)	basis and doubts
H1	240	3 Jan 1792	NEAR	ZbPop 14 s300-301	ZbPop 373 s523-525 [F]	thumbnail header strips; last cipher scan inferred from the next header
H1	241	7 Jan 1792	NEAR	ZbPop 14 s302-303	ZbPop 373 s526-528 [F]	thumbnail; pair joined by number (clear inventory names no cipher scan)
H1	312	5 Mar 1793	NEAR	ZbPop 21, scans not recorded (beside the clear sheet)	ZbPop 21 s39 (loose clear sheet)	520 px preview only (prior-art agent); cipher scans to be found from header strips
H1	123	27 Jul 1790	FAR	ZbPop 14 s122-123	ZbPop 372 s718-723 [F]	thumbnail; cipher number read "122?", paired by date and by the clear inventory
H1	178	12 Mar 1791	FAR	ZbPop 14 s209-210	ZbPop 373 s227-229 [F]	thumbnail
H1	183	29 Mar 1791	FAR	ZbPop 14 s217-218	ZbPop 373 s239-246 [F]	thumbnail
H2	239	27? Dec 1791	NEAR	ZbPop 14 s299	ZbPop 373 s521-522 [F]	thumbnail; date doubtful
H2	243	14 Jan 1792	NEAR	ZbPop 14 s304-305	ZbPop 373 s531-534 [F]	thumbnail
H2	246	25? Jan 1792	NEAR	ZbPop 14 s309-312	ZbPop 373 s541-545 [F]	thumbnail; date doubtful; pair joined by number
H2	113	15 Jun 1790	FAR	ZbPop 14 s107	ZbPop 372 s619-620 [F]	thumbnail; clear date doubtful; pair joined by number
H2	125	3 Aug 1790	FAR	ZbPop 14 s124-125	ZbPop 372 s734-735 [F]	thumbnail; cipher number read "123?", paired by date and by the clear inventory
H2	196	1? May 1791	FAR	ZbPop 14 s232-233	ZbPop 373 s302-309 [F]	thumbnail; cipher number read "196?"
# Spread: H1 = 1790 (1), 1791 (2), 1792 (2), 1793 (1). H2 = 1790 (2), 1791 (2, one of them Dec 1791), 1792 (2). No eligible 1789 pair exists (No 65 has no cipher, No 66 is training).
#
# CANDIDATE RULE (fixed in scripts/pool.py and scripts/draw_h1h2.py before the draw)
#  Candidate = READING_TARGETS row with a located cipher and a clear copy (fair copy F or loose clear sheet; CHECK rows with an O/A sheet only are not pairs), and
#  (1) not used for training (13 P folders 66 83 96 111 121 131 151 160 180 188 214 224 236; own pairs 199 200 201 202 207), testing (119 176 205 108 162 185 302 303 301 309 70) or reading (the 37 targets and the 249 annexe);
#  (2) not in a barred range (READING_TARGETS 'barred'), and not a number-neighbour (No +-1) of a barred despatch (73 81 89 98 105 148 163 171);
#  (3) not a neighbour kept out of training by an earlier rule (107 109 161 163 184 186 69 71 308 310 300, and the READING_TARGETS labels: 118 120 175 177 198 209 ...);
#  (4) not partly opened (71, 208);
#  (5) not a number-neighbour of any training, test-now-training or reading despatch (v6.4 rule (4)); Nos 70 and 309 are treated as training here, because they may go into key v7.
#  Result: 50 candidates (pool 69 incl. 19 usable for training only). Strata: NEAR = Nos 237-257 and 1793 (13 candidates: 239 240 241 243 244 245 246 251 253 254 256 307 312);
#  FAR = Nos <= 236 of 1790-1791 (37 candidates). Each set = 3 NEAR + 3 FAR (plan v0.2 REDTEAM, Phase 0d). H2 drawn from what H1 left, same RNG stream.
#
# NEIGHBOURS NOW BARRED FROM TRAINING (forward rule): 112 114 122 124 126 177 179 182 184 195 197 238 242 244 245 247 311 313
#  (of these, 112 114 182 197 244 245 247 were in the training pool and leave it; the rest have no usable pair or were already out).
#  Training pool after the draw: 69 - 12 drawn - 7 neighbours = 50 pairs (TRANCHES.tsv).
#
# REPLACEMENT RULE: before decoding, both headers of each pair (same number and date on cipher and clear copy) are checked at full size, header strips only, by a
#  key-naive agent. A pair whose headers fail, or whose cipher cannot be found (No 312: ZbPop 21 between the headers of Nos 311 and 313), is reported as FAILED, never
#  replaced silently. Replacement = first No in the fixed order of its own stratum (seed 20261208) that is not drawn, not in any training tranche already fetched,
#  and whose neighbours are in no fetched tranche:
#   NEAR order: 253 256 245 307 254 244 251
#   FAR order:  210 106 88 153 220 230 192 86 218 216 155 217 172 222 85 72 211 232 228 129 234 197 149 158 114 156 117 115 227 157 182
#  (A replacement's neighbours then leave training. 245, 244, 197, 114 and 182 are now neighbours of drawn despatches; they stay in the order but would be skipped if a neighbour was fetched.)
#
# PAGES NOW CLOSED (not fetched at full size, not cropped, not transcribed, not viewed beyond header strips, until the key they test is frozen and stamped and its
#  freeze hash is posted on #1023):
#  H1: ZbPop 14 s122-123, s209-210, s217-218, s300-303 (and the left page of the next scan where a despatch runs on); ZbPop 372 s718-723; ZbPop 373 s227-229, s239-246, s523-528;
#      ZbPop 21 s39 and the cipher of No 312 (everything between the headers of Nos 311 and 313).
#  H2: ZbPop 14 s107, s124-125, s232-233, s299, s304-305, s309-312; ZbPop 372 s619-620, s734-735; ZbPop 373 s302-309, s521-522, s531-534, s541-545.
#
# LIMITS AND DISCLOSURES
#  - The drawing agent opened no image and no despatch text of any candidate. It read READING_TARGETS.tsv, PARALLEL_TEXTS.tsv, the HELDOUT_* files, RESERVED_HELDOUT.md,
#    RUN_LOG.md, the plan v0.2 REDTEAM, and, for the miss table and the metric calibration, the ledgers and scorer inputs of the eight SPENT tests only.
#  - All pair data rest on thumbnail header strips (No 312 on a 520 px preview). The inventory's header strips showed the top lines of continuation pages at thumbnail
#    size for every despatch alike (rule A12 applies to each drawn despatch's clear continuation pages).
#  - ZbPop 14 thumbnails (raw/mid14) and ZbPop 372/373 thumbnails were made on 3 Dec by the inventory agents; whether any reading agent of the 37 targets viewed
#    ZbPop 14 s299-312 (just before No 248 at s315) at readable size was not checked here. Report it as unknown.
#  - Nos 240 and 241 (H1) are adjacent; Nos 123 (H1) and 125 (H2) are two apart. Each despatch is scored on its own, never pooled, so this does not join them.
#  - NEAR takes 6 of the 13 eligible pairs nearest the 37 targets; with their neighbours barred, the 1792 training tranche shrinks (see TRANCHES.tsv). This is the
#    trade-off the plan chose.
