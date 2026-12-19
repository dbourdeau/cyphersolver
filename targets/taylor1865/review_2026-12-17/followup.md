# Which parts of the readings can we reproduce?

17 December 2026. Known keys applied to historical Vigenère telegrams. We have seen the proposals, the prior transcriptions and the corrections. The new checks below are non-blind. Group and letter numbers within a group start at one. Absolute offsets into the cipher stream and key positions start at zero. Clear matter does not advance the key. No new reading grades are assigned.

See also [the five line readings](selected.txt) with [literal and adjusted results](selected.out), and the [Louisiana inventory matches](witnesses.md) for March 17 and April.

## 11 April, lower message to Maury

**The ciphertext supports Andrew Beling's RALLY TO THE FRONT even without choosing a corrected transcript.** This is a new check on [his key](../blind_2026-11-15/rally_key/README.md), using the [four first-choice strings](../blind_2026-11-15/rally_key/verification/agreement.txt) as they stand. The helpers still miss the November mark of 15/22. Keep that result. Here we ask a separate question. Among possible 15-letter keys obtained from two groups, which one reads the most *other* groups?

[Vol. 11, frame 0046, p. 88](https://catalog.archives.gov/medialive/54/1270/12127054/content/arcmedia/dc-metro/596501-confederate-record-books/chapter-02-volume-011/rg-109-chapter-2-volume-11-0046.jpg), lower left. Use the [22-group convention](../v11-0046b-maury_transcription.txt), joining the three line breaks as in November. [Test plan](pairs-plan.md), [code](pairs.py), [results](pairs.out). The plan was written after seeing the earlier work and checking lengths and word availability, before the new comparison. The code checks its digest.

Take every pair covering all 15 positions. There are five such pairs. Try all pairs of words of the right lengths, requiring at least ten occurrences in the 17 comparison texts and allowing only A, I, O for one-letter groups. Subtract each word from its ciphertext modulo 26. Retain every pair that agrees where their key positions overlap. No restriction on how the resulting key looks or what other words it ought to yield. Score one per other group that reads as a single dictionary word. THETRAINS earns zero. The same key has the same score from any pair that generates it, so count it once.

| First choices | Distinct keys | Best of 20 | Runner-up | Best of 100 shuffles |
|---|---:|---:|---:|---:|
| helper A | 244,332 | 10 | 8 | 7 |
| helper B | 244,332 | 11 | 9 | 6 |
| B1 | 244,343 | 14 | 10 | 7 |
| B2 | 244,332 | 12 | 9 | 7 |

Every winner in this restricted search is unique. [Removing the two-group restriction](key_check.md) produces competitors on the first-choice streams. The definite November E/F decisions restore a unique maximum for all four streams under both scores. The constructed control recovered HISTORYOFTHEWAR, 20 against 13. Shuffles keep group lengths and letter totals. All four readings concern the same page and the permutation sequence is reused, so these comparisons are highly dependent. The words include OCR errors. This is evidence about the key given the period, boundaries, vocabulary and transcription choices.

The winning pairs include 12 with 20 and 20 with 21 in every transcript. Group 12 with 20 alone gives 2,386 candidate keys. The subtraction can be checked by hand, with A = 0.

| Group | Offset | Cipher | Reading | Key fragment | First key position |
|---|---:|---|---|---|---:|
| 11 | 41 | KVRMIATYQ | THE TRAINS | RONTRALLY | 11 |
| 12 | 50 | WSILRIJ | DEPENDS | TOTHEFR | 5 |
| 20 | 86 | RRQBKIZYYE | ADDITIONAL | RONTRALLYT | 11 |
| 21 | 96 | HKHMSJ | TRAINS | OTHEFR | 6 |

### What if we withhold ADDITIONAL?

[Exploratory check](shorter.py) and [output](shorter.out). Every winning pair above involves group 20. Exclude it from both selection and scoring. Groups 12 and 21 overlap for **six positions**. Of 2,382 seven-letter words against 2,483 six-letter words, only DEPENDS and TRAINS agree in all six places. Groups 13 and 22 similarly give five possibilities over five positions. This leaves three positions to enumerate, for 5 × 26³ = 87,880 keys. No corrections are used.

* Scoring the other 16 groups with 11 and 20 both set aside gives ties and sometimes misses the proposed key.
* Allow group 11 to be one word or two, with every split eligible. Ten keys survive. Scoring the other 16 groups now gives a unique RALLYTOTHEFRONT for B1 and B2, predicting ADDITIONAL in both. The helpers each have a nine-way tie including this key.
* Without even scoring the 16, only one of the ten has a split that repeats **any** word from 12, 13, 21 or 22. It gives THE TRAINS in 11 and TRAINS in 21. The first two rows of the table now supply the whole key. This last constraint was suggested by the known text. The five input groups are identical across readers.

The [filed reading](../v11-0046b-maury_reading.md) makes good sense. Preserve HTTE → WIVL and PEFQV → CLOQK in a literal check with the maintainer's T and Q (one-based letters 20 and 77). WILL and CLOCK require J and C. At (1610,3290)–(1780,3420) a dark tail sits at the bottom right. Compare the small inner loops and returning tails of Q in QFBT, TYQ and RRQBKIZYYE. The target lacks their clear inner loop but has more closure than C in CELGWGN. The C in EMFCKYSB also comes close to closing. A blot or later stroke is possible. Neither this nor the M at the fold can be decided by recovering the key.

## 11 April, upper message to Maury

See [earlier sign comparisons](april.md) and [Peter Kovacs's proposal](../fr0046a_2026-12-06/README.md). The model here still starts at offset 14 under COME RETRIBUTION and omits one of 40 places, leaving 39 before BALES. Use one word per group. A disagreement means a ciphertext letter outside the union of earlier readings at that site. A combination within the union may itself be unattested in any single reading.

### Frequency comparison

[Plan](ranking-plan.md), [code](ranking.py) and [full results](ranking.out). Allow up to seven disagreements anywhere. Use log frequencies of consecutive words from BROUGHT through AND, with and without a correction for capitalization. The seven earlier volumes, ten additional volumes and all 17 together give six comparisons. At cost seven all six omit 6.2 and agree on **A CARLOAD OF PRIVATE FREIGHT FOR** and **GOODMAN**. None recovers the entire proposal as its first choice. The old set gives OUT and UH, the new and pooled sets OFT and AT. The artificial control OUT A COMPANY OF MOUNTED RANGERS FOR MY COMMAND wins all six. An initial control check requiring only one feasible answer failed before the real comparison. Other possible divisions include OUT AV OMPANY. The reported check requires the intended control to rank first.

A score can reflect bad OCR or a different use of a name. Examples include “for UH to leave” in I/52/2, “brought oft” in I/40/1 and “at Goodman” in I/39/2. None of the 7,787,925 pooled tokens supplies an adjacent MR GOODMAN. AT gives NV under the key, changing both signs. OFT gives BHH, breaking the proposed W correspondence. See [input list](ranking.sha256). Two requested volumes, I/40/2 and I/46/3, were unavailable.

### Can the exceptional letters emerge without naming them?

[Repeat test](repeat.py) and [output](repeat.out). This was suggested by the earlier reading. Require just that each ciphertext letter supplied outside the union occur outside it at least twice. No prescribed positions, letters or pairings. For example, one extra W and one extra T fail this rule even if ordinary W and T occur elsewhere. Try every omission and every cost up to seven. Rank by the number of adjacent word pairs attested at least once. The code counts all paths, retaining the best histories by final word within each pattern of disagreements.

| Vocabulary | Paths at seven | Best adjacent pairs | Ties |
|---|---:|---:|---:|
| Previous seven | 8,099,124 | 8/10 | 3 |
| Separate ten | 13,037,911 | 9/10 | 2 |
| Pooled | 33,598,039 | 9/10 | 3 |

All maxima at seven end **PRIVATE FREIGHT FOR MR GOODMAN**. The two common winners omit 6.2 and begin OUT or OFF A CARLOAD OF. The third omits 7.5 and begins OFT TO POUNDS IF. At cost six the separate and pooled sets give a sole maximum OFT A CARLOAD OF PRIVATE FREIGHT FOR MR GOODMAN. Lower costs admit other titles. The unknown error count and the repeated-letter assumption matter.

The decisive comparison is therefore BWH (OUT), BHT (OFF) or BHH (OFT). See (1130,1045)–(1680,1200). The middle stroke has a tight high loop like 2.2, 10.1 and 11.2. The final one has a low open sweep, dark dot and second slant like the H forms in GHDXBHR at (2149,1524)–(2942,1640). The proposed T forms lack that second slant. OUT fits these shapes best. The support for MR from this test is stronger than a free choice among two-letter words. It still depends on the model and on interpreting the first sign of group 12 as Z.

The [National Archives M346 descriptive list](https://www.fold3.com/pdf/M346.pdf#page=25) places D. W. Goodman in Mobile for wharfage in 1862–64. This is consistent with the [earlier local lead](april.md). No initials occur in the proposed reading, and no connection with this shipment is established. The later clear question about Mr Fresenius refers to a different person.

## 17 March and 10 April, a shared key position

[Phase search](phase.py) and [results](phase.out). Compare the two passages at zero-based position 8 of COMERETRIBUTION, the **first I**. Temporarily use the *next* key letter from there and return to the normal count by reusing the last key letter. This explains two different failures without changing a sign inside either group.

| Date and offset | Ink | Ordinary key | Direct | Trial key | Trial | Next group on ordinary count |
|---|---|---|---|---|---|---|
| 17 March, 65 | WXCNB | ETRIB | SELFA | ETRBB | SELMA | GHVHTQ → MONTGO |
| 10 April, 19 | JXHIFM | RETRIB | STORXL | RETRBU | STORES | ZKWA → FROM |

That is a one-place advance at 68 in March and at 23–24 in April. The next group fails under a continuing advance, giving NZHURC or GCIN. Search all 14 nonzero shifts on every nonempty contiguous stretch, plus the ordinary reading. In 211 and 295 trials respectively, the only matches to the 85,862 word types are SELMA and STORES, each by only one shift and stretch. The earlier JXHIFN yields none. These are tests of particular known problems. Other short groups often generate many spurious words.

Of 2,370 aligned letter pairs from 22 messages in the comparison, 156 fall at position 8. The implied key has I in 145, B in just these two and other values in nine. The second TROOPS at 38 and BE at 53 in April use normal I. Three unequal-length rows were excluded. Inputs mix earlier and reconciled readings, including the older JMNH comparison. A phase shift here is an economical description. The statistics cannot assign a cause. In particular a single erroneous sign can mimic a temporary shift.

### 17 March, Surget to Taylor at Selma

[Vol. 196 frame 0071, p. 136](https://catalog.archives.gov/medialive/22/4850/45485022/content/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-196/chapter-2-volume-196-0071.jpg). Compare [T06](../blind_2026-11-15/reading_tables.md) with [Dudout's sheet B](../dudout/sign_check_2411/sheet-B-results.tsv), especially q13, which confirms N where a straight re-encryption of SELMA calls for U. Use A2's IHGCQW and the F and M readings in q04–06, q08, q10, q14 and q17.

> ENEMY WILL NOT ATTACK MOBILE DIRECTLY BUT COMPEL EVACUATION BY OCCUPATION OF [?SELMA] and MONTGOM[E]RY.

At offset 70, GHVHTQ A[Q]VP would give MONTGOMERY. The final three visible signs AVP correspond to offsets 76, 78 and 79. This is the [previous single-omission result](README.md#march). Together with the local shift for SELMA, this accounts for all 79 selected signs. The 80th position is inferred. No positive evidence of a written Q. See the [full message](../v196-0071-surget_reading.md).

### 10 April, Surget to Taylor quoting Maury

[Vol. 11 frame 0044, p. 84](https://catalog.archives.gov/medialive/54/1270/12127054/content/arcmedia/dc-metro/596501-confederate-record-books/chapter-02-volume-011/rg-109-chapter-2-volume-11-0044.jpg). Both readers of [T07](../blind_2026-11-15/reading_tables.md) give JXHIFM. Take B1's alternative F in UGFQ, B1's AHBTSE and B2's QLWM. At the end I favor HBIMDNBWB over HBLMDNBWB on the shape comparison below. The proposed [Johansson ledger](sources.md#community-inputs) also uses I here.

> Can you give me any information which may guide me in SENDING [advance 3] TROOPS AND [?STORES] FROM HERE.
>
> I think your views are that TROOPS AND STORES MUST BE MOVED IN THIS DIRECTION.

The first seven letters USZHZRZ read SENDING at zero. NKW CCU read TRO OPS at 10. The three-place difference is modulo 15. No corresponding written group was established, and there is no basis for filling it with OUT, OFF or THE. At 42 AHBTSE gives STORES normally. Compare the [separate telegram to Maury](../v11-0044b_reading.md) and OR I/49/2 p. 1223. In the selected reading a continuous count gives 15/71, advancing three after SENDING gives 69/71, and making the additional temporary shift above gives 71/71. These are conditional letter comparisons with the proposal, with no credit for hypothetical missing characters. The key advance is unexplained.

### 10 April, Surget to Maury

[Vol. 11 frame 0045, p. 86](https://catalog.archives.gov/medialive/54/1270/12127054/content/arcmedia/dc-metro/596501-confederate-record-books/chapter-02-volume-011/rg-109-chapter-2-volume-11-0045.jpg), third message. The [integrated transcript](../v11-0045b_transcription.txt) has JMNH. Both [T09 readers](../blind_2026-11-15/reading_tables.md) actually have JMMH. This corrects my earlier attribution. The two middle letters each show the short extra downstroke on the right, like M in MRU. Compare the N and M in NIOMR on p. 84. The first sign has a rounded J foot. Johansson gives IMMH, which supplies the sense. THIBJIG in that ledger also matches the shape choice below.

    VFASGW LYWVFW VCG DS EIEX MF LFGH XCYKG MRU THIBJIG WT GJS EX FVWJ JMMH
    TROOPS SHOULD NOT BE SENT TO DEMO POLIS AND PORTION OF THE ST ORDS BLSO

> I know no reason why TROOPS SHOULD NOT BE SENT TO DEMOPOLIS AND PORTION OF THE [?STORES] [?ALSO]. Expect to hear from Genl Taylor on the subject soon.

At ordinary phase zero, 55/57 letters agree, or 11/13 whole words on the chosen readings. To get the proposed ending, W at offset 51 would have to be X and J at 53 would have to be I. Keep the visible W and J. The two changes are one alphabet place in opposite directions. The [earlier three-difference test](README.md#april) concerns the integrated JMNH.

### What do the feet of the letters show?

[Measurement script and manual positions](april_forms.py), [results and letter counts](april_forms.out). Check the upright hand on 0044 and 0045 only. The raised right stroke over the baseline distinguishes many Ls from Is, and Es from Fs. Count pixels in a 20 × 9 box above the right foot more than 20 levels darker in all channels than the local median, allowing shifts of the box by up to two pixels in both directions. The reference points were placed by eye, with the proposals visible. The controls are selected examples, some based on the accepted sense.

| Comparison | Sites | Count at selected point | Range with shifts |
|---|---:|---:|---:|
| I | 11 | 0–1 | 0–4 |
| L | 5 | 38–82 | 22–85 |
| Third sign of HBL… | 1 | 0 | 0–3 |
| Sixth sign of THIBJLG | 1 | 0 | 0–11 |
| F | 4 | 0–12 | 0–16 |
| E | 3 | 63–108 | 41–113 |
| UGFQ, VFASGW, LYWVFW disputed sites | 3 | 0 | 0–3 |

I favor I at both disputed I/L sites despite the November Ls. There is also support for F in all three E/F cases, F at the line start in FVWJ, and E twice in EIEX. These guided comparisons do not substitute for an independent reader.

## 18 January, Taylor to Davis

[Vol. 10 frame 0056, p. 107](https://catalog.archives.gov/medialive/12/8782/16878212/content/arcmedia/dc-metro/596501-confederate-record-books/chapter-02-volume-010/chapter-2-volume-10-0056.jpg). [Line transcript and marked words](january.txt), [code](january.py), [results](january.out), [earlier full reading](../v10-0056_reading.md). The earlier comparison was 239/259. The [Davis Papers p. 339](https://books.google.com/books?id=BXCeAgAAQBAJ&pg=PA339) cited in the [prior review](../NOTES.md) edits this witness. It cannot serve as an independent clear copy.

CGEJXI, B1's first group, gives ASSUME with COMPLETE VICTORY at zero. Starting the whole sequence at one would give OUPYTP. Both readers start the next group SHUCGR. At phase 7 this gives OMMAND. I cannot establish a visible V before the S. Test every placement of one vacant position against the 259-position proposed re-encryption. Offset 6, just at the line change, is the unique best even with B1's unadjusted E/F readings. V is supplied by the proposed C of COMMAND only.

For all 22 E/F sites in the proposal, measure a 15 × 7 box near the foot of the letter. At the selected coordinates the six predicted Es have 50–75 dark pixels and the sixteen Fs have 0–2. With ±2 pixels the ranges remain separated (minimum E 24, maximum F 15). At ±3 they overlap, particularly around 62, 109 and 238. The positions and threshold are informed by the expected answers. Applying these choices to B1 gives **256/258** written signs. The two remaining differences are G for C at 79 and 178.

* At 178 I favor C. Compare the open returns inside KCKCCGPO with the following barred G. This yields CAROLINA. B1 and B2 both give G at 178.
* At 79 FSEXGI clearly gives DESIVE. DESIRE needs FSEXCI. Retain G. At 236 the first M of MFFM has a short third leg like those in GPWMSMM and FMNA. The adjoining Fs include the uncertain 237.

The selected stream thus gives **257/258 visible letters** against the proposal, plus one unrepresented key position. Joining the pieces of COUNTRY and TROOPS gives 46/48 exact words conditional on the selections. The conservative transcript marks COMMAND, UNFORTUNATE, DESIRE, CAROLINA and TROOPS, leaving 43/48 unmarked. These figures describe different levels of evidence. Neither changes the catalogue share.

For the verification commands and source filenames see [sources](sources.md#additional-checks).

## The two Adams telegrams

[Line readings](selected.txt), [script](selected.py), [straight and adjusted outputs](selected.out). The line numbers follow [A1](../blind_2026-11-15/transcriptions/readerA1_transcription.tsv) and [B1](../blind_2026-11-15/transcriptions/readerB1_transcription.tsv). Question marks flag local doubts. The asterisk leaves a sign in the transcript but sets it aside in the trial. The two continuous decryptions in the output show what happens with all signs and after any exclusion. The group table gives the actual key letters used after the adjustments. Marked words describe a conservative working reading. Downstream counts depend on the stated alignments.

| Telegram | Marks counted in initial string | Selected positions matching the proposal | Unmarked words in selected.txt |
|---|---:|---:|---:|
| T01, 8 March | 165 | 162/164 | 26/32 |
| T02, 9 March | 140 | 138/139 | 25/27 |
| T06, 17 March | 79 | 79/79 | 12/14 |
| T07, 10 April to Taylor | 71 | 71/71 | 13/15 |
| T09, 10 April to Maury | 57 | 55/57 | 10/13 |

T06 has one unrepresented position in MONTGOMERY. T07 has an unexplained advance after SENDING which the count cannot measure. T09 leaves PORTION marked given both readers' L. T02 and T06 have two marked words each, the numerical limit under the project's short-text rule. Transcription review is still needed. No change to the profile's reading measures. T02's old 124/135 excluded the unequal-length ROAD group and used the November signs and IN. Here we include the four counted signs of ROAD, take PH for ON and use the later readings.

### 9 March, vol. 196 p. 107

[Frame 0056](https://catalog.archives.gov/medialive/22/4850/45485022/content/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-196/chapter-2-volume-196-0056.jpg). Start with A1's T02 including the offered alternatives V in MOABVSF and BVU. Compare [sheet C](../dudout/sign_check_2411/sheet-C-results.tsv) q01–03, q09 and q11. The short second stroke at the head of line 11 has a blunt stop, unlike the descending Y in OYXL at the other end of that line. [Test of 29 E/F and I/L sites](adams.py), [output](adams.out). Use the same foot measurement as on 10 April for every such sign in the trial. Positions chosen with proposed reading visible.

* At (4350,1310)–(5620,1410) the first two Es have ink at their lower right. The fifth letter has a straight baseline without that mark. Its box count is zero, at most two when shifted. Compare F in ZFUFLR. Read HD EEWIFZUUMQCA → TR ANSPORTATION at offsets 46 and 48. A1 has the short right leg in the ninth sign, M. A2 gives N.
* At (5640,2285)–(5730,2365) the right stroke of the middle sign is detached. A1 calls attention to it as a dot. It is a diagonal in the enlargement. Count 63, range 48–65. Compare L in LBCPM, ZFUFLR and OYXL with nominal counts 40, 59 and 43. All nine selected Is score 0–29. The highest, GTIA, is near A's initial loop. The heavy F in FWPVNS scores 66, exceeding several Es. This is not a general threshold classifier. I read YLV at 125 → USE.
* OEIV gives CARR at 107. The last sign has a single valley at (6000,2150)–(6110,2220). Compare W at 50 in TRANSPORTATION. Both would encode S under E. The V stays. The first CARS in GTIA is exact. See [the full message](../v196-0056-dw_reading.md) with the change to ON discussed [earlier](README.md#march).
* Try every starting phase and every single sign exclusion against these 27 words. Only positions 41 and 42, the adjacent Rs, attain one difference in 2,100 trials. Excluding either yields the same string. The [contrast evidence](faint.out) favors setting aside the latter.

### 8 March, vol. 196 p. 101

[Frame 0053](https://catalog.archives.gov/medialive/22/4850/45485022/content/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-196/chapter-2-volume-196-0053.jpg). Take A1 with C in EPQIMC, E in GKMEY and A2's E in the long group. Retain K in the document and leave it out of the running count in the trial. For the 15-letter cycle beginning at 135 the implied key for BUS GA EACH ENGINE is **COMPLPLETEVICTO**. The ordinary PL for GA occurs twice, and the final RY is unused. The following cycle begins back at C. This places the phase anomaly inside a single cycle. Compare [the detailed tests](README.md#march) and the [full message](../v196-0053-dw_reading.md).

Both occurrences of ENEMY have internal checks on the conflicting letters. In the first, the pencil word is clear but both November readers have G in the second position. The ink looks reinforced, with a lower inner bar. QGPQR gives EREMY. N under P gives C in AC → ON at 63. In the second, GBOBJ gives ENCMY. E under M gives Q at 2 in the first ENEMY. The image at (6030,4360)–(6630,4490) shows a plain oval O in GBOBJ. The earlier ink Q has a long tail. Keep both disagreements visible. The pencil indication does support the sense of the opening independently of choosing C over G.
