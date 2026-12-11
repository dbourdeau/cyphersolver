# HELDOUT_v6_4: held-out despatches for the key v6.4 test. Drawn BEFORE key v6.4 was built and before any reading review list was opened by the building agent.
# Drawn 2026-12-03T12:17:32Z. Python 3.13.18, random.seed(20261204); random.sample(sorted candidates, 2). Written by an AI agent; not checked by a person. PRIVATE: nothing sent, posted or filed.
# Inputs (text only): READING_TARGETS.tsv md5 003b3dc0abb9bb9143b0a7e5e31cea47; PARALLEL_TEXTS.tsv md5 3a0bb74d4ef56a4f6395513d8a37bfb9; script scripts/draw_v6_4.py md5 dc2012e1f5f237bc197c0da3813f8d61.
#
# THE DRAW (draw order 309, 70)
no	date	cipher	clear_copy	basis
70	16 Jan 1790	ZbPop 14 s11-12 (end of the despatch on s13 left page, per the P71 handover)	ZbPop 372 s332-334 [F], recd 22 Jan 1790	thumbnail header strips only, both sides; PARALLEL_TEXTS names cipher scan 11
309	23 Feb 1793	ZbPop 21, scans not recorded (beside the clear sheet)	ZbPop 21 s30 (loose clear sheet)	preview size only (520 px, prior-art agent; szachno_check/final/FINAL_GAPS.md via HELDOUT_1793.md)
#
# CANDIDATE RULE (set by the main chat before the draw; the choices marked * are the drawing agent's readings of it, made before the draw was run)
#  A candidate is a despatch row of READING_TARGETS.tsv that has BOTH a located cipher and a clear copy (clear_copy starts "yes": fair copy F or loose clear sheet; O/A-only rows are not clear copies), and is
#  (1) not in a barred range (rows marked barred: 90, 99, 132; the other barred Nos have no located cipher);
#  (2) not used in any key: 13 P folders (66, 83, 96, 111, 121, 131, 151, 160, 180, 188, 214, 224, 236), own pairs 199, 200, 201, 202, 207 (key_v6_2_inputs.txt), 108, 162, 185, 302, 303 (in v6.3), 301 (goes into v6.4);
#  (3) not used in any test: 119, 176, 205, 108, 162, 185, 302, 303, 301;
#  (4) not a training pair's neighbour (No - 1, No + 1).
#  * Reading-batch despatches (248, 249 annexe, 258-275, 279, 280, 282, 284-286, 288-294, 296, 297, 298, 300; from the file names of zab_reading_b1/b2/b3a/b3b) count as training for (2) and (4), because
#    their review lists feed key v6.4. This takes out 247 and 257. No reading-batch despatch has a clear copy row, so none was a candidate anyway.
#  * Neighbours of the three spent tests that never went into a key (119, 176, 205) are NOT excluded, as the rule names training pairs only: 118, 175, 177 are candidates (206 and 120 fall out as neighbours of 207 and 121).
#  * Partly opened despatches are left out: No 71 (P71: both headers and the first line of the clear copy read at full size, pages on disk) and No 208 (fetched for training, then dropped, pages on disk; also next to 207).
#  * Nos 307, 309, 312 are kept although their cipher scans are "not recorded (beside the clear sheet)": Nos 302 and 303 were drawn and found on the same basis.
#  * No doubt filter: rows whose header number or date is doubtful on the thumbnail stay in (the header check and the replacement rule deal with them).
#  PARALLEL_TEXTS.tsv is used as a cross-check only (does an F row exist for the No, does it name a cipher scan); it does not add or remove a candidate.
#
# REPLACEMENT RULE: both headers of each pair (same number and date on the cipher and on the clear copy) are checked at full size AFTER FREEZE_v6_4 and before any decoding. A pair whose headers fail is
#  reported as failed and replaced by the next draw from random.seed(9): order = random.sample(sorted candidates, 64); the first No in that order not already drawn. The order begins 254, 211, 155, 123, 89, 106.
#
# PAGES NOW CLOSED (not fetched at full size, not cropped, not transcribed, not used for training by anyone until key v6.4 is frozen)
#  No 70: cipher ZbPop 14 s11, s12 and the left page of s13; clear copy ZbPop 372 s332-334 (next header, No 71, at s335).
#  No 309: clear sheet ZbPop 21 s30 and the cipher beside it: everything in ZbPop 21 from the header of No 308 to the header of No 310 (scans not recorded here; s25-s38 lie between the clear sheets of 307 and 312 and are all closed until the headers are found).
#  Neighbours 69, 71, 308, 310 stay out of any further training (adjacency rule applied forward).
#
# LIMITS AND DISCLOSURES
#  - The drawing agent opened no image and no text of any candidate. Before the draw it read: READING_TARGETS.tsv, PARALLEL_TEXTS.tsv, the earlier HELDOUT files, RESERVED_HELDOUT.md, GLOSSED_PAGES.tsv,
#    key_v6_2_inputs.txt, key_v6_3_inputs.tsv, grep lines of RUN_LOG.md, the P71 HANDOVER and NOTES, and FILE NAMES ONLY of the zab_read*, zab_decode* and zab_reading* folders. No SUMMARY.md, gap table or reading was opened before the draw.
#  - No 70, glimpse: ZbPop 14 s13 (whose left page ends No 70) was fetched at full size for P71 and is on disk in zablocki_pairs/P71/img; the P71 agent's handover says it cropped the No 71 header on the right page and saw the
#    spread on a thumbnail-size overview, bodies not read. P66's notes (same hand, three weeks earlier) are in the key. The inventory header strips showed the top lines of the clear continuation pages 372 s333-334 at thumbnail size (rule A12).
#  - No 70 is Jan 1790, the earliest hand; No 309 is Feb 1793, the 1793 hand tested by Nos 302/303 (both now in the key). Report the two separately, never pooled.
#  - No 309's pairing rests on a 520 px preview by the prior-art agent. It is the pair more likely to need the header check to find its cipher scans; if no cipher for No 309 can be found, that is a failed pair (replacement rule).
#  - The seed and the method were given by the main chat before the draw. The script was run twice (same output); no other seed was tried and the candidate rule was fixed in the script before its first run.
#
# CODE (scripts/draw_v6_4.py, run as: python3 -I scripts/draw_v6_4.py READING_TARGETS.tsv PARALLEL_TEXTS.tsv)
    # Held-out draw for the key v6.4 test. Reads READING_TARGETS.tsv and PARALLEL_TEXTS.tsv (text only); opens no image and no despatch text.
    # Run: python3 -I scripts/draw_v6_4.py READING_TARGETS.tsv PARALLEL_TEXTS.tsv
    import random, sys, re
    rt = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if not l.startswith('#')]
    H = rt[0]; rt = [r + [''] * (len(H) - len(r)) for r in rt[1:]]
    pt = {}
    for l in open(sys.argv[2]):
        if l.startswith('#'): continue
        r = l.rstrip('\n').split('\t')
        if len(r) > 7 and r[2].isdigit(): pt.setdefault(int(r[2]), []).append(r)
    PFOLD = {66, 83, 96, 111, 121, 131, 151, 160, 180, 188, 214, 224, 236}     # the 13 P folders in the key
    OWN = {199, 200, 201, 202, 207}                                            # own pairs of v6-v6.2 (key_v6_2_inputs.txt, align_v6_2_base, v62parts)
    SPENT = {108, 162, 185, 302, 303}                                          # held-out sets 2 and 3, in key v6.3
    NEW = {301}                                                                # held-out for v6.3, goes into v6.4
    TRAIN = PFOLD | OWN | SPENT | NEW
    TESTS = {119, 176, 205, 108, 162, 185, 302, 303, 301}
    READ = {248, 249} | set(range(258, 276)) | {279, 280, 282, 284, 285, 286, 288, 289, 290, 291, 292, 293, 294, 296, 297, 298, 300}  # reading batches b1-b3 (file names): their review lists feed v6.4
    OPENED = {71: 'P71: both headers and the first clear line read at full size, pages on disk', 208: 'fetched for training then dropped, pages on disk'}
    NEIGH = {n + d for n in TRAIN | READ for d in (-1, 1)} - TRAIN - READ
    cand, out = [], []
    for r in rt:
        if not r[0].isdigit(): continue
        n = int(r[0])
        if not r[5].startswith('yes'): continue                 # a clear copy (fair copy F or loose clear sheet), not O/A only
        if 'not located' in r[3]: out.append((n, 'no cipher located')); continue
        if 'barred' in r[10] or 'barred' in r[11]: out.append((n, 'barred range')); continue
        if n in TESTS and n in TRAIN: out.append((n, 'test, now training')); continue
        if n in TESTS: out.append((n, 'test, spent')); continue
        if n in TRAIN: out.append((n, 'training')); continue
        if n in READ: out.append((n, 'read in a reading batch')); continue
        if n in OPENED: out.append((n, 'partly opened: ' + OPENED[n])); continue
        if n in NEIGH: out.append((n, 'neighbour (+-1) of training or reading-batch No ' + '/'.join(str(m) for m in (n - 1, n + 1) if m in TRAIN | READ))); continue
        cand.append(n)
        p = pt.get(n, [])
        pf = [x for x in p if x[5] == 'F']
        print('CAND\t%d\t%s\tcipher %s %s\tclear %s\tPARALLEL_TEXTS: %s\t%s' % (n, r[1], r[2], r[3], r[6],
              ('F row %s s%s, cipher scan %s' % (pf[0][0], pf[0][1], pf[0][7] or 'not named')) if pf else 'no F row (pair from READING_TARGETS only)',
              'doubt: ' + r[13] if '?' in r[1] + r[13] else ''))
    cand = sorted(set(cand))
    for n, why in sorted(out): print('OUT\t%d\t%s' % (n, why))
    import collections
    print('excluded by reason:', dict(collections.Counter(re.sub(r' No .*|: .*', '', w) for _, w in out)), 'total', len(out))
    print('candidates:', len(cand), ' '.join(map(str, cand)))
    random.seed(20261204)
    pick = random.sample(cand, 2)
    print('draw (seed 20261204):', pick)
    random.seed(9)
    order = random.sample(cand, len(cand))
    print('replacement order (seed 9, random.sample of all candidates; first No not already drawn is taken):', [n for n in order if n not in pick][:6])
