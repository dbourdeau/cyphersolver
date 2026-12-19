# Qing telegram 331: Liu Yulin and the Opium Commission delegates (Shanghai) to the Foreign Ministry, 26 February 1909 (catalogue 7153)

First Historical Archives of China, Shanghai International Opium Commission papers, published in facsimile in
*晚清國際會議檔案* (Guangling shushe, 2008), vol. 7, item 138, pp. 3843-3845: receiving docket (p. 3843) and two
Imperial Chinese Telegraph Administration forms marked 331 (pp. 3844-3845). Public PDF on Wikimedia Commons
(`SSID-12447211_晚清國際會議檔案_7_part_07.pdf`, PDF pp. 6-8). Catalogue 7153 (vetted 8 Dec 2026, "open"); also held in
`research/sweep_2026-12-07_500_qing_shanghai_followup/held_candidates.json` (same telegram, rougher transcription).

Shanghai, "7/2" [Xuantong 1, 2nd month, 7th day = 26 Feb 1909], given in 4.30 pm, to 外務部 Peking. The docket:
第三三一號 申(?)海寄來一等電報錄呈 / 會議禁煙劉玉麟等 / 外務部衙門鈞鑒 / 宣統元年二月初七日午十二鐘廿分 外務部官電局謹識,
with a cursive summary (below). Edition caption: 為禁煙會議已畢俟美國會員到京請慰勞事（電碼）.

## Result

