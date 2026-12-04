# oginski1772: Ogiński's cipher despatches from Vienna, 1772-1774 (AGAD Zbiór Popielów 317)

Status: no write-up (contributed folder; the maintainers write the page and their own review)

AGAD Warsaw, Zbiór Popielów 1/12/0/-/317, "Zbiór samych cyffer iuż decyfrowanych listów do korrespondencyi z JW. Ogińskim Posłem Polskim w Wiedniu należących", 1772-1774. A bound folio book of 323 scans: the cipher texts of the Polish envoy's despatches from Vienna in the First Partition years, with pasted slips lying over one another.

**Held-out result: 1 of 8 letters passes (T3-1, 78/107 = 72.9%). Seven fail.** Outcome method: read after matching with key from external sources (the cabinet's own key card, ZbPop 454; the method of the key). Extent: the text does not read yet (class "not read" since 4 Dec 2026, was "read in part"): no letter has a reading that builds sentences at the bar, and no read share has been measured (fraction_read "unknown"; the 0.729 filed before was T3-1's judge share on 107 groups).

## Bottom line
- Key: ZbPop 454 scan 13, "Cyfra z Dworem, z JmPanem Ogińskim w Wiedniu y z JmPanem Burzyńskim w Angliy y Hollandyi", with its tables on scans 14-21 (a partial second copy on scans 19-21). A one-part Polish code of 1,652 entries in key/KEY.tsv (key_v3), each with its evidence.
- It fits the Polish series of the book ("Prześwietne Ministerium", p.l.m.), 1772 and 1774. It does not fit the French "p.l.r." series (letters to the King); that key was not found in ZbPop 445-454.
- Held-out result of record (blind AI judge, strict): **1 of 8 held-out letters passes**: TEST3 letter T3-1 (scan 165R) 78/107 = 72.9%, controls rank 1 in all four runs. The other seven fail: five under the 65% line, T3-2 on its ciphertext-shuffle control, T3-3 a French-series letter (table below).
- No person has checked the transcription, the key or the reading (HUMAN_CHECK.md). Brice Dudout has independently checked part of the key card (below).
- The envoy: Michał Kazimierz Ogiński (the hetman) is ruled out (a Bar confederate émigré in 1771-76). The envoy was most probably Andrzej Ignacy Ogiński (1740-1787). Not confirmed from a source.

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
| TEST3 T3-1 | s165R (sheet "3" of No 17) | 9 Sep 1772 | v3 | 69/107 = 64.5% | 78/107 = 72.9% (72.4% without punctuation) | 1 / 1 | **pass** |
| TEST3 T3-2 | s167R No 6 | 10 Jun 1772 | v3 | 76/108 = 70.4% | 78/108 = 72.2% (70.9% without punctuation) | 1 / 6 | fail (control) |
| TEST3 T3-3 | s285R No 7 p.l.r. | 25 May 1774 | v3 | 0/28 | 0/28 | 5001 / 5001 | fail (French series) |

Pooled figures are shown only for disclosure, not as a result: TEST2 judge 145/325 = 44.6%; TEST3 judge 156/243 = 64.2% (under 65% because of T3-3).

## Forking paths and exposure (all disclosed)
1. TEST1 was run before the word-level control existed. s221R was scored with a character-trigram control fixed in advance, which failed. Statistic B (junctions) was defined after that and is post-hoc. The J control was pre-registered (prereg/CONTROL_PREREG.md, stamped) before s160R was drawn.
2. key_v2 changed one value (1534 może -> moie) after the round 1 judge flagged it. Checked on the key image. The post-judge secondary figure for B (73/112 = 65.2%) is exposed and is not a pass.
3. key_v3 made 58 changes: 42 entries confirmed or corrected by a full-size re-read of key page h15, with 25 value changes and 10 codes added; 11 promotions from P to S from repeated secured use in letters already seen, including the TEST2 letters (punctuation 2463-2466, Krol, który, [p]rzy, [p]rawo, Warszawa, Kaunitz, Austrya); and 1 from an external key title (Berlin). The 11 promotions are exposed to the spent letters. TEST3 used only unseen letters.
4. TEST2 deviation: the selection rule named s164R as "No 17", but the top layer is a slip of No 5to. That slip was used.
5. TEST3 deviations (prereg/SELECTION_TEST3*.md, stamped before transcription):
   - T3-1: the visible top layer on s165R is a continuation sheet marked "3" pasted over No 17's first page. That sheet was transcribed.
   - T3-2: the selected 26 Aug letter had 0 visible groups. It was replaced by the slip No 6 on the same scan. The other reading of the rule, s177R No 16, was not used. This was my choice.
