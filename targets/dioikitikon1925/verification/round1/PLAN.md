# Frozen held-out test: the "Διοικητικόν 1925" key is the 1937 Interior dictionary's word order with page labels in falling runs

Written 12 Dec 2026 by an AI agent (Claude Opus 5.5) before any gloss or decipherment of a held-out page was read.

## Claim under test
The Greek Ministry of the Interior code used with the key "Διοικητικόν 1925" (Crete and Epirus telegrams, 1928-1929) is the
same dictionary as the 1937 printing of the Ελληνικόν Κρυπτογραφικόν Λεξικόν (Venizelos archive item 95422, printed pages
1-35 online), in an earlier edition: the same alphabetical word list, the same fixed order of row numbers on every page
(94..90, 69..60, 49..40, 19..10, 09..00, 99..95, 34..30, 29..20, 89..80, 59..50, 79..70, 39..35), slightly different page
breaks. A group is page label (2 digits) + row (2 digits), with an optional fifth digit for case. The key's page labels fall
by one per page in runs. Build anchors: codebook/anchors_build.tsv (from telegrams A, D page 1 and E only).

## Prediction rule (fixed now)
For a held-out group with first four digits PPRR (the fifth digit, if any, is ignored):
1. Page: if PP is 29-39, page = 40 - PP; if PP is 49-58, page = 70 - PP; if PP is 00-09, page = 31 - PP. Any other PP:
   no prediction. A page above 35 (not digitized): no prediction.
2. Position: i = index of row RR in the row order above (0-99). The predicted window is 1937 positions
   (page*100 + i - 14) to (page*100 + i + 8), that is 23 consecutive entries, running over onto the neighbouring page when
   it crosses a page edge (a window wholly or partly beyond page 35 is cut at the end of page 35).
3. Hit: the held-out gloss or decipherment word for that group is a form of a headword (or a listed sub-entry) whose
   1937 position lies inside the window. Words that are not in the dictionary at all (names, numbers spelt in figures)
   are counted as misses if they fall in the domain.

## Held-out set
Pages of cipher telegrams in this key that I had not opened at reading size before this freeze, located from 220-pixel
contact sheets of Benaki folders 173.105-173.106 only:
- H1: 173.104.24-2, page 2 of telegram D (Chania, 4 Jan 1929; page 1 was used for the build);
- H2: 173.106.03-1, -2, -3, telegram of 13 Dec 1929 (Venizelos item 23378).
Telegrams A, C, D page 1 and E are not held out (C's gloss list was seen during the work). Any further telegram found after
the freeze is reported separately and is not part of this test. The held-out pages are transcribed by the blind helper
agent into a groups-only file (heldout/groups.tsv) and a separate gloss file (heldout/glosses.tsv). I read only
groups.tsv before the freeze; the predicted windows for every group in the domain are listed below and are part of the
hashed file.

## Scoring and pass mark (fixed now)
- Scorable item: a held-out group in the domain whose gloss the blind helper rated medium or high confidence (low-confidence
  and illegible glosses are listed but not scored, because on the build pages several low-confidence glosses were wrong).
- Hit rate = hits / scorable items.
- Null: pair each scorable gloss with every other scorable item's window (all off-diagonal pairs) and take the hit rate.
- PASS if: at least 5 scorable items, hit rate at least 50%, and hit rate at least 5 times the null rate.
  Otherwise MISS. A miss does not rule out the dictionary family; it says this rule does not predict the held-out glosses.
- Also reported, not part of the pass mark: held-out groups that recur in the build telegrams, with the build word as the
  prediction, and how many of them the held-out gloss confirms.

## Predicted windows (filled in from heldout/groups.tsv before the freeze)

Held-out groups read from heldout/groups.tsv (carbon page H2 p.2 left out). Window positions are page.index in the 1937 book
(index 0-99 in the printed row order). Computed by heldout/predict.py from heldout/groups_for_predict.tsv.

```
page	line	token_index	token	dict_page	row_index	win_from(page.idx)	win_to(page.idx)
H1.2	1	1	38053	2	39	2.25	2.47
H1.2	1	4	0892	23	2	22.88	23.10
H1.2	2	8	00488	31	16	31.02	31.24
H1.2	2	10	51878	19	67	19.53	19.75
H2.1	2	8	0584	26	70	26.56	26.78
H2.1	3	10	5116	19	28	19.14	19.36
H2.1	4	16	3103	9	41	9.27	9.49
H2.1	4	20	5128	19	56	19.42	19.64
H2.1	5	23	0892	23	2	22.88	23.10
H2.3	1	53	3216	8	28	8.14	8.36
H2.3	1	56	32018	8	43	8.29	8.51
H2.3	2	61	0792	24	2	23.88	24.10
H2.3	2	62	39057	1	39	1.25	1.47
H2.3	3	63	07736	24	91	24.77	24.99
```

Recurring groups (reported, not scored for the pass mark): build code-book word predicted for the same base:

```
item.page	line	token_index	token	build code-book entries for the same base
H1.2	1	3	73549	7354=ζωηρο?σι? (alt ζωηρον) [probable, D p1 l2 #10]
H1.2	2	9	7354	7354=ζωηρο?σι? (alt ζωηρον) [probable, D p1 l2 #10]
H1.2	2	10	51878	51876=δημοσιας? (alt δημοσιων) [probable, D p1 l7 #40]
H2.1	1	2	7354	7354=ζωηρο?σι? (alt ζωηρον) [probable, D p1 l2 #10]
H2.1	5	21	7354	7354=ζωηρο?σι? (alt ζωηρον) [probable, D p1 l2 #10]
H2.3	1	55	91498	91498=οασιν? (alt βασιν) [probable, D p1 l9 #54]
H2.3	1	57	7354	7354=ζωηρο?σι? (alt ζωηρον) [probable, D p1 l2 #10]
H2.3	2	58	1197	1197=και [sure, C p3 l8 #138]
```

Input file hashes:
    b0e25f7357102e67861c18a95ef8eb99b6d747b2f4a7d1c40511dc96f983b76f  groups.tsv
    392cba71ca66b586be46e623ab590488f9f281baec92763d665268c567eef55e  groups_for_predict.tsv
    293f561b1c8dece2f0e9968a5a9ec5e3543216fe2d442d7692f065287322cccd  predict.py
    71e80248b49663e12aae17b4271b7c7ae387aabfc688af4d4fed86d857f6c7b5  ../codebook/anchors_build.tsv
    8d501390596061b9d56e443adf5e926fea0895bcd64c96e36a69da01b92a5c82  ../codebook/codebook_1925.tsv

Frozen 2026-12-12 02:51:28 UTC. glosses.tsv not yet opened by the main agent.
