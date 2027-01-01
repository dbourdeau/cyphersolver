# normann1801ligny: Normann to the Duke of Württemberg, Ligny, 28 October 1801: a second Württemberg table, rebuilt from the cipher and its clear copy

Status: read, already known in clear. The dispatch (HStA Stuttgart, A 16 a Bü 710, views 1-3) is followed in the same file by a clear copy of its ciphered passages ("ad No. 1", views 4-5). What is new here is the key: 201 values rebuilt from the pair, 518 now with the dispatches of November 1801. It is not the table that reads the same envoy's reports of January 1801 (`targets/normann1801`).

30 December 2026: No 6 of November 1801 set to read by the rule of issue #4889 (words given by a clear copy of the same message count).

**States, 1 January 2027.** Nos 3, 4, 5, 7, 9, 10 and 11 and the enclosure B of No 9 are set to read by the bar of 75% of that day. With the clear of the time, in place and letters, they have 77.8% (enclosure B, 9 words) to 98.1% of the words (review of PR #5847). Sentences below that file them as decoded, not read, are older.

Contributed by Brice Dudout, with Claude Opus 5.6 agents, 24 Dec 2026. No human palaeographer checked the copies.

## Document

Hauptstaatsarchiv Stuttgart, A 16 a (Gesandtschaftsberichte) Bü 710, record 13119630, views 1-5. Geheimer Rat von Normann, on his way to Paris, Ligny, 28 Oct 1801, five in the evening. German with ciphered German and French. 633 cipher groups, 204 different. No image is reproduced here.

The cipher was copied once, from the screen of the archive's viewer, by one AI agent who had the clear in view. The clear was copied twice, see below. Doubtful signs are marked in `frozen/source_transcription.txt` (notes in French).

## Is it the table of January 1801? No

The table of `normann1801` (Bü 402), with the scorer of that folder unchanged: 7 of 103 decoded words are in the clear copy (6.8 %); the best of 200 shuffled tables gives 10.4 %. None of the 99 numbers that are letters here has the same letter there, and none of the 47 code words the same word. It is not Abel's table either (`abel1797`: numbers 1-99 are letters there and all numbers from 100 up are nulls).

So Normann changed tables between January and October 1801.

## The key as rebuilt from No 1

This section describes the table of 201 entries, now `november1801/frozen/key_9307f2ae.tsv`. The completed table is described below.

`key.tsv`: code, kind, value, grade, evidence.

| | sure | probable | one occurrence | open |
|---|---|---|---|---|
| numbers that are letters | 81 | | 15 | 3 |
| numbers that are nulls | 19 | | 25 | 2 |
| code words | 22 | 25 | | |
| three-letter nulls | 2 | 7 | | |

- Numbers up to 207: one letter each, with many homophones (ten or more for e), or nothing. "Sure" for numbers means at least two occurrences agreeing and at least 80 % of all occurrences. A null seen once is only the best alignment. In No 1, 146 different numbers occur, 41 of them once; 61 between 1 and 207 do not occur, and 77 was left without a value.
- Codes of one to three letters: words. "Sure" means that the place of the code between known words isolates its meaning; "probable" that the meaning was shared out inside a group of codes.
- Three-letter codes beginning with b or c, and `qla`: nulls.

**A check that was not planned.** The first 19 code words were placed by position alone. 17 of them are in German alphabetical order: ga Betref, io Churfürst, lr der, mu ein, sp Gouvernement, tg halten, ub hierauf, vf in, vi Indemnisation; and afw Reise, agt Russisch, aiv sein, aoi ungewiß, avp werden, axd wollen, axi Würde, ayf zu kommen. The two others broke the order: `wk`, first taken as *antwort*, is now *Kalitscheff* (*antwort* is `ch`), and `ro`, first taken as *mein*, is left open. The rest of the list was then filled with the help of that order, so its agreement is not a further proof. The two-letter codes run from A to K, the three-letter ones from M to Z.

## Test of the number table

Rule written and hashed before any program was run (`frozen/PROTOCOL.md`). 21 groups had been matched by eye before that, all in the training part. Segments (stretch of cipher, stretch of clear) were cut by hand and hashed before the alignment.

- Training: view 1 and the left page of view 2. Held out: the rest, 244 numbers.
- The table rebuilt from the training part knows 211 of the 244 and gives a letter for 194. 174 of these fall on the same letter of the clear copy: **89.7 %**. Best of 200 permuted tables: 39.4 % (mean 31.5 %). Required: 85 % and 30 points. **Pass.**
- Limits: the held-out part was not blind for the copyist, who had the clear in view, nor for the cutting of the segments.

After the test the table was completed with all segments (`complete.py`): each segment is aligned with the counts of the others. A first run with letter frequencies as prior turned rare letters into nulls; a uniform prior replaced it. Four values were then set by hand (189, 106, 102, 55), and four nulls (7, 81, 83, 125) by position. With the agreed clear the program finds 189 = u and 106 = q by itself. None of this changes the measure.

## Second copy of the clear

A second agent copied the clear (views 4-5) from the images without seeing the first copy, the cipher or the key (`second_copy/clear_copy2.txt`). `compare_clear.py` finds 346 words in each copy, 6 differences of words or letters and 23 of case, accent or punctuation only. The first agent then looked at the six on the image: the second copy is right in all of them.

| first copy | second copy, kept |
|---|---|
| liées | liés |
| moi | mois |
| Churfürstliche | Churfürstl.de (abbreviation, last letters doubtful) |
| nachmahl | mehrmahl |
| [chur?]fürstlichen[?] | geistlichen |
| hinzu | hierzu |

- *geistlichen* had been read from the cipher (173 109 149 82 151 185 73 82 174 102 157 144) before the second copy was made, which bears it out. The cipher then has `io`, *Churfürst*; the clear copy has *Würde*. Kalichev asked about the ecclesiastical electors or their dignity.
- With the agreed text (`second_copy/clear_agreed.txt`, `segments_agreed.tsv`) both tests were replayed; the hashed files are unchanged. Test A: again 7 of 103. Test B: 181 of 189 (95.8 %), best control 39.9 %. This is a replay, not a new measure. The rise comes from one word of the training part, which moves the alignment to another optimum; correcting the held-out part alone leaves 89.7 %. **The figure to quote stays 89.7 %** (`second_copy/replay.txt`).
- In the key, 39 and 46 are now open: one of them is the m of *semblans*, and 39 may be s if the sheet has *mois*.

## November 1801: the same key opens dispatches 3, 4, 5 and 11 (folder `november1801`)

Four more dispatches of Bü 710, all from Paris: No 3 (2 Nov, views 7-8), No 4 (4 Nov, views 11-12), No 5 (6 Nov, views 14-16) and No 11 (16 Nov, views 51-53). 3603 cipher groups were copied by one agent who had neither key nor clear. The clears of the time for No 4, No 5 (its first page) and No 11 (complete) were copied by another agent told to use neither the cipher nor the key; the ciphered page stands beside the clear on some views. All copies were hashed before the key was applied. The text is known in clear. No 3 has its clear too (views 9 right, 10 and 11 left); an earlier version of these notes said it had none. It was copied after the key was completed and serves as a test, below.

**Reading test** (`november1801/frozen/PROTOCOL2.md`, hashed first). The key of commit 9307f2ae, unchanged; letters scored as German or French, against 2000 shuffled keys. Required: above all controls and z of 4 or more.

| dispatch | letter score | best control | lowest z | announced verdict |
|---|---|---|---|---|
| No 3 | -2.21 | -3.09 | 4.1 | pass |
| No 4 | -2.29 | -3.04 | 3.0 | **fail** |
| No 5 | -2.18 | -3.30 | 3.7 | **fail** |
| No 11 | -2.29 | -3.24 | 4.3 | pass |

No 4 and No 5 miss the z threshold although no control comes near them; the runs between codes are short and the controls scatter widely. The verdicts are left as announced. The clears settle the question:

**Same key against the clears copied blind.** Letters that agree in order with the clear, among the letters the key gives:

| dispatch | agree | best of 1000 shuffled keys |
|---|---|---|
| No 4 | 101 of 113 (89.4 %) | 41.6 % |
| No 5 | 191 of 204 (93.6 %) | 36.8 % |
| No 11 | 317 of 340 (93.2 %) | 33.2 % |
| together | **609 of 657 (92.7 %)** | 33.3 % |

Limits: this measure was announced in an addendum, after the decoded text and the clears had been seen, and the segments were cut knowing both. 34 of the 155 runs of numbers have no sure counterpart in the clear and are left out (99 of 1124 numbers). The key itself was fixed before.

**The key completed a first time.** This section describes the table of 370 entries, `november1801/no3_test/key_a6ad0401.tsv`; the earlier one is `november1801/frozen/key_9307f2ae.tsv`. The present `key.tsv` is described under Nos 6 and 7.

- Numbers: 191 of the 207 have a value: 126 letters (108 sure, 7 seen once, 11 open) and 65 nulls. `complete_key.py` gives each number the one value that agrees best over all segments of the four dispatches with a clear (1179 of 1235 letters covered; this is a fit, not a test). Five values of No 1 change: 200 z (was s), 119 s, 112 g, 147 c and 45 t (were nulls). 112, 119, 147 and 200 stay open.
- Learned on the first half of the new segments, 37 new values were tried on the second half: 63 of 73 occurrences agree.
- Code words: 132, of which 85 new. `ayf` is *zu*, not *zu kommen*, and `vd` is *im*, not *in* (No 1 *im Tractat*, where the clear has *in dem*; No 11 *im Krieg*). They were placed from the clears, with the alphabetical order in view, so that order is no independent proof. The two-letter codes now run from *als* to *mein*, the three-letter ones from *mir* to *zur*.
- Three-letter codes in ba., ca. and ql.: nulls, very frequent in No 5 and No 11.
- With it 3123 of the 3603 groups have a value (86.7 %): No 3 388 of 492, No 4 603 of 701, No 5 1251 of 1401, No 11 881 of 1009.

**No 3, a test kept apart** (`november1801/no3_test`). No 3 gave the key no value. Its clear, "ad No 3", was copied by a new agent who saw neither cipher nor key. The completed key was then applied unchanged, with a protocol hashed before the clear was opened (`PROTOCOL3.md`): the decoded text is placed in order along the whole clear, no cutting by hand, nothing left out.

| No 3, against 1000 shuffled keys | letters from numbers | best control | letters of code words | best control |
|---|---|---|---|---|
| announced measure (copy of the clear stopped at view 10) | **246 of 289 (85.1 %), pass** | 52.6 % | **280 of 422 (66.4 %), fail** (70 % required) | 60.0 % |
| same, cipher cut where that copy stops (announced) | 235 of 245 (95.9 %) | 53.9 % | 259 of 324 (79.9 %) | 62.7 % |
| whole cipher, whole clear (added after the result) | **304 of 315 (96.5 %)** | 54.0 % | 347 of 436 (79.6 %) | 60.1 % |

The first line is low because the last page of the clear (view 11 left) had not been recognised; the verdicts are left as announced. The last line also has the five ciphered lines of view 9 left, copied by the author of the measure after reading the clear. The author had read the decoded text before; key and earlier copy were not changed. The letters of the words are held down by abbreviations and other spellings in the clear (*H. v. W.* for the code *Herzog von Würtemberg*). The controls stand high because the text may skip freely along the clear.

The clear also shows a slip in the copy of the cipher: the group copied `Rd` in points 3 and 4 is `zd`, *Marcoff*, not `rd`, *geheim*. The hashed copy is unchanged.

The four decryptions are unedited (`november1801/decryption_nr*.txt`); the German in clear between the groups was not copied. They are filed as decoded, not read.

Notes on the copies: the heading of the hashed copy of No 3 says 2 October; the sheet has "2ten 9bris", 2 November. In `read_test.py` a clear word followed by a number does not end a run; this was seen after the test and left. The scripts in `frozen` expect the lexicons `de` and `fr` of `lang/lexicons` and `rebuild.py` at the paths of the work folder.

## Nos 6 and 7, and the key extended (folder `november1801/no6_no7`)

No 6 (4 Nov, views 18 right to 23, about 5600 groups) reports, mostly in French, a conversation between Normann and Talleyrand. No 7 (7 Nov, views 30 right to 32 left, about 1000 groups) is in German. One agent copied both ciphers without key or clear. Another, who had seen neither, copied the parts of the clears at hand: the beginning and the end of "ad No 6" (views 24 and 30 left; 25 to 29 not at hand) and the first page of "ad No 7" (view 32 right). Both texts are already known in clear.

**The key of commit a6ad0401, unchanged**, against these clears, with `no3_test/measure3.py` and 1000 shuffled keys:

| part | letters from numbers | best control | letters of code words | best control |
|---|---|---|---|---|
| No 6, beginning | 381 of 410 (92.9 %) | 36.3 % | 28 of 28 | 58.8 % |
| No 6, end | 113 of 122 (92.6 %) | 54.9 % | 61 of 61 | 71.4 % |
| No 7, beginning | 108 of 113 (95.6 %) | 59.3 % | 128 of 148 (86.5 %) | 63.7 % |

The script and its thresholds were fixed before (`PROTOCOL3.md`); this use of it was not announced. The ciphers were cut by eye where the clears start and stop, after the decoded text had been seen.

**Second copy of the clears** (`no6_no7/second_copy`). A new agent, without access to the first copy, the ciphers or the key, copied again the clears that the new key values lean on: all of No 3, the ends of Nos 4 and 5, and the parts at hand of Nos 6 and 7. At most 42 of 1364 words differ (`differences.txt`), nearly all in spelling or endings; the ends of No 4 and No 6 agree word for word. Where the sense was at stake the image was looked at: *besten Satz* (No 3), *da Herzog* and *erkennet man des* (No 7) follow the second copy, *Louis Cobenzl* (No 5) the first. No key value changes. With the second copy the same measure gives 304 of 315 for No 3, 380 of 410 and 113 of 122 for No 6 and 108 of 113 for No 7 (`replay.txt`); this is a replay, and the figures above stand.

**The text.** Read since 30 December 2026 (990 of 1,004 words with the clear of the time, 909 by the key alone; at first read in part, 0.89 of the cipher words by a strict count, see below). `reading_nr6.md` gives the whole of No 6 and `translation_nr6.md` an English translation; the unedited decryption is `decryption_nr6.txt`. No 7 is filed as decoded, not read: most of its German in clear was not copied. (Copied on 30 Dec 2026, see the section on Nos 3 to 11.)

Strict count of No 6 (review of PR #3596): about 923 cipher words. In about 80 the reading corrects a letter that the key gives otherwise (*preuve* for *preure*, *tranquillité* for *tranquilite*), and these are not marked one by one in `reading_nr6.md`; 25 more have a group without a value or are doubtful. That leaves about 0.89. The clear on views 25 to 29 would settle most of them. (Done on 30 Dec 2026, see the section on version 2.)

**The key now** (`key.tsv`, 518 entries): 204 of the 207 numbers (131 letters, 73 nulls; 115, 183 and 196 are missing), 267 code words, 47 other nulls. `align4.py` lists the clear text left beside each group without a value; the words were then chosen by hand. This is a fit on Nos 3 to 7 and 11, not a test.

- The ends of the clears of No 4 and No 5 (views 13 and 17) were copied and used.
- New numbers: 4 and 156 are x, 113, 129 and 143 q.
- Nineteen words come from the context of No 6 or lean on it; the evidence column says "(context)" or names the speaker.
- Nearly all code words follow the German alphabet when the codes are sorted by length and then by letter (*Absicht, alle, allgemein ... mein, Minister*, then *Minister, mir ... zwingen, zwischen*). Six readings that broke this order were left out, so the order is no independent proof for the new words.
- Corrected after publication (first given with 517 entries): `aef` is *Person*, in three clears (No 7 *habende Person, die Höchstdieselbe*, No 5 *alle Personen, welche ich hier*, No 6 *persön-lichen*). *Person* had been put on `afd`, one line lower in No 7; `afd` has no value now. `wv` is *kaiserlich*, from the context of No 6 (*la cour ... de*) and from its place between two codes for *Kaiser*.
- No 6, page 2: *la cour impériale de Vienne*. The sheet has `awg`, looked at again on the image. The key has it as *wirksam*, from No 3, and `avy` as *Wien*, from No 5; both rest on misread groups. Seen again on the images on 30 Dec 2026, No 3 has `awq` at both places and No 5 has `awg` for *Wien*. So `awg` is *Wien*, and no slip of the writer need be supposed. `key.tsv`, the hashed copy and the unedited decryption are unchanged.
- Several codes stand for one name: Talleyrand has five, Württemberg four.
- Three-letter codes in rs. and bb. are taken as nulls in No 6, where the French is complete without them.
- Groups with a value now: No 3 459 of 492, No 4 652 of 701, No 5 1304 of 1401, No 6 5471 of 5642, No 7 900 of 992, No 11 909 of 1009. The five lines of No 3 on view 9 are not in this count. `decryption_nr3.txt` to `decryption_nr11.txt` were made again with this key.

**Bü 707, April and May 1801: the other table.** Three ciphered pieces of Normann in Bü 707 (22 April, 28 April, 16 May; 328 groups), each followed by a clear of the time, were tried with both tables, the rule being written first (`ADDENDUM3.md`, `measure707.txt`). The table of `normann1801` (Bü 402) reads them: 141 of 144 letters from numbers (97.9 %, best control 61.8 %) and 826 of 882 letters of code words (93.7 %, best control 57.8 %); every group has a value in it. The present table does not: 57 of 79, below the best control. So Normann changed tables between 16 May and 28 October 1801. These pieces and their clears were copied once, from the screen; the copies are in `no6_no7/bu707` (`W-all.txt` cipher, `V-all.txt` clear). To run it again, from that folder: `python3 ../../no3_test/measure3.py ../../../../normann1801/key.tsv W-all.txt V-all.txt`. The `key_batz.tsv` of the addendum is that same file `targets/normann1801/key.tsv`.

## No 6 compared with its whole clear, and its cipher checked on the images (30 Dec 2026, folder `november1801/no6_v2`)

**Same message.** The clear headed "ad N.o 6" runs without a break from view 24 right to view 30 left. An AI agent that had not seen the cipher copied it (`clear_views24-30.txt`). It follows the cipher sentence by sentence; where the words differ, `differences_clear_cipher.tsv` lists them (*travaux* / *traités*, *capitales* / *grandes villes*, *dispute* / *discussion*).

**The key against views 25 to 29.** No one who made the key had seen these views. The key of commit a6ad0401, older than all work on No 6, with the first copy of the cipher and `no3_test/measure3.py`: 2951 of 3090 letters from numbers agree (95.5 %, best of 100 shuffled keys 45.1 %), and 133 of 218 letters of code words (61.0 %, best 53.9 %) (`measure_views25-29.txt`). This use of the script was not announced.

**Three counts.** A word counts by the key when the key gives all its ciphered letters with nothing corrected. A word counts by the clear when the clear has it at the same place, between the same two words on each side.

| | all words with a ciphered part | words wholly in cipher |
|---|---:|---:|
| key alone, first copy | 858 of 1,006 (85.3 %) | 803 of 938 (85.6 %) |
| key alone, version 2 | **909 of 1,004 (90.5 %)** | 818 of 898 (91.1 %) |
| version 2 with the clear of the time | **990 of 1,004 (98.6 %)**, 14 holes | 887 of 898 (98.8 %) |

The count of the review of PR #3596 was about 818 of 923. Its script was not kept, so the difference cannot be traced word by word; most of it must be the words written partly in clear (*con.7.2.49.5...*), which are counted here. `word_ledger.tsv` has every word with its groups, its letters and the word of the clear. The alignment is made by program.

- **Version 2** (`Nr6-chiffre-v2.txt`) is the first copy with the corrections of `corrections.tsv`, each seen on the image. Many of them are syllables written in clear that had been taken for codes (*con, mal, dif, ien*). Where the image shows the old group, or cannot be read with certainty, the old group stays. The copyist knew the key, the reading and the clear, so this is not a blind copy.
- **The writer's slips** stay holes for the key: *garanans*, *provincinciaux*, *decishon*, *tranquilite*.
- **The 14 holes** that the clear does not close: `awg` (*Vienne* in the clear, next to a word that the clear does not have), `zg`, `pc`, `xe` twice (*Royaumes*, then *Gouvernement*), *reecevoir* (clear *revoir*), *vorhergegangenen* and *Höflichkeitsbezeugungen*, *Wirt.* (clear *W.*), *fapitales*, *garastes*, *sept* with a stray `17`, *établissez* and *avies*. In several of them the word is plain, but a neighbour differs.
- **Context values.** The clear has the same word or name for the code words that had been taken from the context of No 6, except `wv` (*impériale*), which it leaves out.
- **Proposed values** (`key_additions.tsv`): `pp` and `pr` Gouvernement, `iy` Consul, `68` y. They come from this clear, so No 6 cannot test them. The other dispatches, in the new copies (see the next section), have only `iy`, for *Consul* in Nos 4 and 11, which agrees. An earlier version of these notes said that `68` is mute in *benutzen* (No 11) and that `pr` occurs once in No 5; the sheets have 66 and 27 there. `key.tsv` is not changed. With them the key alone would give 927 of 1,005 (92.2 %).
- **Seen once only**, and so not proposed: `qy` gegangen, `alp` Stuttgart, `pc` Frieden, `qh` Fürst, `rx` Gesandtschaft, `mk` cependant, `wo` Kaiser von Russland, `adi` oder, `sx` bonne (No 5, 7 and 3 now bear it out with *gut*; an earlier version of these notes said that No 5 has *bestimmen* there, but its sheet has `fx`), `aky` stehe, `yy` machen.
- **Sense.** Little changes: *il n'y en a pas* for *il n'en a pas*, and the gaps of the first reading are filled in `translation.md`.
- **Second reader.** One page of the eleven (N6-04, chosen before the images were opened) was copied again by an AI agent that saw only the images: 547 of the 552 ciphered groups of version 2 are the same, and three of the other five it marked as doubtful (`second_reading_N6-04.txt`). The other ten pages have no second reader, and no person has checked any of it.

Source: Landesarchiv Baden-Württemberg, Hauptstaatsarchiv Stuttgart, A 16 a Bü 710, views 18 to 30, https://www2.landesarchiv-bw.de/ofs21/bild_zoom/thumbnails.php?bestand=52116&id=13119630 (Public Domain Mark 1.0). No image is included.

Check, from the folder: `python3 make_v2.py`, then `python3 build_ledger.py Nr6-chiffre-v2.txt ../../key.tsv`.

## Nos 3, 4, 5, 7, 9, 10 and 11 compared with their whole clears (30 Dec 2026, folders `november1801/no3_no4_no7`, `no5_no11`, `no9_no10`)

Eight texts: seven dispatches and the enclosure B of No 9 (view 40 right, called 40D in the table and `piece40` in the files). For each, one AI agent copied the cipher and the German in clear, with neither key nor clear; another copied the whole clear of the time, without the cipher. All eight texts are known in clear.

Every word with a ciphered part is counted:

| | words | earlier key alone | present `key.tsv` alone | with the clear: place and letters | with the clear: place alone |
|---|---:|---:|---:|---:|---:|
| No 3 | 231 | 63 (27.3 %) | 200 (86.6 %) | 219 (94.8 %) | 224 (97.0 %) |
| No 4 | 210 | 35 (16.7 %) | 175 (83.3 %) | 206 (98.1 %) | 209 (99.5 %) |
| No 5 | 373 | 79 (21.2 %) | 293 (78.6 %) | 362 (97.1 %) | 365 (97.9 %) |
| No 7 | 311 | 47 (15.1 %) | 218 (70.1 %) | 294 (94.5 %) | 304 (97.7 %) |
| No 9 | 45 | 11 (24.4 %) | 34 (75.6 %) | 40 (88.9 %) | 44 (97.8 %) |
| 40D | 9 | 2 | 4 | 7, two holes | 9, no hole |
| No 10 | 168 | 16 (9.5 %) | 97 (57.7 %) | 153 (91.1 %) | 158 (94.0 %) |
| No 11 | 231 | 30 (13.0 %) | 152 (65.8 %) | 223 (96.5 %) | 228 (98.7 %) |

- **Key alone.** The key gives everything ciphered in the word, nothing corrected. If the word is one code, the code must give its stem; a word made of several parts must come out exactly. If a code inside such a word could also count without its ending (option `--loose`), No 3 would have 1 more, No 5 10, No 7 3 and No 11 1.
- **For Nos 3, 4, 5, 7 and 11 the key alone is a fit, not a test:** `key.tsv` was completed on their clears. For Nos 9, 10 and 40D it is a test, since no value comes from them. The earlier key is `november1801/frozen/key_9307f2ae.tsv` (201 entries), older than every clear of November.
- **Place alone** is the rule of `no9_no10/PREREG.md` and of No 6 above: the clear of the same message has the word between the same two neighbours, with exactly as many words between them as the cipher has.
- **Place and letters** adds a condition: the letters and code words that the key does give must belong to the word. 37 words fail it. In 24 of them the only trouble is a number to which `key.tsv` gives a letter and which looks mute here (51, 45, 112, 142, 147). The other 13 have a slip of the writer or a wrong value. If only the 24 were accepted, No 3 would have 221 (95.7 %), No 4 209, No 7 302 (97.1 %), No 9 43 (95.6 %), No 10 158 and No 11 226. `profile.json` gives the count by place alone, as for No 6, with the stricter one in the note of each text.
- **24 more words** stand in the clear at their place, but beside a small difference between the two texts: 7 in No 3, 5 in No 5, 2 in No 7, 8 in No 10, 2 in No 11. They are in neither count. With them No 10 would have 166 of 168 (98.8 %). Each has its reason in the ledger.
- **Holes that nothing closes:** `sc` in No 4; `lqs`, `vs`, `aox` in No 5; `yb`, `afd`, `cb`, *während* and *zwei* in No 7; `qq` in No 9; `boq`, `cq` in No 10; `mui` in No 11.
- The division of the cipher into words was made by agents who knew the key and the clear. The endings of the neighbours may differ in Nos 3, 4, 5, 7 and 11, since a code gives a word without its ending; abbreviations and spellings treated as the same are listed in `same_words.tsv` and, for Nos 9 and 10, in the script. No person has checked the copies, the counts, the readings or the translations.

### Nos 9 and 10: a test of the finished key on texts it had never seen

No 9 (12 Nov 1801, views 35 right and 36 left), its enclosure B (Normann to Markov, 10 Nov, one ciphered sentence, view 40 right) and No 10 (14 Nov, views 44 right and 45). Clears: view 37, a slip on view 39, views 46 and 47. Rules, copies and decoded text were hashed before the clears were opened (`PREREG.md`, `frozen/SHA256SUMS`).

**Pass.** `key.tsv` unchanged, `no3_test/measure3.py`, 1000 shuffled keys, one run (`measure.txt`). The verdict was announced on the three texts together.

| | letters from numbers | best control | letters of code words | best control |
|---|---:|---:|---:|---:|
| **together** | **281 of 296 (94.9 %)** | 53.7 % | **595 of 628 (94.7 %)** | 52.5 % |
| No 9 | 105 of 108 (97.2 %) | 48.1 % | 121 of 135 (89.6 %) | 49.0 % |
| 40D | 27 of 30 (90.0 %) | 53.3 % | no code word with a value | |
| No 10 | 149 of 158 (94.3 %) | 58.2 % | 474 of 493 (96.1 %) | 55.6 % |

Required: 80 % and 20 points above the best control for numbers, 70 % and above the best control for code words. The measure looks only at groups that have a value; in No 10, 71 of 513 have none, which is why its count by the key alone is low.

- The condition on the number of words between the neighbours was made precise after the clears had been opened. The division into "place" and "letters" is later still.
- Version 2 of the ciphers has three corrections seen on the image (`corrections.tsv`).
- Headings and copyist's remarks inside the hashed files of `no9_no10/frozen` are in French; `clair:` there means "in clear". `SHA256SUMS` names the two clears `clair_no9.txt` and `clair_no10.txt`; they are here as `clear_no9.txt` and `clear_no10.txt`, same hashes. Check from `no9_no10`: `shasum -a 256 -c frozen/SHA256SUMS`.

### Nos 3, 4, 5, 7 and 11: second copies and running text

| | groups, older copy | groups, new copy | same at the same place |
|---|---:|---:|---:|
| No 3 | 492 | 538 | 446 (82.9 % of the longer copy) |
| No 4 | 701 | 698 | 616 (87.9 %) |
| No 5 | 1401 | 1407 | 1261 (89.6 %) |
| No 7 | 992 | 995 | 930 (93.5 %) |
| No 11 | 1010 | 1006 | 898 (88.9 %) |

- The older copy of No 3 lacks the 47 groups of view 9; on the rest the two agree in 446 of 492 (90.7 %).
- Every difference and every doubtful group was looked up on the image by an agent who knew the key and the clear by then (`copies_no*.tsv`). The new copy was kept each time, except for three letters it had marked as doubtful: `rw`, not `zw` (`corrections.tsv`). For those, the older copy has `rw` once, `zw` once and nothing once. The files `cipher_no*.txt` have these three corrections in them, so `compare_copies.py` run on them gives 1262 for No 5 and 929 for No 7.
- The older copy of No 5 took the 49 of this hand for 119, or the 41 for 111 or 11, in 38 places.
- Codes in ma. (`mao`, `mar`, `mac`, `mat`, `max`, `maf`, `maz`, `mai`) and `lsz`, `khm`, `rap`, `rax` have no word in the clear of No 11 and look like nulls. They count as groups without a value.
- The decipherer of the time noted in the clear of No 7 that there must be a mistake in the enciphering at *für Oestreich andere Vortheil recht*, since he had deciphered it word for word. The new copy agrees with his text there.

### New values, and entries of the key to check

`key.tsv` is unchanged, and nothing here is counted.

- **The values proposed from Nos 9 and 10** (`no9_no10/key_additions.tsv`), tried on the five other texts (`test_of_no9_no10_values.tsv`, `test_of_numbers.tsv`): 28 of the proposed code words occur there, 65 times, and in 62 places the clear has the proposed word. Three do not agree everywhere: `cs` auch (2 of 3), `aoh` um (4 of 5; the fifth is the *un-* of *ungleiche*), `amu` Titel (the clear has *überdiß*). The agent who divided the words had seen the proposals; the clears had been copied without them.
- **51, 45 and 112 look mute.** In Nos 3, 7 and 11 the word comes out right only without 51 in all eleven places (one of them, *zwei*, is a hole), only without 45 in both places, and only without 112 in all four. The key has r, t and g.
- **115** has no value in the key; in No 9 (*vier*) and No 10 (*den*) it is mute. Two uses, proposed as a null.
- `no3_no4_no7/key_additions.tsv` lists every group without a value in Nos 3, 4, 5, 7 and 11, with the word of the clear and its places. With two or more uses, for example: `qg` für (8), `qq` ganz (7), `sx` gut (5), `adr` Oestreich (4), `yy` machen, `uh` Höchstdieselbe, `lh` das, `qa` Friedens-Tractat. `qq` *ganz* would also explain the hole before *kein Wort* in No 9.
- `no3_no4_no7/key_entries_to_check.tsv`: entries that rest on misread groups. The main one is `awg`, *wirksam* in the key: No 3 has `awq` at both places, and `awg` stands for *Wien* in No 5 and *Vienne* in No 6. Eleven other codes of the key (`avy`, `cv`, `pg`, `xk`, `xr`, `aim`, `ain`, `ama`, `aqq`, `azg`, `azv`) are not on these sheets as copied now.

### Content

- **No 3:** France has bound itself to no German prince over the indemnities, and Markov has only a general clause in favour of the house of Württemberg; the electoral dignity is not promised. Normann lists the reasons why a separate treaty cannot be avoided.
- **No 4** announces the account of the conversation with Talleyrand (No 6). Normann is convinced that France is in earnest about the indemnities; people in Paris had feared that the Duke would side with Austria against the secularisations.
- **No 5:** Normann sets out how to keep the guarantee claimed by France out of the negotiation: it concerns the whole Empire, not his master alone. He reports a talk in French with Philipp Cobenzl on the end of the constitution of the Empire.
- **No 7:** a well-placed person, not named at their own request, explains France's plan: solid states for the greater German princes, the ecclesiastical Electors removed, Tuscany moved to Germany, electoral dignities for Württemberg and Hesse-Kassel. Normann answers that France has yet to recognise him as envoy.
- **No 9:** business is held up by the peace festival and the presence of Cornwallis. Lucchesini has told Talleyrand that France should now settle with Württemberg. The enclosure says that Massias's threats left the Duke no choice but to free the prisoners.
- **No 10:** Markov reports that Talleyrand and Bonaparte had often promised to further the Duke's interest out of regard for the Emperor of Russia. Cobenzl surprises Normann by asking whether the Duke has an indemnity to claim at all.
- **No 11:** a man who works on German affairs in Paris, close to Abel, says that everything depends on the Duke. Normann fears that the unfinished peace of Lunéville will be used as a pretext against Württemberg's indemnity.

Each folder has `reading.md` (with the German in clear), `translation.md`, `differences_clear_cipher.tsv`, the unedited decryptions, the ledgers and `counts.txt`. Source: Landesarchiv Baden-Württemberg, Hauptstaatsarchiv Stuttgart, A 16 a Bü 710, views 7 to 17, 30 to 37, 39, 40, 44 to 47 and 51 to 54 (Public Domain Mark 1.0). No image is included.

Check. From `no9_no10`: `python3 make_v2.py`, then `python3 build_ledger.py ../../key.tsv v2`. From `no5_no11`: `python3 build_ledger.py no5 words_no5.txt cipher_no5.txt clear_no5.txt same_words.tsv ../../key.tsv`, the same with no11. From `no3_no4_no7`: `python3 ../no5_no11/build_ledger.py no3 words_no3.txt cipher_no3.txt clear_no3.txt same_words.tsv ../../key.tsv`, the same with no4 and no7.

## Prior art

Checked on 24 Dec 2026: targets, catalogue and leads of this repository, open and merged pull requests. Nothing on Bü 710; `normann1801` lists it as not opened. The search for that folder (public DECODE, web) had found no study of the Württemberg ciphers of 1801. Hölzle, *Württemberg im Zeitalter Napoleons* (1937), was not seen.

## Remaining gaps

- No 1: cipher copied once, not second-read; `rd` (Marcoff or geheim), `ro`, `we`, `vd`/`vf`, `vw`/`rw`, `wf`/`wh`/`wk` may be copying slips - blocker: not-attempted
- 3 numbers between 1 and 207 have no value in `key.tsv` (115, 183, 196); 115 is proposed as a null, from two uses - blocker: no-key-material
- 9, 24, 51, 53, 59, 78, 95, 106, 112, 119, 147 and 200 open; about 550 groups of the November dispatches without a value, mostly code words and class nulls - blocker: open-codes
- Nos 9, 10 and the enclosure 40D: cipher copied once, looked over against the image; no person has checked any copy of the November dispatches - blocker: not-attempted
- New values and entries to check (`no3_no4_no7/key_additions.tsv`, `key_entries_to_check.tsv`) not yet carried into `key.tsv`; the readings of 51, 45, 112, 142 and 147 in No 1 and No 6 not looked at again - blocker: not-attempted
- Other ciphered dispatches of Bü 710, after No 11 (views 55 to 150), not copied; some have a clear copy (ad No. 14, 15, 16, 20, 26, 29) - blocker: not-attempted
- E 70 a Bü 469 (cipher of the Paris legation, 1801-1811, named in `abel1797`) may hold the original table - blocker: not-attempted

## Escalation

- [ ] siblings: dispatches 3 to 7 and 9 to 11 copied and decoded; the others of Bü 710 not copied
- [x] clear-pages: the clear copy of the time is the source of the key
- [x] known-keys: the tables of `normann1801` and `abel1797` do not fit
- [ ] print: Hölzle 1937 not seen
- [x] key-rebuild: done here
- [ ] retry: second copy of the clear made and compared; second copy of the cipher made for Nos 3, 4, 5, 7 and 11, not for Nos 1, 9 and 10 (No 6 checked against the images on 30 Dec 2026)