6. T3-3 pre-registration gap: the rule did not restrict the 1774 pick to the Polish series, so it drew a French p.l.r. letter that the Polish key cannot fit. The misfit was noted before the letter was opened, and the letter was kept and reported.
7. The transcriber knew the key throughout and recognised repeated formulae (e.g. the "Prześwietne Ministerium" opening on s208R). There is no blind second transcription. The judges saw only decoded values.
8. The 1774 hand B: the upper block of s197R first gave no sense because of misread digits. The glyph rule (an undotted loop is 3, a dotted one is 5) was fixed afterwards from that hand's own anchors and frozen.
9. One AI agent did the transcription, key work, decoding and first-pass ledgers. The three blind judges were separate AI sessions, given decoded values only.

## Independent check by Brice Dudout (PR #1228, 4 Dec 2026) and key_v4
- Agreement: he confirms 11 key entries against the card: a 44-47, ą 49-51, b 52-54, c 55-57, d 59-60, ba 200, ca 223, ka 306, ne 360, Duchowni 1133, dziękuię W.K.Mci 1145 (21 codes), plus the Obserwacye null ranges. All 21 codes agree with KEY.tsv (key_v3) and key_v4. Count: 4+3+3+3+2+1+1+1+1+1+1 = 21.
- Card number: the first copy (454 hash 14, scan 13) carries "54" in large figures under the title. The table is card N. 54.
- Second copy: as he pointed out, a second copy of card N. 54 follows the Psarski Spa key in ZbPop 454, at pencil folios 31, 32, 33 and 35 (list positions hash 28-31, i.e. scans 27-30; his image numbers are one off from the list positions). Its Obserwacye repeat the null rules and add "Cyfra kończy się na liczbie 5327". Notes: key/pages/COPY2_NOTES.md.
- key_v4 (key/key_v4.tsv, md5 bc1c53b1ef5359d3e43293e54995e6b8, frozen and stamped 2026-12-03T22:31:07Z) uses the second copy where the first copy was torn or doubtful. 71 changes (key/KEY_V4_CHANGES.tsv): 38 value changes (mostly torn first letters restored on h17, e.g. [p]rzez -> przez, and 1161 "eh" -> "ego", 1307 iałowity -> iadowity, 1775 ? -> Pułk, 1792 [?]yrada -> retyrada, 2026 zęby -> żeby, 1790 [ra]da -> Rada) and 33 status changes. Status counts: v3 S 1256 / P 358 / N 38; v4 S 1325 / P 296 / N 31; total 1652.
- KEY.tsv stays key_v3, the key of the TEST3 figure of record; key_v4 is the current best key. Secondary re-decode only: results/secondary_v4/SECONDARY_v4.md (6 groups in T3-1 and T3-2 change value; no new judge).
- Still open: copy 2 entries 995-1132 (folios 31-32) not yet compared entry by entry; folio 34 not seen; the 5327 end rule versus copy 1's persons list to 5400.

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
- Not yet answered from the same audit (left open here): no `## Transcription doubts` section; machine paths outside
  `code/`; the control corpus outside the repository; the held-out tests not in the `tools/holdout` format of 27 Nov 2026;
  "independent verification" for a check of 21 codes; the envoy's identity not sourced.

## Remaining gaps
- No reading that builds sentences, so no read share (fraction_read "unknown"); 7 of 8 held-out letters fail. Blocker: none (blind second transcription of T3-1 and T3-2, key_v4 on fresh held-out letters, then a reading counted by words).
- The French p.l.r. series (scans ~4-158, 285-294) has no key. The French tables in ZbPop 453/454 were checked at full size on seven scans and as thumbnails on the rest. Blocker: key not found.
- Key: key_v4 has 296 P and 31 N entries. The second copy (folios 31-35) now covers the torn fold and 1133-1350; 995-1132 and places 4125-4255 are not yet compared against it.
- The contemporary clear copies implied by the unit title are not located. Blocker: archive search outside the scans (AKP, Czartoryski Library).
- No person has checked anything. Image login test not done.
- Hand B (1774) digits are often doubtful.

## Escalation
- Done: sibling key cards (ZbPop 444-454 and 453 checked), the Spa and Petersburg keys tried, key re-read at full size, three held-out rounds.
- Next: a blind second transcription of T3-1 and T3-2; a human check by Malcolm McBratney; locate the cabinet's clear copies; search other AGAD fonds for the French p.l.r. key.

## Files
transcription/ (frozen transcriptions; freezes and timestamp tokens in timestamps/), key/ (KEY.tsv = key_v3; earlier versions, change lists, key-page transcriptions and notes), code/ (decoder, control, scorer; portable/ re-runs TEST3), results/ (ledgers, controls, fit tests), judge/round1-3 (packets and judge outputs), prereg/, reading/READING_T3-1.md, PRIOR_ART.md, IMAGE_ACCESS.md, RUN_RECORD.tsv, profile.json.

DECODE: no record for ZbPop 317 or 454 found in the public search. A queue entry (new record: cipher book plus key card) is left for the maintainers.
