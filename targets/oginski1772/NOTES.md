# oginski1772: Ogiński's cipher despatches from Vienna, 1772-1774 (AGAD Zbiór Popielów 317)

Status: no write-up (contributed folder; the maintainers write the page and their own review)

AGAD Warsaw, Zbiór Popielów 1/12/0/-/317, "Zbiór samych cyffer iuż decyfrowanych listów do korrespondencyi z JW. Ogińskim Posłem Polskim w Wiedniu należących", 1772-1774. A bound folio book of 323 scans: the cipher texts of the Polish envoy's despatches from Vienna in the First Partition years, with pasted slips lying over one another.

Outcome method: read after matching with key from external sources (the cabinet's own key card, ZbPop 454). Extent: partial. One held-out letter of eight tested meets the pre-registered bar.

## Bottom line
- Key: ZbPop 454 scan 13, "Cyfra z Dworem, z JmPanem Ogińskim w Wiedniu y z JmPanem Burzyńskim w Angliy y Hollandyi", with its tables on scans 14-21 (a partial second copy on scans 19-21). A one-part Polish code of 1,652 entries in key/KEY.tsv (key_v3), each with its evidence.
- It fits the Polish series of the book ("Prześwietne Ministerium", p.l.m.), 1772 and 1774. It does not fit the French "p.l.r." series (letters to the King); that key was not found in ZbPop 445-454.
- Held-out result of record (blind AI judge, strict): TEST3 letter T3-1 (scan 165R) 78/107 = 72.9%, controls rank 1 in all four runs: passes. Every other held-out letter failed (table below).
- No person has checked the transcription, the key or the reading (HUMAN_CHECK.md).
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

## Remaining gaps
- The French p.l.r. series (scans ~4-158, 285-294) has no key. The French tables in ZbPop 453/454 were checked at full size on seven scans and as thumbnails on the rest. Blocker: key not found.
- Key: 358 P and 38 N entries. Pages h16-h18 rest on one copy; the card's fold is torn on h17. Blocker: no second copy.
- The contemporary clear copies implied by the unit title are not located. Blocker: archive search outside the scans (AKP, Czartoryski Library).
- No person has checked anything. Image login test not done.
- Hand B (1774) digits are often doubtful.

## Escalation
- Done: sibling key cards (ZbPop 444-454 and 453 checked), the Spa and Petersburg keys tried, key re-read at full size, three held-out rounds.
- Next: a blind second transcription of T3-1 and T3-2; a human check by Malcolm McBratney; locate the cabinet's clear copies; search other AGAD fonds for the French p.l.r. key.

## Files
transcription/ (frozen transcriptions; freezes and timestamp tokens in timestamps/), key/ (KEY.tsv = key_v3; earlier versions, change lists, key-page transcriptions and notes), code/ (decoder, control, scorer; portable/ re-runs TEST3), results/ (ledgers, controls, fit tests), judge/round1-3 (packets and judge outputs), prereg/, reading/READING_T3-1.md, PRIOR_ART.md, IMAGE_ACCESS.md, RUN_RECORD.tsv, profile.json.

DECODE: no record for ZbPop 317 or 454 found in the public search. A queue entry (new record: cipher book plus key card) is left for the maintainers.
