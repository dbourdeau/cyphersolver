# oginski1772: Ogiński's cipher despatches from Vienna, 1772-1774 (AGAD Zbiór Popielów 317)

Status: read in part, open avenues (Polish letters No 5 and No 6 of 1772, issue #5193; French block s70R; 29 December 2026)

AGAD Warsaw, Zbiór Popielów 1/12/0/-/317, "Zbiór samych cyffer iuż decyfrowanych listów do korrespondencyi z JW. Ogińskim Posłem Polskim w Wiedniu należących", 1772-1774. A bound folio book of 323 scans: the cipher texts of the Polish envoy's despatches from Vienna in the First Partition years, with pasted slips lying over one another.

**Two whole Polish letters (29 Dec 2026, issue #5193, Krzysztof Atlasiewicz).** No 5 of 23 May 1772 and No 6 of 10 June 1772 now give connected Polish with the cabinet's card. No 5: 666 of 711 cipher words (93.7%); No 6: 453 of 480 (94.4%) (recount of 30 Dec 2026). The limit for "read" is 95%. With the French block s70R (302 of 385, a machine lower limit) the counted texts stand at 1421 of 1576 (90.2%). See "Two whole letters" below. What follows is the state of 5 Dec 2026.

Result plainly, as of 5 Dec 2026: on the Polish series one of eight held-out letters (T3-1, s165R) meets the pre-registered bar and seven miss it or fail a control; on the French series one of four held-out blocks (s70R) passes. No letter is read to the project's read bar; the only passage that builds sentences is s70R (grade B, read in part).
**Held-out result: 1 of 8 letters passes (T3-1, 78/107 = 72.9%). Seven fail.** Outcome method of the target: key recovered from ciphertext-only (the French p.l.r. key, KEY_FR_v1; the ZbPop 453 word list was a disclosed crib on training data, so whether the key counts as ciphertext-only is for the paper's reviewers); the Polish series keeps read after matching with key from external sources (the cabinet's own key card, ZbPop 454). Extent: the Polish text does not read (class "not read" for it since 4 Dec 2026): no Polish letter has a reading that builds sentences at the bar. The French block s70R is read in part (5 Dec 2026). No read share has been measured (fraction_read "unknown"; the 0.729 filed before was T3-1's judge share on 107 groups).

**French p.l.r. series (plr/, added 5 Dec 2026): 1 of 4 held-out blocks passes.** A key recovered from the ciphertext (KEY_FR_v1, frozen before the test) reads s70R (No 32, Vienne 8 Août 1772) at 112/120 = 93.3% strict with J rank 1 at both seeds. s76L (79.2%) fails J; s98R (59.2%) and s289L (61.7%) fail. Details in the section "French p.l.r. series: key recovered (plr/)" below.

## Bottom line
- Key: ZbPop 454 scan 13, "Cyfra z Dworem, z JmPanem Ogińskim w Wiedniu y z JmPanem Burzyńskim w Angliy y Hollandyi", with its tables on scans 14-21 (a partial second copy on scans 19-21). A one-part Polish code of 1,652 entries in key/KEY.tsv (key_v3), each with its evidence.
- It fits the Polish series of the book ("Prześwietne Ministerium", p.l.m.), 1772 and 1774. It does not fit the French "p.l.r." series (letters to the King); that key was not found in ZbPop 445-454.
- Held-out result of record (blind AI judge, strict): **1 of 8 held-out letters passes**: TEST3 letter T3-1 (scan 165R) 78/107 = 72.9%, controls rank 1 in all four runs. The other seven fail: five under the 65% line, T3-2 on its ciphertext-shuffle control, T3-3 a French-series letter (table below).
- No person has checked the transcription, the key or the reading (HUMAN_CHECK.md). Brice Dudout has independently checked part of the key card (below).
- The envoy: Michał Kazimierz Ogiński (the hetman) is ruled out (a Bar confederate émigré in 1771-76). Andrzej Ignacy Ogiński (1740-1787) was our inference; issue #5193 names a source: Zofia Zielińska's article in the Polski Słownik Biograficzny has him in Vienna from mid-February to December 1772 (we did not open the article). In No 6 the writer calls the Grand Hetman of Lithuania his kinsman. The book's title gives only "JW. Ogińskim Posłem Polskim w Wiedniu".

## Two whole letters: No 5 and No 6 (29 December 2026)
Contributed by Krzysztof Atlasiewicz (issue #5193, CC BY 4.0), made with an AI model from the AGAD scans, with our key and the context known. Doubtful figures were settled with the sense in view, so it is not a blind test. The held-out figures below stay as they were.

- **Files.** transcription/TX_no5_s164R-s167L.txt and TX_no6_s167R-s168R.txt (the author's), key/key_v5.tsv with KEY_V5_CHANGES.tsv, code/decode_letters.py (ours), reading/decode_no5.tsv and decode_no6.tsv, reading_no*.txt, translation_no*.txt, word_table_no*.tsv, replay.py.
- **Counts.** 2,876 groups, 254 nulls, and every other group has a value. 
- **Second look (30 Dec 2026).** The author went back to scans 165-168 (his comment of 29 Dec on issue #5193). Three words lose their brackets, because the groups give them: Wiersze (1976/1 110 427), nam (357 96) and musisz (1536 425/1). The word at the end of No 5 is oddalać, not "oddalą"; one group y (124) stands before it and is left over, so it stays a hole. On scan 165 "może się sprawdzi" (354 475 407 113 1755 1157/2) is struck out, and the three words are no longer counted. For the four groups with an extra zero he gives scan and line, and one more case from No 21 (s184R: 5005 for 505, zły). Three words are slips of one figure by his account (tego: 275 for 270; przypisano: 373 for 363; wexel: 267 for 467, the weakest); they stay holes. We did not open the scans again.
- **Words.** No 5: 666 of 711; No 6: 453 of 480; together 1119 of 1191 (94.0%). (Until 30 Dec 2026: 666 of 714 and 452 of 480.) Clear words and figures are left out; się counts as the card's sią; y and i are taken together, as are capitals and accents. A word is a hole when any letter differs from the groups, a case ending included (Króla eight times in No 5), or when it stands in brackets. (The review of the issue had 675 of 725 and 439 of 465; that count left out a cipher clause at the head of No 6 and took the ordinals 1o to 11mo as words.)
- **Strokes.** A stroke under the last digit cuts one letter from the end, like the letters a, b, c of the card.
- **Key.** 459-465 are wsza to wszy. On the second copy of card N. 54 we saw był 1015-1016, byłem 1017 and 1019, byle 1020, całość 1021, całować 1022, cechy 1023, cel 1024, cena 1025, cera 1026, ch 1029, chce 1030, chęć 1031, choć 1036, choćby 1037, chociaż 1039, chod 1040, choroba 1041, chorąży 1042, chować 1043, chwila 1046, chyba 1047, chybić 1049. The author had set the first ones from the sense before looking at the card. 1797 rożnie and 1572 naście come from the letters alone.
- **Order of the sheets.** On scan 165 the left sheet is marked 2 and the right one 3, in the same hand, and the text runs on: "annexa, w których / są wyrażone zamysły". So the held-out text T3-1 belongs to No 5 of 23 May 1772 and not to No 17 of 9 September. We looked at the five scans 164 to 168.
- **To whom.** The author reads "J.W.O.S.K." at the foot of both letters and takes it as Jacek Ogrodzki, Grand Secretary of the Crown, named at the same place on No 10 and No 11. We saw J.W.O.S.K. on scans 165 and 166; No 10 and No 11 were not opened. No 5 was received on 6 June (seen on scan 164); our notes had 26 June.
- **Words left over.** Names of continents and provinces (Afryka, Ameryka, Azia, Transilwania) stand between sentences. The author takes them as nulls; the reading keeps them in ( ).

## System (key/key_v1_RULES.md, from the card's "Obserwacye", 454 scan 13)
Letters 44-129, syllables 200-505, words 900-2044, numbers 2400-2462, punctuation 2463-2471, months 2511-2537, days 2624-2631, places 4125-4255, persons 5112-5400, and an Ogiński-only list 540-576. Nulls: any group containing the digit 8, and the fixed ranges 1-43, 130-199, 506-539, 577-899, 2045-2399, 2472-2510, 2538-2623, 2632-4124 and 4256-5111. A letter a, b, c under a group cuts 1, 2, 3 letters from the end. Strokes before a group cut letters from the start (rule coded, strokes not applied in our transcriptions).

## Per-letter figures (strict = S / (S+P+N), nulls excluded; first 120 groups)
| Test | Letter (scan) | Date | Key | First pass (transcriber) | Blind judge | Control J (key / ct shuffles, both seeds) | Result |
|---|---|---|---|---|---|---|---|
| TEST1 A | s221R No 4ta | 28 Apr 1772 | v1 | 69/120 = 57.5% (69/111 = 62.2% non-null) | 60/110 = 54.5% | trigram controls: key 202 & 210, ct 29 & 36; post-hoc J rank 1 | fail |
| TEST1 B | s160R No 3tio | 25 Apr 1772 | v1 | 58/112 = 51.8% (48.3% of 120) | 72/112 = 64.3% | 1 / 1 | fail |
| TEST2 C | s163R No 4 | 12 May 1772 | v2 | 67/109 = 61.5% | 59/109 = 54.1% | 1 / 1 | fail |
| TEST2 D | s164R No 5to | 23 May 1772 | v2 | 48/107 = 44.9% | 44/107 = 41.1% | 1 / 1 | fail |
| TEST2 E | s208R No 8 | 25 May 1774 | v2 | 60/109 = 55.0% | 42/109 = 38.5% | 1 / 7 | fail |
| TEST3 T3-1 | s165R (sheet 3 of No 5) | 23 May 1772 (filed as 9 Sep until 29 Dec 2026) | v3 | 69/107 = 64.5% | 78/107 = 72.9% (72.4% without punctuation) | 1 / 1 | **pass** |
| TEST3 T3-2 | s167R No 6 | 10 Jun 1772 | v3 | 76/108 = 70.4% | 78/108 = 72.2% (70.9% without punctuation) | 1 / 6 | fail (control) |
| TEST3 T3-3 | s285R No 7 p.l.r. | 25 May 1774 | v3 | 0/28 | 0/28 | 5001 / 5001 | fail (French series) |

Pooled figures are shown only for disclosure, not as a result: TEST2 judge 145/325 = 44.6%; TEST3 judge 156/243 = 64.2% (under 65% because of T3-3).

## Forking paths and exposure (all disclosed)
1. TEST1 was run before the word-level control existed. s221R was scored with a character-trigram control fixed in advance, which failed. Statistic B (junctions) was defined after that and is post-hoc. The J control was pre-registered (prereg/CONTROL_PREREG.md, stamped) before s160R was drawn.
2. key_v2 changed one value (1534 może -> moie) after the round 1 judge flagged it. Checked on the key image. The post-judge secondary figure for B (73/112 = 65.2%) is exposed and is not a pass.
3. key_v3 made 58 changes: 46 from a full-size re-read of key page h15 (36 existing entries raised from P to S, 23 of them with a value change, and 10 codes added; corrected 4 Dec 2026 from "42 ... 25 value changes" after the second audit, counted from key/KEY_V3_CHANGES.tsv: 46 + 11 + 1 = 58); 11 promotions from P to S from repeated secured use in letters already seen, including the TEST2 letters (punctuation 2463-2466, Krol, który, [p]rzy, [p]rawo, Warszawa, Kaunitz, Austrya); and 1 from an external key title (Berlin). The 11 promotions are exposed to the spent letters. TEST3 used only unseen letters.
4. TEST2 deviation: the selection rule named s164R as "No 17", but the top layer is a slip of No 5to. That slip was used.
5. TEST3 deviations (prereg/SELECTION_TEST3*.md, stamped before transcription):
   - T3-1: the visible top layer on s165R is a continuation sheet marked "3" pasted over No 17's first page. That sheet was transcribed. (29 Dec 2026: it is sheet 3 of No 5 of 23 May 1772, not part of No 17.)
   - T3-2: the selected 26 Aug letter had 0 visible groups. It was replaced by the slip No 6 on the same scan. The other reading of the rule, s177R No 16, was not used. This was my choice.
6. T3-3 pre-registration gap: the rule did not restrict the 1774 pick to the Polish series, so it drew a French p.l.r. letter that the Polish key cannot fit. The misfit was noted before the letter was opened, and the letter was kept and reported.
7. The transcriber knew the key throughout and recognised repeated formulae (e.g. the "Prześwietne Ministerium" opening on s208R). There is no blind second transcription. The judges saw only decoded values.
8. The 1774 hand B: the upper block of s197R first gave no sense because of misread digits. The glyph rule (an undotted loop is 3, a dotted one is 5) was fixed afterwards from that hand's own anchors and frozen.
9. One AI agent did the transcription, key work, decoding and first-pass ledgers. The three blind judges were separate AI sessions, given decoded values only.
10. Protocol (added 4 Dec 2026, audit of PR #1228, S5): the tests are pre-registered and stamped (`prereg/`, `timestamps/`) but are not in the `tools/holdout` format of README Conventions "Held-out tests are frozen and published before they are measured (27 Nov 2026)": no `verification/MANIFEST_vN.sha256`, no `tools/holdout` run, no `RESULT_vN.json`. TEST3 ran after that rule took effect. The order rests on the stamps and the contributor's record. The next test (key_v4 on fresh letters) is to be run in that format.

## Independent check by Brice Dudout (PR #1228, 4 Dec 2026) and key_v4
- Agreement (an independent check of 21 codes of 1,652, not a check of the reading): he confirms 11 key entries against the card: a 44-47, ą 49-51, b 52-54, c 55-57, d 59-60, ba 200, ca 223, ka 306, ne 360, Duchowni 1133, dziękuię W.K.Mci 1145 (21 codes), plus the Obserwacye null ranges. All 21 codes agree with KEY.tsv (key_v3) and key_v4. Count: 4+3+3+3+2+1+1+1+1+1+1 = 21.
- Card number: the first copy (454 hash 14, scan 13) carries "54" in large figures under the title. The table is card N. 54.
- Second copy: as he pointed out, a second copy of card N. 54 follows the Psarski Spa key in ZbPop 454, at pencil folios 31, 32, 33 and 35 (list positions hash 28-31, i.e. scans 27-30; his image numbers are one off from the list positions). Its Obserwacye repeat the null rules and add "Cyfra kończy się na liczbie 5327". Notes: key/pages/COPY2_NOTES.md.
- key_v4 (key/key_v4.tsv, md5 bc1c53b1ef5359d3e43293e54995e6b8, frozen and stamped 2026-12-03T22:31:07Z) uses the second copy where the first copy was torn or doubtful. 71 changes (key/KEY_V4_CHANGES.tsv): 38 value changes (mostly torn first letters restored on h17, e.g. [p]rzez -> przez, and 1161 "eh" -> "ego", 1307 iałowity -> iadowity, 1775 ? -> Pułk, 1792 [?]yrada -> retyrada, 2026 zęby -> żeby, 1790 [ra]da -> Rada) and 33 status changes. Status counts: v3 S 1256 / P 358 / N 38; v4 S 1325 / P 296 / N 31; total 1652.
- KEY.tsv stays key_v3, the key of the TEST3 figure of record; key_v4 is the current best key. Secondary re-decode only: results/secondary_v4/SECONDARY_v4.md (6 groups in T3-1 and T3-2 change value; no new judge).
- Still open: copy 2 entries 1050-1132 (folios 31-32) not yet compared entry by entry (995-1049 done 29 Dec 2026, key_v5); folio 34 not seen; the 5327 end rule versus copy 1's persons list to 5400.

## Independent audit of PR #1228 (4 Dec 2026): read share and class

A separate, read-only audit session (Claude Opus 5.5, for Malcolm McBratney; AI work, not checked by a person) reran the
TEST3 decodes (3 of 3 identical), the first-pass ledger counts and all eight judge counts from the branch at 9f7d3aa1, all
as filed; control J was not rerun (it needs the Wolne Lektury corpus, not in the repository). Its blocking finding, accepted:

- `fraction_read` 0.729 was the blind judge's strict share on the first 107 non-null groups of one letter (T3-1:
  78/107 = 0.7290). It is not a read share of the target: the book has 323 scans, the README read bar counts words read
  as sense in a reading file, and `reading/READING_T3-1.md` covers only the first 120 groups of T3-1, with guesses and
  holes. So `fraction_read` is now "unknown" (no read share measured), `fraction_read_unit` "words", and the class and
  the documents go from "read in part" to "not read" (key: partial; method unchanged). The 72.9% stays in `validation`
  and in the solution steps.
- One pass in eight: 1 of 8 held-out letters passes. Per letter (strict S / (S+P+N), first 120 groups):
  s221R 60/110 = 54.5%, s160R 72/112 = 64.3%, s163R 59/109 = 54.1%, s164R 44/107 = 41.1%, s208R 42/109 = 38.5%
  (all under 65%); T3-1 78/107 = 72.9% (pass); T3-2 78/108 = 72.2% (fails the control: ciphertext-shuffle rank 6);
  T3-3 0/28 = 0% (French series). Pass count: 1; fail count: 5 + 1 + 1 = 7; 1 + 7 = 8.
- key_v3, the key of TEST3, made 58 changes, 11 of them promotions from use in letters already spent (TEST2 included):
  now stated in `method_basis`.
- Answered on 4 Dec 2026 in a second commit: the Transcription doubts section; the machine paths outside `code/` (Files,
  "Machine paths"); the `tools/holdout` format (Forking paths 10); "independent verification" for a check of 21 codes
  (now worded so in NOTES and the profile); the envoy's identity (marked as an inference). Still open: the control corpus
  outside the repository (Remaining gaps).
- Second audit (4 Dec 2026), blocking: `outcome.parts` still gave extent "partial" for the two Polish series. Extent is
  how much of the text was obtained (`docs/_methods.py`, line 5; profile.schema.json), so both are now "none", in line
  with the class "not read"; the key stays matched (method unchanged).

## Transcription doubts

Whole letters (29 Dec 2026):

- 2005, 2004, 2403 (No 5 sheet 4) and 2027 (No 6 sheet 3) - read: as 205 bo, 204 bi, 243 cze, 227 ci; checked: image, decode, transcription; the zero is clear on the scans, so a slip of the clerk; holes in the count
- 373 (No 5 sheet 1 line 12, No 6 sheet 2 line 13) - read: as 473 za; checked: image, decode, transcription; the 3 is clear on both scans, a slip of the clerk; holes in the count
- 1137 with a stroke (s165R line 27) - read: as 1147, będzie; checked: image, decode, transcription; 1137 stands on the scan; a hole in the count
- 429 (No 6 sheet 1 line 6) - read: 429 szę; checked: image, decode, transcription; the author had 425 sza for rozszarpania, but the scan has a clear 9, as in our first transcription; put back to 429, and the word is a hole
- 452 267 79 (No 6 sheet 2 line 18) - read: [wexel]; checked: image, decode, transcription; the figures stand so on the scan (we-gę-l); a guess of the author
- 1324 followed by 2 (No 6 sheet 1 line 20) - read: iest; checked: image, decode, transcription; the 2 stands apart after a full stop on the scan, perhaps meant to cut two letters
- 11 other figures where the author departs from our first transcriptions (list in issue #5193) - read: as the author; checked: image, decode, transcription; ten looked at on the scans and right (335, 124, 1515, 5161, 189, 365, 1151, 732, 3542, 435); 183 or 143 is a null either way

First transcriptions:

Added 4 Dec 2026 (audit of PR #1228, S2). README Conventions, "Doubtful signs are checked, not carried (20 Nov 2026)".
Count of groups carrying a `?` mark in each whole transcription file, by script (clear words in `{}` and line labels left
out); the tests scored only the first 120 groups.

| file | role | groups | `?` groups |
|---|---|---|---|
| `TX_s221R_v1.txt` | TEST1 A | 125 | 3 |
| `TX_s160R_v1.txt` | TEST1 B | 192 | 4 |
| `TX_s163R_v1.txt` | TEST2 C | 161 | 2 |
| `TX_s164R_v1.txt` | TEST2 D | 129 | 1 |
| `TX_s208R_v1.txt` | TEST2 E (hand B) | 139 | 14 |
| `TX_t3_1_s165R.txt` | TEST3 T3-1 | 135 | 0 |
| `TX_t3_2_s167R.txt` | TEST3 T3-2 | 136 | 1 |
| `TX_t3_3_s285R.txt` | TEST3 T3-3 (hand B) | 87 | 17 |
| `TX_s197R_v1_partial.txt`, `v2_partial` | fit, hand B | 31 | 12, then 5 |
| `TX_s208R_v2_secondary.txt` | post-test secondary | 142 | 7 |

Held-out files: 3 + 4 + 2 + 1 + 14 + 0 + 1 + 17 = 42 `?` groups in 125 + 192 + 161 + 129 + 139 + 135 + 136 + 87 = 1,104
groups.

- 42 `?` groups in the eight held-out Polish and French test files, counts above (hand B worst: 14 on s208R, 17 on s285R) - read: as transcribed, the decoder strips the mark; checked: no second reader on the image, decode only; not settled, the marks stay in the files and can raise or lower a figure
- T3-1 (s165R, the one Polish pass) carries no `?` mark - read: as transcribed; checked: image by the transcriber alone, decode; that is one reader's confidence, not a check, and the transcriber knew the key
- s197R and s208R hand B digits (12 `?` on s197R, then 5; 14 on s208R, then 7 in a post-test secondary only) - read: an undotted loop is 3, a dotted one is 5; checked: image, decode (the glyph rule was fixed from that hand's own anchors and sense returned on s197R); the secondary is not part of the held-out figures
- s221R group A075 - read: as first read; checked: image at 2x, decode; kept (`TX_s221R_A075_NOTE.md`)
- French held-out blocks, groups where the two AI readers disagreed (N?: 61 in s70R, 9 in s76L, 47 in s98R, 9 in s289L) - read: not read, judged N; checked: two independent readers per block (A and B) on crops of the image, decode by the frozen decoder; the groups they disagreed on were not re-read on the image, and s98R's crop is faint
- s70R c01 L1, 2577 (A "2577?", B "25?7") - read: 2577; checked: image, decode ("part"), both transcriptions
- s70R c02 L1/L5, 892, 246 and 4658 (B doubtful, A the same digits) - read: as A; checked: image, decode, both transcriptions
- s70R c03 L3, 126 (A 226, B 126) - read: 126; checked: image, decode, both transcriptions
- s70R c04 L4, 2807 (A 2807, B 2897) - read: 2807; checked: image, decode, both transcriptions
- s70R c04 L5, the interlinear insertion "2322.2828.1" above 2105/2541 (B took it as a line, A omitted it) - read: inserted after 2105 ("matières seulement"); checked: image, decode
- s70R c04 L5, 456 (A 486, B 456) - read: 456; checked: image, decode, both transcriptions
- s70R c05 L3, 598 (A 598, B 596) - read: 598; checked: image, decode, both transcriptions
- s70R c06 L1, 3997 (A "3197?", B "39?97") - read: 3997; checked: image, decode, both transcriptions
- s70R c06 L2, 2761 (A 2261, B 2761) - read: 2761; checked: image, decode, both transcriptions
- s70R c06 L2, the group before 222 (A "821?", B "87?") - read: 841?, doubtful ("conduite"); checked: image, decode; the doubt stays open
- s70R c06 L4, 26 and 146 (A 26/146, B 25/145) - read: 26, 146; checked: image, decode, both transcriptions
- s70R c07 L3, 617 and 106 (A 617?/106, B 6?17/108) - read: 617, 106; checked: image, decode, both transcriptions
- s70R c07 L5, 148 (A 145, B 148) - read: 148; checked: image, decode, both transcriptions

The s70R lines come from `plr/reading/READING_s70R.md` (the adjudication was made by an AI reader on the crops at full scale; no person checked the images).

## Remaining gaps
- No 5 and No 6 of 1772: the bracketed places and the words in { } - blocker: workable; a second look at the scans; [k...], [wexel], oddalać with a group left over, [Czemuż?] and the stretch before "Mimo to" are not settled
- No 5 and No 6: four groups with a zero too many (2005, 2004, 2027, 2403), three with one wrong digit (373 twice, 1137), and 429 for 425 - blocker: workable; seen on the scans: the clerk wrote them so; a clear copy or a second cipher copy could confirm the words
- No 5 and No 6: the doubtful groups were looked at on the scans; the other lines were not compared one by one - blocker: workable; AGAD scans are public
- Polish series: the other letters of 1772 and all of 1774 have no reading; key_v5 has not been tested on fresh letters - blocker: workable; the same key card
- Polish key: 1797 rożnie and 1572 naście not looked at again on the card; entries 1050-1132 and places 4125-4255 of the second copy not compared - blocker: workable; ZbPop 454 scans 27-30
- Hand B (1774) digits are often doubtful: 14 `?` on s208R and 17 on s285R - blocker: workable; a second reader
- French p.l.r. series, blocks s76L, s98R and s289L fail their test and have no reading - blocker: workable; a second key round on training scans
- French p.l.r. series: person codes 6007, 6031, 6133 and words 2221, 2223 have no value - blocker: workable; more of the series
- s70R: one group open (c06 L2 "841?"); the order of the slip and the lower sheet is uncertain - blocker: workable; a second reader
- The cabinet's French cipher card is not located in ZbPop 445-454 - blocker: no-key-material; the ZbPop 453 and 454 French tables were checked at full size on seven scans only
- The clear copies of the time that the unit title implies are not located - blocker: needs-physical-access; AKP, Czartoryski Library, RGADA
- No person has checked the readings or the images (an AI model graded them) - blocker: workable; a reader of Polish with the scans

## Escalation
- [x] siblings: the key cards ZbPop 444-454 were opened, 453 and 454 checked at full size; the other leaves of the book were sampled as held-out and training blocks, and no DECODE record for the book was found in the public search
- [x] clear-pages: none found; the unit title says the letters were deciphered at the time, but no clear copy is in the ZbPop inventory (PRIOR_ART.md row 6)
- [x] known-keys: the Spa and Petersburg keys tried on the 1774 block; ZbPop 445, 448, 450, 452, 453 and 454 tried or searched for the French series, none fits (plr/PRIOR_ART.md row 1)
- [x] print: PRIOR_ART.md and plr/PRIOR_ART.md searched the IH PAN editions, the Bajer edition (announced, not found published) and the web; Tomokiyo's and Lasry's pages gave no hit for this code; an RCIN search gave a bot check, and RGADA, HHStA and the Czartoryski catalogue were not checked
- [x] key-rebuild: KEY_FR_v1 (1,088 codes) recovered from training scans of the French series and frozen before the test; key_v3 and key_v4 rebuilt from the Polish key card
- [x] retry: key_v5 applied to No 5 and No 6 of the Polish series as whole letters (29 Dec 2026); the French key was tested once and waits for new held-out blocks

## Files
transcription/ (frozen transcriptions; freezes and timestamp tokens in timestamps/), key/ (KEY.tsv = key_v3; earlier versions, change lists, key-page transcriptions and notes), code/ (decoder, control, scorer; portable/ re-runs TEST3), results/ (ledgers, controls, fit tests), judge/round1-3 (packets and judge outputs), prereg/, reading/READING_T3-1.md, PRIOR_ART.md, IMAGE_ACCESS.md, RUN_RECORD.tsv, profile.json.

### Machine paths

Added 4 Dec 2026 (audit of PR #1228, S3). `code/*.py` keep the working paths as run, as `code/README.md` declares;
`code/portable/` runs from the folder. Outside `code/`, `PRIOR_ART.md` line 8 no longer gives a local path. The rest are
frozen (hash in the stamp named) and keep the path, because an edit would break the hash:

| file | line | stamp | the path means |
|---|---|---|---|
| `key/pages/key_h17_NOTES.md` | 3 | `timestamps/keypages_stamp_h17` | `dl454/h17.jpg`: ZbPop 454 image at list position 17 of `hashes454.txt` (photo hash 666457e5...) |
| `key/pages/key_h19_NOTES.md` | 3 | `timestamps/keypages_stamp_h19` | `dl454/h19.jpg`: list position 19 of `hashes454.txt` (photo hash 46b9562e...) |
| `results/fits/RESULT_SPA_s197.md` | 1 | `timestamps/result_s197_spa` | the Spa key v2 file of ogrodzki1774 (md5 given on the same line) |
| `results/test1/SECONDARY_v2.md` | 5 | `timestamps/result_postjudge_v2` | the round 1 judge output, filed as `judge/round1/out/` |
| `results/test1/controlJ.py`, `runJ_s160.py` | 3, 9; 2, 6 | `result_s160` (and `stamp_prereg`, `stamp_prereg2` for controlJ.py) | declared in `code/README.md` |

DECODE: no record for ZbPop 317 or 454 found in the public search. A queue entry (new record: cipher book plus key card) is left for the maintainers.

## French p.l.r. series: key recovered (plr/)

Added 5 Dec 2026, contributed by Malcolm McBratney (AI work: Claude running AI readers, solvers and judges; not checked by a person).

- **Result.** Under PREREG_H1 (plr/freeze/freeze1), the single blind test of the frozen key passes on 1 of 4 held-out blocks.

| Held-out block | Strict (blind judge) | J | J rank, seed 20261112 / 7 | Gate |
|---|---|---|---|---|
| s70R (No 32, 8 Aug 1772) | 112/120 = 93.3% | 1.000 | 1 / 1 | pass |
| s76L | 95/120 = 79.2% | 0.989 | 246 / 285 | fail (J) |
| s98R (No 40, 28 Sep 1772) | 71/120 = 59.2% | 0.987 | 189 / 228 | fail |
| s289L (1774) | 74/120 = 61.7% | 0.976 | 2335 / 2394 | fail |

- **Order (GitHub time, #1023).** Prereg 7430470102; D2 and D3 7431883677; key freeze and D4 7433932560 (07:10:17Z); result 7434015055 (07:16:41Z). Each folder under plr/freeze/ and plr/test_h1/ carries SHA256SUMS and RFC 3161 tokens (FreeTSA, Sectigo) plus an OpenTimestamps proof.
- **Key.** plr/freeze/freeze6/KEY_FR_v1.tsv, 1,088 codes, each S or P with its source; decoder dec.py. One-part code: 10-67 letters, 101-198 syllables, 199-216 Polish-name syllables, 401-456 numbers, 475-484 months, 500-999 and 2000-3299 one alphabetical word list, 5000-5139 places, 6000-6135 persons. A digit n after a word code strikes the word's last n letters. Codes ending in 0, and the bands in dec.py, are nulls.
- **How it was built.** Training scans only (held-out scans 70, 76, 90-101 and 289 excluded whole). AI readers (plr/transcription_train/), then audited AI solver rounds. The No I word list (ZbPop 453) was used as a crib on training data. Values supplied from history rather than read (464 and surnames at 6007, 6031, 6105, 6133) were removed before the freeze.
- **Forking paths, disclosed.** Four departures (D1-D4), each posted before the step it changes. The J ceiling (rank 1 needs almost every decoded letter in a lexicon word) was stated in D4 before the test. Training-control J ranks at a pilot seed were 610, 5, 1 and 181.
- **Reading.** The passing block builds sentences ("je connois trop la façon de penser généreuse de l'Impératrice-Reine ... pour vouloir s'approprier cet argent"). Only the 120-entry window is judged; no read share is measured (fraction_read stays "unknown").
- **s70R reading (plr/reading/).** Reading written after the H1 test was scored (Malcolm, 5 Dec 2026), so it carries no test weight. Made from the s70R crops viewed at full scale, on an adjudicated transcription (reader B, with 13 doubts settled on the image and listed in READING_s70R.md); French reading with supplied letters and context values marked, and an English translation. s76L, s98R and s289L were not viewed this way.
- **Machine paths.** plr/freeze/freeze3/audit_runs.py and match_tables.tar keep the working paths as run; they are frozen under the freeze3 stamp, and an edit would break the hash.

## Maintainer review (round 7, 4 Dec 2026)
Claude (AI agent) for Daniel Bourdeau, maintainer review (round 7), PR #1245. Checked: the round-6 filing of s163R, s164R and
s208R as "not read" and the Status line are kept; `fraction_read` is "unknown"; 1 + 5 + 1 + 1 = 8 letters. The PR files the
other five letters and the class as "not read" too (extent "none" on the two Polish series); accepted, because no letter has
a reading that builds sentences (only T3-1 passes the judge, and its reading file covers 120 groups with holes).

## Maintainer review (round 11, 5 Dec 2026)
Claude (AI agent) for Daniel Bourdeau, maintainer review (round 11), PRs #1294 and #1295 (integrated in number order, one author commit each). Checked: only targets/oginski1772 is touched; the French part is a separate pre-registered test (frozen key, #1023 order); the s70R reading is grade B (coherent in outline, many holes and context guesses, written after the test), document state "read in part". `outcome.class` is "read in part" for the French p.l.r. s70R alone; the Polish series stays not read and fraction_read stays "unknown". `outcome.method` now names the part that reads (key recovered from ciphertext-only; the ZbPop 453 word list was a disclosed crib on training data). Whether the key counts as ciphertext-only despite that crib is for the paper's reviewers. No person has checked the images.