#
# OUTPUT (run twice, same output both times)
    CAND	69	12? Jan 1790	cipher ZbPop 14 s9-10	clear ZbPop 372 s326-331 [F]	PARALLEL_TEXTS: F row 372 s326, cipher scan 9	doubt: cipher header reads "69?" | cipher strip note: number/date faint | last cipher scan inferred from the next header
    CAND	70	16 Jan 1790	cipher ZbPop 14 s11-12	clear ZbPop 372 s332-334 [F]	PARALLEL_TEXTS: F row 372 s332, cipher scan 11	
    CAND	72	22 Jan 1790	cipher ZbPop 14 s17-18	clear ZbPop 372 s340-347 [F]	PARALLEL_TEXTS: F row 372 s340, cipher scan 17	
    CAND	73	26 Jan 1790	cipher ZbPop 14 s19-20	clear ZbPop 372 s348-356 [F]	PARALLEL_TEXTS: F row 372 s348, cipher scan 19	
    CAND	81	23 Feb 1790	cipher ZbPop 14 s37-38	clear ZbPop 372 s395-403 [F]	PARALLEL_TEXTS: F row 372 s395, cipher scan 37	
    CAND	85	9 Mar 1790	cipher ZbPop 14 s45-48	clear ZbPop 372 s429-435 [F]	PARALLEL_TEXTS: F row 372 s429, cipher scan 45	
    CAND	86	13 Mar 1790	cipher ZbPop 14 s49-50	clear ZbPop 372 s436-438 [F]	PARALLEL_TEXTS: no F row (pair from READING_TARGETS only)	doubt: clear header number or date doubtful: 86? 1790-03-13 | last cipher scan inferred from the next header
    CAND	88	20 Mar 1790	cipher ZbPop 14 s53-54	clear ZbPop 372 s454-455 [F]	PARALLEL_TEXTS: F row 372 s454, cipher scan 53	
    CAND	89	23 Mar 1790	cipher ZbPop 14 s55-56	clear ZbPop 372 s456-469 [F]	PARALLEL_TEXTS: F row 372 s456, cipher scan 55	
    CAND	98	24 Apr 1790	cipher ZbPop 14 s75-78	clear ZbPop 372 s547-551 [F]	PARALLEL_TEXTS: F row 372 s547, cipher scan 75	
    CAND	105	18 May 1790	cipher ZbPop 14 s93-94	clear ZbPop 372 s584-586 [F]	PARALLEL_TEXTS: F row 372 s584, cipher scan 93	
    CAND	106	22 May 1790	cipher ZbPop 14 s95-96	clear ZbPop 372 s587-592 [F]	PARALLEL_TEXTS: F row 372 s587, cipher scan 95	
    CAND	113	15 Jun 1790	cipher ZbPop 14 s107	clear ZbPop 372 s619-620 [F]	PARALLEL_TEXTS: F row 372 s619, cipher scan not named	doubt: pair joined here by despatch number; the clear inventory did not name a cipher scan | clear header number or date doubtful: 113 1790-06-15? | last cipher scan inferred from the next header
    CAND	114	22? Jun 1790	cipher ZbPop 14 s108-109	clear ZbPop 372 s621-632 [F]	PARALLEL_TEXTS: F row 372 s621, cipher scan 108	doubt: last cipher scan inferred from the next header
    CAND	115	26 Jun 1790	cipher ZbPop 14 s110-111	clear ZbPop 372 s633-634 [F]	PARALLEL_TEXTS: F row 372 s633, cipher scan 110	
    CAND	117	3 Jul 1790	cipher ZbPop 14 s112-113	clear ZbPop 372 s671-676 [F]	PARALLEL_TEXTS: F row 372 s671, cipher scan 112	
    CAND	118	6 Jul 1790	cipher ZbPop 14 s114-115	clear ZbPop 372 s677-693 [F]	PARALLEL_TEXTS: F row 372 s677, cipher scan 114	
    CAND	123	27 Jul 1790	cipher ZbPop 14 s122-123	clear ZbPop 372 s718-723 [F]	PARALLEL_TEXTS: F row 372 s718, cipher scan 122	doubt: cipher header number read "122?" on the strip; paired with No 123 by date (27 Jul) and by the clear inventory, which names cipher scan 122 | last cipher scan inferred from the next header
    CAND	125	3 Aug 1790	cipher ZbPop 14 s124-125	clear ZbPop 372 s734-735 [F]	PARALLEL_TEXTS: F row 372 s734, cipher scan 124	doubt: cipher header number read "123?" on the strip; paired with No 125 by date (3 Aug) and by the clear inventory, which names cipher scan 124 | last cipher scan inferred from the next header
    CAND	129	24 Aug 1790	cipher ZbPop 14 s126-127	clear ZbPop 372 s755-760 [F]	PARALLEL_TEXTS: F row 372 s755, cipher scan 126	
    CAND	148	23 Nov 1790	cipher ZbPop 14 s147-148	clear ZbPop 372 s866-867 [F]	PARALLEL_TEXTS: F row 372 s866, cipher scan 147	
    CAND	149	27 Nov 1790	cipher ZbPop 14 s149-150	clear ZbPop 372 s868-873 [F]	PARALLEL_TEXTS: F row 372 s868, cipher scan 149	
    CAND	153	11 Dec 1790	cipher ZbPop 14 s157-158	clear ZbPop 372 s890-892 [F]	PARALLEL_TEXTS: F row 372 s890, cipher scan 157	
    CAND	155	18 Dec 1790	cipher ZbPop 14 s159-161 (header strip gives 159-160)	clear ZbPop 372 s902-910 [F]	PARALLEL_TEXTS: no F row (pair from READING_TARGETS only)	doubt: cipher header reads "155?" | pair joined here by despatch number; the clear inventory did not name a cipher scan | clear header number or date doubtful: 155? 1790-12-18 | last cipher scan inferred from the next header
    CAND	156	21 Dec 1790	cipher ZbPop 14 s162-164	clear ZbPop 372 s899-901 [F] ; ZbPop 372 s911-913 [A]	PARALLEL_TEXTS: no F row (pair from READING_TARGETS only)	doubt: cipher strip note: clear opening | pair joined here by despatch number; the clear inventory did not name a cipher scan | clear header number or date doubtful: 156? 1790-12-21 | last cipher scan inferred from the next header
    CAND	157	25 Dec 1790	cipher ZbPop 14 s165-166	clear ZbPop 372 s914-921 [F]	PARALLEL_TEXTS: F row 372 s914, cipher scan 165	
    CAND	158	28 Dec 1790	cipher ZbPop 14 s167-168	clear ZbPop 372 s922 [F]	PARALLEL_TEXTS: F row 372 s922, cipher scan 167	
    CAND	171	15 Feb 1791	cipher ZbPop 14 s196-197	clear ZbPop 373 s197-199 [F]	PARALLEL_TEXTS: F row 373 s197, cipher scan 196	doubt: cipher header reads "171?" | last cipher scan inferred from the next header
    CAND	172	19 Feb 1791	cipher ZbPop 14 s198-199	clear ZbPop 373 s200-202 [F]	PARALLEL_TEXTS: F row 373 s200, cipher scan 198	doubt: cipher header reads "172?" | last cipher scan inferred from the next header
    CAND	175	1 Mar 1791	cipher ZbPop 14 s203-204	clear ZbPop 373 s210-212 [F]	PARALLEL_TEXTS: F row 373 s210, cipher scan 203	doubt: cipher header reads "175?" | last cipher scan inferred from the next header
    CAND	177	8 Mar 1791	cipher ZbPop 14 s207-208	clear ZbPop 373 s222-226 [F]	PARALLEL_TEXTS: F row 373 s222, cipher scan 207	doubt: cipher header reads "177?" | last cipher scan inferred from the next header
    CAND	178	12 Mar 1791	cipher ZbPop 14 s209-210	clear ZbPop 373 s227-229 [F]	PARALLEL_TEXTS: F row 373 s227, cipher scan 209	
    CAND	182	26 Mar 1791	cipher ZbPop 14 s215-216	clear ZbPop 373 s236-238 [F]	PARALLEL_TEXTS: F row 373 s236, cipher scan 215	
    CAND	183	29 Mar 1791	cipher ZbPop 14 s217-218	clear ZbPop 373 s239-246 [F]	PARALLEL_TEXTS: F row 373 s239, cipher scan 217	
    CAND	192	30 Apr 1791	cipher ZbPop 14 s230-231	clear ZbPop 373 s281-286 [F]	PARALLEL_TEXTS: F row 373 s281, cipher scan 230	doubt: cipher header reads "192?" | last cipher scan inferred from the next header
    CAND	196	1? May 1791	cipher ZbPop 14 s232-233	clear ZbPop 373 s302-309 [F]	PARALLEL_TEXTS: F row 373 s302, cipher scan 232	doubt: cipher header reads "196?" | last cipher scan inferred from the next header
    CAND	197	16 Jul 1791	cipher ZbPop 14 s234-235	clear ZbPop 373 s310-312 [F]	PARALLEL_TEXTS: F row 373 s310, cipher scan not named	
    CAND	209	3 Sep 1791	cipher ZbPop 14 s255-256	clear ZbPop 373 s368-376 [F]	PARALLEL_TEXTS: F row 373 s368, cipher scan not named	
    CAND	210	6 Sep 1791	cipher ZbPop 14 s257-258	clear ZbPop 373 s377-378 [F]	PARALLEL_TEXTS: F row 373 s377, cipher scan not named	
    CAND	211	10 Sep 1791	cipher ZbPop 14 s259-260	clear ZbPop 373 s379-383 [F]	PARALLEL_TEXTS: F row 373 s379, cipher scan not named	
    CAND	216	27 Sep 1791	cipher ZbPop 14 s267-270	clear ZbPop 373 s409-411 [F]	PARALLEL_TEXTS: F row 373 s409, cipher scan 267	
    CAND	217	1 Oct 1791	cipher ZbPop 14 s271-272	clear ZbPop 373 s412-413 [F] ; ZbPop 373 s414-423 [O]	PARALLEL_TEXTS: F row 373 s412, cipher scan not named	
    CAND	218	4 Oct 1791	cipher ZbPop 14 s273-274	clear ZbPop 373 s424-427 [F]	PARALLEL_TEXTS: F row 373 s424, cipher scan not named	
    CAND	220	11 Oct 1791	cipher ZbPop 14 s276-277	clear ZbPop 373 s433-434 [F]	PARALLEL_TEXTS: F row 373 s433, cipher scan 276	
    CAND	222	18 Oct 1791	cipher ZbPop 14 s278-279	clear ZbPop 373 s441-443 [F]	PARALLEL_TEXTS: F row 373 s441, cipher scan 278	
    CAND	227	12 Nov 1791	cipher ZbPop 14 s282-283	clear ZbPop 373 s464-467 [F]	PARALLEL_TEXTS: F row 373 s464, cipher scan not named	
    CAND	228	15 Nov 1791	cipher ZbPop 14 s284-285	clear ZbPop 373 s468-471 [F]	PARALLEL_TEXTS: F row 373 s468, cipher scan 284	
    CAND	230	22 Nov 1791	cipher ZbPop 14 s286-287	clear ZbPop 373 s474-479 [F]	PARALLEL_TEXTS: F row 373 s474, cipher scan not named	
    CAND	232	29 Nov 1791	cipher ZbPop 14 s288-289	clear ZbPop 373 s484-486 [F]	PARALLEL_TEXTS: F row 373 s484, cipher scan 288	
    CAND	234	6 Dec 1791	cipher ZbPop 14 s290-291	clear ZbPop 373 s497-498 [F]	PARALLEL_TEXTS: F row 373 s497, cipher scan 290	
    CAND	239	27? Dec 1791	cipher ZbPop 14 s299	clear ZbPop 373 s521-522 [F]	PARALLEL_TEXTS: F row 373 s521, cipher scan 299	doubt: last cipher scan inferred from the next header
    CAND	240	3 Jan 1792	cipher ZbPop 14 s300-301	clear ZbPop 373 s523-525 [F]	PARALLEL_TEXTS: F row 373 s523, cipher scan 300	
    CAND	241	7 Jan 1792	cipher ZbPop 14 s302-303	clear ZbPop 373 s526-528 [F]	PARALLEL_TEXTS: F row 373 s526, cipher scan not named	
    CAND	243	14 Jan 1792	cipher ZbPop 14 s304-305	clear ZbPop 373 s531-534 [F]	PARALLEL_TEXTS: F row 373 s531, cipher scan 304	
    CAND	244	17 Jan 1792	cipher ZbPop 14 s306-307	clear ZbPop 373 s535-538 [F]	PARALLEL_TEXTS: F row 373 s535, cipher scan not named	
    CAND	245	21 Jan 1792	cipher ZbPop 14 s308	clear ZbPop 373 s539-540 [F]	PARALLEL_TEXTS: F row 373 s539, cipher scan not named	
    CAND	246	25? Jan 1792	cipher ZbPop 14 s309-312	clear ZbPop 373 s541-545 [F]	PARALLEL_TEXTS: F row 373 s541, cipher scan not named	doubt: pair joined here by despatch number; the clear inventory did not name a cipher scan | last cipher scan inferred from the next header
    CAND	251	28 Feb 1792	cipher ZbPop 14 s320-321	clear ZbPop 373 s580-582 [F]	PARALLEL_TEXTS: F row 373 s580, cipher scan not named	doubt: cipher header reads "251?" | pair joined here by despatch number; the clear inventory did not name a cipher scan | last cipher scan inferred from the next header
    CAND	253	17 Mar 1792	cipher ZbPop 14 s324-325	clear ZbPop 373 s589-591 [F]	PARALLEL_TEXTS: F row 373 s589, cipher scan not named	
    CAND	254	24 Mar 1792	cipher ZbPop 14 s326-329	clear ZbPop 373 s592-593 [F]	PARALLEL_TEXTS: F row 373 s592, cipher scan not named	
    CAND	256	7 Apr 1792	cipher ZbPop 14 s330-331	clear ZbPop 373 s602-605 [F]	PARALLEL_TEXTS: F row 373 s602, cipher scan not named	
    CAND	307	5 Feb 1793	cipher ZbPop 21 not recorded (beside the clear sheet)	clear ZbPop 21 s24	PARALLEL_TEXTS: no F row (pair from READING_TARGETS only)	
    CAND	309	23 Feb 1793	cipher ZbPop 21 not recorded (beside the clear sheet)	clear ZbPop 21 s30	PARALLEL_TEXTS: no F row (pair from READING_TARGETS only)	
    CAND	312	5 Mar 1793	cipher ZbPop 21 not recorded (beside the clear sheet)	clear ZbPop 21 s39	PARALLEL_TEXTS: no F row (pair from READING_TARGETS only)	
    OUT	65	no cipher located
    OUT	66	training
    OUT	67	neighbour (+-1) of training or reading-batch No 66
    OUT	71	partly opened: P71: both headers and the first clear line read at full size, pages on disk
    OUT	80	no cipher located
    OUT	82	neighbour (+-1) of training or reading-batch No 83
    OUT	83	training
    OUT	84	neighbour (+-1) of training or reading-batch No 83
    OUT	90	barred range
    OUT	91	no cipher located
    OUT	92	no cipher located
    OUT	93	no cipher located
    OUT	94	no cipher located
    OUT	95	no cipher located
    OUT	96	training
    OUT	97	neighbour (+-1) of training or reading-batch No 96
    OUT	99	barred range
    OUT	100	no cipher located
    OUT	101	no cipher located
    OUT	102	no cipher located
    OUT	103	no cipher located
    OUT	104	no cipher located
    OUT	107	neighbour (+-1) of training or reading-batch No 108
    OUT	108	test, now training
    OUT	109	neighbour (+-1) of training or reading-batch No 108
    OUT	111	training
    OUT	112	neighbour (+-1) of training or reading-batch No 111
    OUT	119	test, spent
    OUT	120	neighbour (+-1) of training or reading-batch No 121
    OUT	121	training
    OUT	122	no cipher located
    OUT	130	neighbour (+-1) of training or reading-batch No 131
    OUT	131	training
    OUT	132	barred range
    OUT	133	no cipher located
    OUT	134	no cipher located
    OUT	137	no cipher located
    OUT	140	no cipher located
    OUT	143	no cipher located
    OUT	144	no cipher located
    OUT	150	neighbour (+-1) of training or reading-batch No 151
    OUT	151	training
    OUT	152	neighbour (+-1) of training or reading-batch No 151
    OUT	160	training
    OUT	161	neighbour (+-1) of training or reading-batch No 160/162
    OUT	162	test, now training
    OUT	163	neighbour (+-1) of training or reading-batch No 162
    OUT	164	no cipher located
    OUT	165	no cipher located
    OUT	166	no cipher located
    OUT	167	no cipher located
    OUT	170	no cipher located
    OUT	174	no cipher located
    OUT	176	test, spent
    OUT	180	training
    OUT	181	neighbour (+-1) of training or reading-batch No 180
    OUT	184	neighbour (+-1) of training or reading-batch No 185
    OUT	185	test, now training
    OUT	186	neighbour (+-1) of training or reading-batch No 185
    OUT	187	neighbour (+-1) of training or reading-batch No 188
    OUT	188	training
    OUT	189	neighbour (+-1) of training or reading-batch No 188
    OUT	198	neighbour (+-1) of training or reading-batch No 199
    OUT	199	training
    OUT	200	training
    OUT	201	training
    OUT	202	training
    OUT	205	test, spent
    OUT	206	neighbour (+-1) of training or reading-batch No 207
    OUT	207	training
    OUT	208	partly opened: fetched for training then dropped, pages on disk
    OUT	213	neighbour (+-1) of training or reading-batch No 214
    OUT	214	training
    OUT	215	neighbour (+-1) of training or reading-batch No 214
    OUT	224	training
    OUT	235	neighbour (+-1) of training or reading-batch No 236
    OUT	236	training
    OUT	237	neighbour (+-1) of training or reading-batch No 236
    OUT	247	neighbour (+-1) of training or reading-batch No 248
    OUT	255	no cipher located
    OUT	257	neighbour (+-1) of training or reading-batch No 258
    OUT	301	test, now training
    OUT	302	test, now training
    OUT	303	test, now training
    excluded by reason: {'no cipher located': 26, 'training': 18, 'neighbour (+-1) of training or reading-batch': 26, 'partly opened': 2, 'barred range': 3, 'test, now training': 6, 'test, spent': 3} total 84
    candidates: 64 69 70 72 73 81 85 86 88 89 98 105 106 113 114 115 117 118 123 125 129 148 149 153 155 156 157 158 171 172 175 177 178 182 183 192 196 197 209 210 211 216 217 218 220 222 227 228 230 232 234 239 240 241 243 244 245 246 251 253 254 256 307 309 312
    draw (seed 20261204): [309, 70]
    replacement order (seed 9, random.sample of all candidates; first No not already drawn is taken): [254, 211, 155, 123, 89, 106]
