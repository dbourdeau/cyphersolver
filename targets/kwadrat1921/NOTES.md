# A demobilisation telegram for Kremenchug

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

On 16 December 1921 at 06.00 RAK sent radio 681 to 6 PB. The Kiev Military District staff lists demobilised men for boarding at Kremenchug station in December. The list includes specialists, cavalrymen, militia personnel and escort detachments. The signature block gives Седачев and Самодуров. The four-figure address, exact classes of birth, days and filing number remain uncertain. The reading is partial.

Read [the Russian](681-ru.md) alongside [the translation](681-en.md). [The transcription](681.txt) places the three receptions side by side, once per transmitted field. [The raw decryption](681-raw.tsv) gives the output for the edited column and for each copy before word division. The day, month and hour in the heading are clear. The date inside the cipher is a separate question.

## Intercepts and contemporary work

The Central Military Archive of the Military Historical Bureau in Warsaw (CAW-WBH) holds these Division II intercepts. Page numbers refer to the WBH PDFs, counting from one.

- [I.301.8.664/3, pp. 72–73](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=72). Start below the blue rule. Fields 1–95, then 96–118.
- [The Lwów typescript, p. 86](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=86) continues backwards on p. 85 after field 37. The circled 6 PB has the pencil note “Charków!”.
- [The shorter copy, pp. 70–71](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=70) jumps from field 84 to 115. Its 88 fields are aligned with the other two copies. The announced count is 141. I count 16 address groups and 118 six-digit fields on each longer copy. I cannot reconcile the heading and have supplied no extra groups.
- [I.301.8.664/4, pp. 7–8, 14, 25 and 29](https://web.archive.org/web/20200703144208id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=7) supply the Polish Cipher Bureau’s interlinear Russian glosses on other telegrams. The Bureau deciphered radio 607 in 1921. On [664/3 p. 140](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=140) even sections V and VI have Russian under the groups. I found no such text for 681. See [the survey and its limits](PRIOR_ART.md).

## How the table was built

**Key recovered based on adjacent plaintext.** The Bureau gives the arithmetic and a partial square on [664/3 p. 53](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=53). In abcdef subtract af from bc and de, separately in each decimal place, wrapping at zero. Thus 137776 gives 37 minus 16 and 77 minus 16, or 21 61, ки. Several different pairs can stand for the same letter.

[gloss.txt](gloss.txt) records the source fields with their interlinears by page and strip. A question mark withholds a doubtful digit or letter and a dash marks cancellation. For each resolved pair take a strict majority with at least two votes. [key.tsv](key.tsv) shows all votes for each adopted value. C marks this rule. H marks a value taken directly from the historical square. The first pass gave 57 entries. The square adds 16 в, 18 ь, 32 ю, 43 a number, 52 л and 74 х. It also corrects 19 to ц. The two votes for н both come from the same group 670701 at 14.10.6. The square's ц gives красноармеицев, милиционеров and станции. I retained 670701 in the evidence.

The resulting 63 entries reproduce 142 of 155 marked positions on [664/4 p. 9](https://web.archive.org/web/20200703144208id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=9), with 148 values emitted. This retrospective check uses [control.txt](control.txt), excluded from the vote.

## Transcription doubts

The first seven entries correct the initial cursive transcription against a blind internal reading and the typescript. The remaining disagreements are visible in the individual columns. For the six-figure groups I used the majority of the three copies. Where the short copy has a gap I used the typescript to break ties. A dot below means an unvalued pair. The group numbers start after Kwadrat.

- 755300 (p. 72, field 74) - read: 753700; checked: image, decode, transcription; the second reading and p. 85 agree, giving 1·.
- 450610 (p. 72, field 89) - read: 430610; checked: image, decode, transcription; the second reading and p. 85 agree, giving ек.
- 455516 (p. 73, field 100) - read: 435516; checked: image, decode, transcription; the second reading and p. 85 agree, giving на.
- 180295 (p. 73, field 101) - read: 170295; checked: image, decode, transcription; the second reading and p. 85 agree, giving чм.
- 124134 (p. 73, field 102) - read: 174134; checked: image, decode, transcription; the second reading and p. 85 agree, giving об.
- 013611 (p. 73, field 111) - read: 017611; checked: image, decode, transcription; the second reading and p. 85 agree, giving во.
- 283593 (p. 73, field 118) - read: 283393; checked: image, decode, transcription; the second reading and p. 85 agree, giving ов.
- 420707 (field 3) - read: 420717; checked: image, decode, transcription; p. 72 has 420707 (1я), p. 86 has 420717 (1·), p. 70 has 420717 (1·).
- 323785 (field 4) - read: 323185; checked: image, decode, transcription; p. 72 has 323785 (·#), p. 86 has 323185 (·1), p. 70 has 323185 (·1).
- 174134 (field 13) - read: 174134; checked: image, decode, transcription; p. 72 has 174134 (об), p. 86 has 170134 (яб), p. 70 has 174134 (об).
- 125045 (field 20) - read: 125045; checked: image, decode, transcription; p. 72 has 125045 (сн), p. 86 has 125045 (сн), p. 70 has 925045 (жц).
- 574651 (field 22) - read: 574651; checked: image, decode, transcription; p. 72 has 574651 (рм), p. 86 has 574651 (рм), p. 70 has 594651 (#м).
- 873263 (field 26) - read: 883263; checked: image, decode, transcription; p. 72 has 873263 (е#), p. 86 has 883263 (·#), p. 70 has 883263 (·#).
- 272472 (field 28) - read: 282462; checked: image, decode, transcription; p. 72 has 272472 (·у), p. 86 has 282462 (од), p. 70 has 282462 (од).
- 016609 (field 31) - read: 016609; checked: image, decode, transcription; p. 72 has 016609 (ти), p. 86 has 016609 (ти), p. 70 has 086609 (ми).
- 512611 (field 33) - read: 512611; checked: image, decode, transcription; p. 72 has 512611 (ис), p. 86 has 512611 (ис), p. 70 has 572611 (кс).
- 204333 (field 44) - read: 204333; checked: image, decode, transcription; p. 72 has 204333 (ис), p. 85 has 204333 (ис), p. 70 has 204332 (з·).
- 883363 (field 47) - read: 883263; checked: image, decode, transcription; p. 72 has 883363 (·ж), p. 85 has 883263 (·#), p. 70 has 883263 (·#).
- 567541 (field 54) - read: 567341; checked: image, decode, transcription; p. 72 has 567541 (в·), p. 85 has 567341 (в1), p. 70 has 567341 (в1).
- 6?5830 (field 60) - read: 675830; checked: image, decode, transcription; p. 72 has 6?5830 (·р), p. 85 has 675830 (ар), p. 70 has 675830 (ар).
- 748954 (field 68) - read: 748954; checked: image, decode, transcription; p. 72 has 748954 (хк), p. 85 has 748954 (хк), p. 70 has 248954 (дш).
- 127247 (field 76) - read: 127247; checked: image, decode, transcription; p. 72 has 127247 (ст), p. 85 has 127247 (ст), p. 70 has 927247 (ж·).
- ?24765 (field 78) - read: 124765; checked: image, decode, transcription; p. 72 has ?24765 (··), p. 85 has 124765 (ци), p. 70 has 124765 (ци).
- 103794 (field 82) - read: 103794; checked: image, decode, transcription; p. 72 has 103794 (нч), p. 85 has 103794 (нч), p. 70 has 903794 (цв).
- 1362?5 (field 106) - read: 136215; checked: image, decode, transcription; p. 73 has 1362?5 (к·), p. 85 has 136215 (кв).
- 895322 (field 113) - read: 795322; checked: image, decode, transcription; p. 73 has 895322 (··), p. 85 has 795322 (ро).
- 249484 (field 117) - read: 249474; checked: image, decode, transcription; p. 73 has 249484 (уд), p. 85 has 249474 (ур), p. 71 has 249474 (ур).
- o?o and 1696/o (pp. 72–73) - read: o?o and 1696/o; checked: image, decode, transcription; clear service text. The middle sign remains uncertain. Pages 71 and 85 give 1696/ch.
- 6771 (p. 72, address group 8) - read: 6771; checked: image, decode, transcription; pp. 70 and 86 give 6371. The address remains in the base copy's spelling. No address key settles the difference.
- Small raised figures (pp. 85–86, including field 26) - read: 8; checked: image, decode, transcription; compare the repeated 883263 at fields 26, 36, 47, 55 and 72 and the pen copies.
- Crossed starts (p. 85 before field 83 and p. 72 before field 92) - read: cancelled; checked: image, decode, transcription; the parallel lines continue in register without them.
- 00 and 43 (664/3 p. 53, square) - read: 00 open, 43 number; checked: image, decode; the annotations appear to say “8? lub 9” and “liczba”. The marks do not establish an exact digit.
- 44 (664/3 p. 53, square) - read: а in the replay; checked: image, decode; the square allows а or е and the three votes give а. Ки[е]в requires the second choice.

## Reading and measurement

The sequence 83 00 43 00 followed by года suggests a birth year. Taking 83 as 1, 00 as 8 and 43 as 9 yields 1898. The longer patterns would then put 98 between years. The dateline would need it between day, month and year as well. The marks in the square allow this interpretation but leave alternatives. The second boarding day ends with 81, normally и. The calendar and rank expansions are editorial.

[words.tsv](words.tsv) aligns the raw output to all 35 body words, including numbers and unread matter. A range or date counts once. Every repair or inferred word counts as a hole, including the titles where repaired. Spelling with и for й is retained. The address adds 16 estimated holes, one for each separate code group. This gives 18 unchanged words out of 51, or 35.3%. The address word count could change with a codebook. The repository replay counts positions with assigned values separately and ignores some bracketed digits. Its percentage has a different denominator.

## Remaining gaps

- Four-figure address - blocker: no-key-material; marginal equivalents on other wires do not supply a table for this address.
- Place, dateline and boarding clause - blocker: needs-physical-access; all copies give киав and гоадсадка. Only a different original or a clear copy could settle the intended form of this passage.
- Cohorts, ranges, dates and serial - blocker: open-codes; 00 and 43 are only partly glossed. No secure values for 34, 98, 62, 20, 97, 96 or 75. No clear schedule fixes the dates.
- Occupations and closing - blocker: too-short; no copy resolves спетиалистов or the extra и in the cavalry word. Pair 01 in дро·ь is open. Neither form of field 113 repairs the title before Самодуров, and p. 71 lacks that passage.

## Escalation

- [x] siblings — Compared the interlinears in 664/4 and both receptions of radio 680 on 664/3 pp. 79–80. Its related list and closing support the wording. The middle differs. It failed a separate whole-text refit test and is excluded.
- [x] clear-pages — Compared the register on 664/3 p. 67, receipts and marginalia, and looked for detached translations throughout both PDFs. The reference to Kremenchug on 664/4 p. 39 belongs to a November message.
- [x] known-keys — Checked the catalogue and the Bureau's p. 53 square. Catalogue 6982 has a different date, heading and groups. I located no other complete key for this traffic or its addresses.
- [x] print — Searched Polish and Russian publications, including Nowik and Pepłoński. The full text of Nowik II and some battle volumes was inaccessible. See PRIOR_ART.md.
- [x] key-rebuild — Rebuilt the table from five pages and the square, retained conflicting votes and checked a sixth page separately.
- [x] retry — Rechecked the full-size figures on all three copies, corrected seven cursive readings, collated and replayed again. The gaps above survived.

## Reproduction and credits

Run from the repository root with Python 3.10 or later.

~~~sh
python targets/kwadrat1921/replay.py
python docs/_replay.py kwadrat1921 --check
python targets/kwadrat1921/validate_ru.py --json
python targets/kwadrat1921/validate_ru.py --control
~~~

The first command checks input hashes, keys, raw columns, word spans, counts and validation input. The second uses the ASCII letter escapes adapted from trud1920, with additional escapes for digits. The unconverted Russian in the first command controls the word count.

The plain docs/_validate.py command has no Russian model registered. The last two commands run its validator with a Cyrillic alphabet and the Russian Wikipedia text in [stomoniakov1921](../stomoniakov1921/ru_wiki_corpus.txt.gz), credited to Wikipedia contributors and to tttzqw / Gemini 4 Carbon for the corpus in that target. The adapter folds ё to е, й to и and ъ to ь. It leaves scoring, shuffling, refits, seed and thresholds unchanged. All 252 positions enter validation.tsv. The 64 nonletters or gaps break the stream. The 188 assigned letters yield 157 overlapping four-letter sequences. The reading scores −2.762 against a best random key of −4.839 and best shuffled refit of −3.351. Six refits give limited resolution. The fake control fails. Selection and collation were retrospective. These tests cannot establish the dates or priority.

AI disclosure. OpenAI Codex transcribed and collated the images, reconstructed the table, read and translated the text, and wrote the tests. Google Gemini supplied a blind transcription and internal review. Model reviews were internal. Craig Vander Galien reviewed the reading.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Lwów, CAW-WBH, I.301.8.664/3, p. 136, 20 November 1921](https://www.ww1ciphers.com/m/2927) (his count: 50 of 87 (partially deciphered)). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
- [Lwów, CAW-WBH, I.301.8.664/3, p. 55, 19 November 1921](https://www.ww1ciphers.com/m/2919) (his count: 139 of 155 (partially deciphered)). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.664/3, p. 72, 16 December 1921](https://www.ww1ciphers.com/m/2920). 77% of the words of his text stand without brackets. Our own key on our own transcription gives 51% letter for letter. State kept: his record covers another part of the document, or cuts it differently.