Key recovered from adjacent plaintext. The body is in the 洪 book, the Foreign Ministry's code book of 1902 (book
marker 洪 = 3163 in clear after the address). The same delegates sent a 洪 telegram to the Liangjiang viceroy Duanfang
the same day, and its decode is filed next to ours (item 139, a 督院電報 form of the viceroy's office, written out on receipt). Our body
repeats item 139's list of China's three proposals word for word, which fixes 50 groups; the delegates' clear letter
of the 10th day (item 143) and the docket summary fix about 25 more. The book turns out to be a one-part code in
radical order (stroke count within each radical rises with the code), so code position narrows the rest.

**Read in part: 89 of 118 body groups read (75.4%)** by the read bar (README Conventions, 19 Nov 2026: a probable
value is a hole), after the 10 Dec 2026 review: 76 fixed by a parallel text, 10 probable values confirmed by the
independent key from catalogue 7150 (Andrew Beling, PR #1682; section "Second key" below) and 3 values taken from it;
24 groups are probable from context and code position (holes, `{x}` in the reading) and 5 are open. The write-up of
9 Dec counted 113 of 118 (95.8%, class read), with the 38 probable groups as read; that was against the rule.
Full reading in `reading.md`, decode in `decryption.txt` (`decode.py` from `key.tsv` and `transcription.txt`).

> 各國陸續提議，共計決議九款。{麟}等[…]{稟}{承}{堂}{憲}[…]{示}，擇要提議之三款：一、各租界禁止烟館；二、各租界禁售參入嗎啡鴉片丸藥；三、公定私販嗎啡及打針科罰律{例}。均經允從。明日會事告竣。[…]次美主席布倫德{盡}{力}贊助，現將到{京}，{接}見{時}請慰勞，以答{其}{意}。先陳大略，[…]{代}{回}{堂}。{餘}{俟}{彙}{案}{報}告。{玉}{麟}等[…]。

The countries made their proposals; nine articles were resolved. Following the Ministry's instructions the delegates
proposed three (opium dens banned in the settlements; sale of morphine-laced opium pills banned there; joint penal
statutes against smuggling morphine and syringes); all were accepted. The conference ends tomorrow. The American
president Brent gave his full help and is now on his way to Peking: please receive him with appreciation. Fuller report to follow.

## Steps (9 Dec 2026)

1. Transcription from the facsimile (renders at 150-500 dpi of PDF pp. 6-8): address 外務部丞參堂均鑒 and marker 洪
   in public code, 118 body groups, "Seal". Two struck lines at the foot of form 1 repeat the start of form 2 and give
   `7182` for the doubtful first group of form 2 line 4.
2. Public Chinese Telegraph Code on the body: nonsense (as the vetting said).
3. Constant additive keys (all 10,000, digitwise and mod 10,000) scored with a Chinese unigram model (`brute.py`):
   nothing. Repeats at distances 8, 11, 15, 16 and 19 (0751 4633 4413 4508 twice, 7831 7071 twice) rule out a
   periodic additive: the book is a code with fixed values.
4. Per-position digit substitution (with digit transposition) hill-climbed with the same model (`hill.py`): nothing.
5. Neighbouring pages: item 139 (p. 3846) is the decode of the same delegates' 洪 telegram to Duanfang of the same day;
   item 141 is Duanfang's reply calling it the 寒 telegram; item 143 (pp. 3849-3852) is the delegates' clear letter of
   the 10th day to the Ministry's vice-presidents with the conference results.
6. Crib: our repeated 0751 4633 4413 4508 is 各租界禁 of item 139's list. The 34 groups 0001 ... 1422 match item 139's
   一各租界禁止烟館二各租界禁售參入嗎啡鴉片丸藥三公定私販嗎啡及打針科罰律 one for one; 0751 各 also opens the body
   (各國陸續提議, item 143's wording), and 共計決議九款 follows (item 143 共計決定九款, docket 計決議九款).
7. Book structure: sorted by code, the fixed values run through the radicals in a fixed sequence, and inside each
   radical the residual stroke count rises with the code (八: 公0213 共0215 其0240; 亻: 代0388 以0392 例0460 俟0481
   倫0517; 力: 力0601 助0610 勞0631; 土: 均1734 堂1781 報1800; 扌: 打1975 承2004 接2102 提2121 擇2217; 心: 意3649
   慰3675 憲3727). The radical sequence is not the Kangxi order of the public code (彳 before 巾 and 囗; 貝 before 言;
   日 after 止 and 欠), and a few common characters sit in a front section (參0083 入0091 售0133). Rare characters
   (啡7071, 嗎7831) sit at the end. Candidate lists from this (`cand.py`, Unihan kRSUnicode radicals).
8. Tail and middle from item 139 (均經□從 明日會事告竣; the facsimile reads 均經先從, our telegram has 允從 as the docket summary and the 7150 key give), item 143 (本會主席美國議員布倫德, 來京會晤時尚望慰勞,
   彙案詳細報告, names) and the docket summary (美...布倫德 贊助... 到京時請慰勞 先陳大略 餘候...), each placed only
   where the code position agrees.

## The book (key state)

`key.tsv`: 103 code values, one row per distinct code as transcribed (the doubtful pair 7520/7530 keeps a row each; 0007
was corrected to 0004 on 10 Dec 2026). Grades: C fixed by a parallel text (since 10 Dec 2026 also: confirmed by or taken
from the independent 7150 key, as the row's note says), P probable (context and code position agree), U guess. The 洪 book is named in Wang Dong,
信息传播与权力格局——晚清政府电报文书的保密与泄密, 新闻与传播研究 2025 no. 3 (Sohu reprint): issued by the
Foreign Ministry to governors-general and governors in 1902 with the 宙 book for routine business; ordinary matters
stayed in 洪 after the 辰 book of 1904. The article gives no description of its layout and no copy is known to us.
What is said here about its order comes only from the values recovered.

## Transcription doubts

- 0004 (body group 27, form 1 line 5) - read: 0004 (corrected from 0007 on 10 Dec 2026); checked: image, decode, transcription; the last figure is the writer's open crossed
  glyph used for both 4 and 7; 0004 (group 51) has the same glyph and both stand for 三 in the reading; PR #1682's two
  blind readers and its first helper read 0004 here (its second helper 0007), and 三 is 0004 at three places in 7150.
- 6421 (body line 11, 贊) - read: 6421 (corrected from 6422 on 10 Dec 2026); checked: image (PR #1682's readers), decode, transcription; both blind readers and the helper of PR #1682 read 6421; the 7150 key has 贊 = 6421; the decode is 贊 either way.
- 1211 (form 2 line 2, 大) - read: 1211 (corrected from 1215 on 10 Dec 2026); checked: image (PR #1682's readers), decode, transcription; PR #1682's readers and helper read 1211; the 7150 key has 大 = 1211 (grade A, many places); the decode is 大 either way.
- 7530 / 7520 (groups 13 and 115) - read: 7530 on form 1, 7520 on form 2; checked: image, decode; third figure unclear on
  both; both are followed by 5878 and read 麟 (麟等 twice): probably one code.
- 3720 (group 104, form 2 line 4) - read: 3720 (2720 possible); checked: image, decode; first figure faint; unread (懇 guessed).
- 6931 (group 6) - read: 6931; checked: image, decode; third figure faint, could be 6921; 提議 again at groups 24-25 has 6931.
- 2228 (group 9) - read: 2228; checked: image, decode, independent transcription (sweep followup and PR #1682's readers read 2328; 7150's own 決 group is unsettled, 2324 or 2328); the decode gives 決 in 決議, fixed by the item 139 decode; 2328 is not used elsewhere in the body, so the reading is the same either way.
- 6611 (group 91, form 2 line 1) - read: 6611; checked: image, decode, independent transcription (sweep followup reads 6611, PR #1682's readers 4611; the 7150 key has 見 = 6611); the
  first figure is the writer's 6; the decode gives 見 in 接見 (receive him in audience), which fits the sentence.
- 6853 (group 93) - read: 6853; checked: image, decode, independent transcription (sweep followup reads 6453); the decode with 6853 gives 請 (請慰勞, please thank him), which the sentence needs; 6453 would fall among different radicals.
- 7182 (group 101) - read: 7182; checked: image, decode (the struck repeat at the foot of form 1 reads 7182; the decode gives 陳 in 先陳大略, as in the docket summary).
- 0148 struck after 5878 (form 1 line 3) - read: struck by the clerk; checked: image, decode; left out of the body: 0148 is 先, which has no place after 麟等 here, and it recurs in form 2 in 先陳大略 (probably written too early and struck).

## Remaining gaps

- 24 probable groups (麟 7530 and 7520, 稟 承 堂 憲 示, 例, 盡 力, 京 接 時, 其 意, 代 回 堂, 餘 俟 彙 案 報, 玉) - blocker: no-key-material; each fits the context and the code order but rests on no parallel text and is not in the 7150 key; another 洪 telegram with a clear text could fix some (items 109, 120 and 122 not tried; catalogue 7144, 7145 and 7148, items 106, 107 and 131, tried with these values added to the 7150 key: decoded share up 7-8 points, new pairs no better than chance)
- group 1424 (after 麟等, before 稟承): candidates 得, 後, 徑 from its code position (彳+6..8) - blocker: no-key-material
- group 6981 (堂憲[…]示): 訓 fits the sense but not the code position (after 議, 言+13); the 7150 key re-aligned after its tests gives 電 (稟承堂憲電示), not tested - blocker: no-key-material
- group 2133 ([…]次美主席): 此 fits the sense but not the code position (扌+9..13) - blocker: no-key-material
- group 3720 ([…]代回堂): 懇 guessed; first figure doubtful - blocker: illegible
- group 4749 (closing group after 玉麟等): 叩 or a day character, neither fits the code position - blocker: no-key-material
- contributor's values for the five open groups, the 15 probable groups he regrades C, and his 2731/7831/7071 conflicts (`yao_2026-12-14/`, "Values and counts sent by Jason Yao") - blocker: workable; a second reader at the scan for 2933, 6981, 4749, Item 141 col. 2 (虞電悉) and the cursive docket summary (PDF p. 6), and a maintainers' ruling on whether dockets and the 2199 brush decode count as parallel texts
- items 109, 120 and 122 of the same file (three further 洪 telegrams of the delegation, 28 Jan to 2 Feb 1909; about 100 groups each on Commons PDF pp. 3-4, 23-24 of part 05) - blocker: workable; not transcribed or tried; they could add parallel pairs for some of the 24 probable groups, and are the next step (not done in the 14 Dec 2026 round: a transcription from the scans is hours of work)

Reclassified on 14 Dec 2026: the groups listed above as no-key-material were open-codes. The 洪 book itself is in no print or archive copy found (the escalation print step was repeated on 14 Dec 2026), the code-position bracketing is done and gives candidates only, and the second independent key (hong7150) has no value for them, so nothing in the key can be worked further without a new parallel text; items 109, 120 and 122 are the only untried sibling route, listed apart. The read share is 75.4%, under the 80% of the open-avenues tier, so this stays "read in part" with the page as written.

## Escalation

- [x] siblings: items 139, 140, 141, 143 of the same file read; item 139 is the decode of the same-day 洪 telegram and gives
  the crib. Three other 洪 telegrams of the delegation (catalogue 7144, 7145 and 7148: items 106, 107 and 131) were tried with these values added to the 7150 key: the decoded share rose by 7-8 points but the new pairs were no better than chance. Items 109, 120 and 122 were not tried; the sweep notes record no reading filed with them.
- [x] clear-pages: the docket summary and item 143 (clear letter) used for the middle and tail.
- [x] known-keys: public Chinese Telegraph Code, constant additives and digit substitutions tried and ruled out; no copy of
  the 洪 book found (Wang Dong 2025 names it only).
  Also tested the form of the 1916 共密/容密/辰密 codes (a public code book with pages, columns and rows renumbered by hand,
  Dudout and Tomokiyo; `targets/chenmi1916/key.md`): for the 洪 values a public-code page does not map to one 洪 page
  (page 17 -> 14 and 16, 39 -> 41 and 44, 71 -> 61 and 71), so the 洪 book is not such a renumbering.
- [x] print: web searches for a printed decode (edition caption, names, 清季外交史料): none found. Repeated 14 Dec 2026 with a Chinese search for the 洪字本 itself: secondary literature (the 史學月刊 article on telegram secrecy, Zhang Wenyang's list of the Foreign Ministry's code books: 己亥本 1899, 宙字本, 洪字本 1902, 辰密本 1904, 午密本 1906, 申密本 1908) confirms that the Ministry issued the 洪 book in 1902 and gives no table or page of it.
- [x] key-rebuild: code-position bracketing by radical and stroke count (cand.py) placed the probable groups.
- [x] retry: every unread group rerun against the extended book; five stay open (each occurs once).
- [x] siblings, second pass (14 Dec 2026, Jason Yao): telegrams 7154-7157 and 2199 unpacked from five-figure groups and their dockets, the ministry dispatch quoting 7157, and the dockets of 7143-7158 offered as parallels; kept apart in `yao_2026-12-14/`, not merged (see above)

## Second key, from catalogue 7150 and its print (Andrew Beling, with AI agents, 10 Dec 2026)

`hong7150/` holds a key to the same book recovered independently from catalogue 7150 (Sheng Xuanhuai's telegram of
27-28 Jan 1909, item 108), aligned with its clear text printed in 愚齋存稿 卷23 附 電奏補遺 (1939): 218 values frozen
and time-stamped (DigiCert, 9 Dec 2026 10:18 GMT) before this target was committed (23:34 GMT that day), 4 corrected
on a second transcription, and 44 rows corrected, added, withdrawn or left open after the tests below, none of them
tested (`hong7150/key_hong7150.tsv`, with the source of every value; `hong7150/README.md`). `key.tsv` above is not
changed. All transcriptions and checks are by AI agents (Claude Opus 5.5 and Claude Opus helpers); no person has
checked the images. Tests planned, hashed and stamped (RFC 3161, DigiCert, 10 Dec 2026 04:09:29 GMT) before they ran
(the run time rests on local file times). The code-level comparison of the two keys had been made about a quarter of an
hour before the stamp, without a plan, so test 1 is a measurement, not a blind test:
- The 7150 key gives the reading above for 28 of the 29 grade C groups it covers (25 same, 3 variant characters) and 10
  of the 14 grade P groups. It has none of the 5 open codes.
- Its 218 values follow the radical-and-stroke order described above (code-adjacent pairs with the same radical 0.40,
  stroke order inside a radical 0.78; 10,000 shuffles at most 0.055 and 0.644).
- Missed: the upstream values it lacks do not make catalogue 7144, 7145 or 7148 read (1 hit in 19 new pairs against a
  shuffled 99th percentile of 2); they stay decoded, not read.

**Decision (maintainers' review, 10 Dec 2026, round 33).** 1026 將, 4152 現 and 5893 答 are adopted in `key.tsv`
(grade C, from the 7150 key, which was frozen before this key existed; each fits the code order and the sentence, and
item 143 has 以答協助美意); the nine probable values the 7150 key confirms (之 到 以 助 次 美 等 見 請) are regraded C;
0144 允 and 0240 其 stay; 6981 stays open (電 not tested). The transcription takes 0004, 6421 and 1211 (Transcription
doubts). The recount is in "Result". `hong7150/` is kept as sent.

As sent (evidence in `hong7150/README.md`, "The five disagreements"):
- 0144: the 7150 key's 遽 was an alignment slip; 7150 re-aligned gives 允 at both places.
- 1026 將, 4152 現, 5893 答 for 多, 甚, 表 (grade P): each given by 7150 and its print, and each fits the code order
  (將 before 對 1031, 現 beside 理 4154, 答 beside 等 5878): 盡力贊助，現將到京，接見時請慰勞，以答其意.
- 0240: 其 untouched; the 7150 key's 優 is withdrawn. 厚 is possible if a 7150 group read 0440 is 0240.
- Not tested, from slipped stretches found after the tests: 7150 gives 及 = 0183 and 代 = 0388 as above, and 電 = 6981
  (稟承堂憲電示).
- Transcription: 7150 gives 贊 = 6421 and 大 = 1211, where this transcription has 6422 and 1215; our readers also read
  6421 and 1211 in this telegram. Our readers read 2328 for 2228, but 7150's 決 group is itself unsettled (2324 or
  2328). 7150 gives 見 = 6611, as read here (our readers read 4611). Item 139 has 先, not 允, after 均經 on the facsimile.
- 1402 律 in the 7150 table (`hong7150/key_hong7150.tsv`, H1-B frozen, one occurrence on an unsettled group) is a slip
  (17 Dec 2026): 1402 is 川 in four places in `targets/luzhengxiang1907/parallels.tsv` (pairs V2-106, V2-120 twice,
  V2-137; issue #2596), and 律 is 1422 (grade C in `key.tsv` here). The frozen table is kept as sent.

## Values and counts sent by Jason Yao (issues #2175, #2182, #2184, 14 Dec 2026)

Jason Yao (`yao`, with Gemini) answered the maintainers' questions of 13 Dec 2026 with tables of values and readings for this
telegram and its sibling 洪 telegrams. They are kept as sent in `yao_2026-12-14/` (README there: files, what reproduces).
**Nothing is adopted: `key.tsv`, `decryption.txt` and `reading.md` are unchanged, and the share in "Result" stays 89 of 118
(75.4%).** No person has seen a scan; his replay scripts were not run (only his data files were checked, by
`yao_2026-12-14/verify_yao.py`). His own counts, which are not ours:
- Telegram 331 (#2175): 107 of 118 (90.7%) by the strict rule, 11 probable groups left as holes, none open. The reconciliation adds up and its "before" column equals
  `decryption.txt` (89, 24, 5). The step from 89 to 107 is 3 open groups fixed (6981 電, 2933 此, 4749 虞) and 15 probable groups regraded C. The 15 rest on the cursive
  docket summary of this telegram (item 138, PDF p. 6), on the docket and brush decode of siblings (2199, 7154, 7156, 7158) and on the print of 7150. A docket summary is a clerk's
  summary, not a clear copy of the message (weak for 餘俟彙案報告, five groups). Whether these count as parallel texts is the maintainers' decision; until then they stay probable here.
- #2184: from the five-figure groups of telegrams 7154-7157 and of the control 2199 (St Petersburg, 15 Sept 1909, with its 23-character decode by the Ministry's clerk,
  vol. 9 part 9 p. 4976), cut every four figures: 16/18 (7154), 49/55 (7155), 26/34 (7156), 66/71 (7157), 157/178 = 88.2%, all four below the bar. The unpacking and these counts were reproduced from his groups
  and his table. 7157 is quoted almost verbatim (first 65 characters) in the Ministry of Agriculture's dispatch (vol. 9 part 15, printed pp. 5221-5222); not checked against the scan here. 7149 is already
  in `targets/wutingfang1909`.
- #2182: 243 values for 7143, 7144, 7145, 7148 and 7158 (7143 and 7158 are not yet in the repository as readings). He now retracts "key from the ciphertext alone" and counts strictly:
  205/441 (46.5%) on our values and the 7150 key, 229/441 (51.9%) with the 7150 print, 295/441 (66.9%) with dockets, 2199, 7157 and a list of delegates printed in the Shenbao of 1 Feb 1909 (the Shenbao
  roster and a Dutch remark on tin-tube packing came from eighthball888, credit Luxia; not checked). The 66.9% column was reproduced from his readings; the other two were not. 104 of the 243 values
  rest on code order and sense and are holes. Per telegram, last column: 7143 62.2%, 7144 67.8%, 7145 81.8%, 7148 56.7%, 7158 77.2%, all below the bar; they stay "decoded, not read" in the repository's terms until the values are tested.
  13 groups read on the scan one or two figures away from the value are counted as holes (`hong_2182_slips.tsv`).

**Open questions** (not decided; each needs a person at the scan or a maintainers' ruling; `yao_2026-12-14/conflicts_with_main.tsv`):
- 7831 and 7071: `key.tsv` has 嗎 and 啡 (C, from item 139, which writes 嗎啡 at the first place and 馬非 at the second). He reads the code book's entries as 馬 and 非, as in 7142's postscript 馬非均加口旁 (catalogue 7142, qingwu1909). Both can be true (the clerk's decode adds the mouth radical).
- 2731: `key.tsv` has 止 (C) from 各租界禁止烟館; he reads 比 (7157 在比京舉行) and says the group here is 2931 on the scan (`decryption.txt` already carries [2931]). 2133 is read 2933 = 此 (as in his 7150 reading).
- 6981 電 (main: 訓, open; the 7150 key re-aligned gives 電): five parallels offered (7150 print, dockets of 7145 and 7158, 7155 docket, 7157). 1424 後 stays probable (7150 p. 3744 writes 0474 there, not 1424, by his own check).
  4749 虞: the 7th-day rhyme; he reads Item 141's opening as 虞電悉 where Steps, point 5, has 寒 (a changed reading of a clear page, to be looked at on the scan). 3720: his reading 懇 stays probable.
- 0553 備 (7150 key 催, "not confirmed"), 2420 派 (7150 key 所, "out of place"): his 7157 quotation (籌備, 派員) supports his values.
- Seven values in his 7150-print column differ from `hong7150/key_hong7150.tsv` as sent: 0674 交 (外), 0676 亦 (法), 1227 奏 (代), 1907 所 (及), 2974 未 (雖), 6726 邀 (欲), 7620 飭 (電). Two readings of the same print; not looked at.
- 7143 #82 (6991 written for 6981), 7143 #88, 7158 #78: slips he reads on the scan; the digits to be checked by a person.

## Three further Hong telegrams, 7143, 7156 and 7157 (Craig Vander Galien, PR #1873, landed 14 Dec 2026)

`wires1909/` holds the work of CraigVG (contributors.json `vandergalien`, with OpenAI Codex and Anthropic Claude, 11 Dec 2026):
transcriptions, decodes, readings and `verify.py` for catalogue 7143 (Shanghai 129, 1 Feb 1909), 7156 (Berlin 1100, 6 Jun 1909)
and 7157 (Paris 1058, 2 Jun 1909). His own notes are `wires1909/README.md`. They apply this book, one key, to three more
telegrams; his `wires1909/key.tsv` is a strict selection of 218 values, each labelled 331 (this folder's `key.tsv`) or 7150
(`hong7150/key_hong7150.tsv`) and adds no value of its own. `key.tsv` here is not changed.

Measured by `python wires1909/verify.py` (rerun by the maintainers' agent on 14 Dec 2026 and equal to the contributor's figures):
7143 44 of 90 body groups give a strict character (美員為主席, "an American delegate serves as chairman"; one group is `00??`
and left out); 7156 8 of 34 (no shuffle of the wire reaches 8 in 1999 trials, the maximum is 6); 7157 25 of 71, of which 22 of the
24 keyed positions that the Ministry of Agriculture's quotation of the wire (vol. 9, printed p. 5221) covers agree at offset
zero. Shanghai and Berlin together are 52 of 124 (42%): read in part, with the open-codes gap below. 7157 is a key and format
result only ("decoded, not read"); the quotation is a contemporary plaintext, not our reading. This does not change the
telegram 331 figures above: `fraction_read` in `profile.json` still counts telegram 331 only.

Checked by the maintainers' agent: all 218 values of `wires1909/key.tsv` equal `key.tsv` or the 7150 key at that code, and the
labels agree (including 0144 允, 2731 止, 7071 啡 and 7831 嗎, which are `key.tsv` values). Not checked: the transcriptions
against the facsimile (vol. 7 pp. 3765-3766, vol. 9 pp. 5215 and 5220-5221), and no `reading_review` has been added, because the
maintainers' agent did not re-read the images; a person or a fresh reader still owes one before the wires count as read.

Open question (not decided): Jason Yao's values for 7143 (`yao_2026-12-14/`, issue #2182) differ from main's at 2731 (比 for 止),
7071 (非 for 啡) and 7831 (馬 for 嗎), and at 0144 (允 against the 7150 table's 遽); the wires key keeps main's values at all four, so
the 7143 count would change if his values were adopted. Craig notes that applying the full 331 and 7150 tables, instead of his
strict selection, would give a few more groups a value (for example 1227 and 1907 in 7143) and raise the counts; not done.
Next step from his notes, not done: align the other decodes and clear letters filed with Hong telegrams in vols. 7 and 9 with
their forms and apply the extended table to these three wires.

## Credits

Catalogue 7153 and the sweep rows were vetted by Daniel Bourdeau with Codex (8 Dec 2026). The decode of item 139 (a 督院電報 form of
Duanfang's office, the viceroy's yamen, written out on receipt) is the plaintext used.

- Craig Vander Galien (`vandergalien`, with Codex and Claude, PR #1873, 11 Dec 2026): transcription and strict application of this key and the 7150 key to telegrams 7143, 7156 and 7157, with the shuffle test and the Paris comparison (`wires1909/`).
- Jason Yao (`yao`, with Gemini, 14 Dec 2026): reconciliation of the 118 groups, the unpacking of 2199 and 7154-7157, the key of 243 values for 7143, 7144, 7145, 7148 and 7158, and the scan audit of 13 slips (issues #2175, #2182, #2184; not adopted, see above). eighthball888 (credit name Luxia) audited the first version of the 7143-7158 submission independently and added the Shenbao roster; he is not yet in contributors.json.

## Files

`transcription.txt`, `key.tsv`, `decode.py` -> `decryption.txt`, `reading.md`; work scripts `ctc.py`, `rad.py`, `anchors.py`,
`reading.py`, `brute.py`, `hill.py`, `cand.py` (brute/hill/cand need `targets/sunyatsen/lm_zh.json`, untracked, and the
Unihan file in `unihan/`, git-ignored). Scans in `src/` (git-ignored). `wires1909/`: telegrams 7143, 7156, 7157 and `verify.py` (PR #1873). `yao_2026-12-14/`: files and checks for the values sent by Jason Yao (not merged).
