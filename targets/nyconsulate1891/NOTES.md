# nyconsulate1891: key No. 375, Russian consulate in New York, 1891-1895 (catalogue 756)

NARA, RG 64, *Records of Imperial Russian Consulates in the United States, 1862-1922*, microfilm M1486,
roll 83, target 2, New York consulate, box 124, file unit
[571170362](https://catalog.archives.gov/id/571170362). The images are public domain, but none is
committed here: text, frame numbers and SHA-256 only.

## Who did what, in order

**Andrei Aleksandrov came first in public.** On 19 Nov 2026 he opened issue #803 with the first posted
table of key No. 375. It has 472 values: 240 in rank 1 and 232 in rank 2, of which 285 are directly
attested and 187 source-aligned. With it he posted digit transcriptions and decodes of six letters (3902,
4945, 5078, 5015, 519 and 4166). He found that frame 0745 holds the clear of 4166, and he tied the key
number to 4945 through the "шифр 375" written on frame 0732. He then filed PR #840. It added
`key375.tsv`, a frozen 471-value checkpoint with a preregistration, the six digit files with the NARA
frame hashes, the unedited decodes, `contemporary_texts.md`, `translation.md`, a standalone
`reproduce.py` (including a 9,999-permutation holdout check on 4166: 15/15) and a profile. His work was
AI-assisted, with OpenAI GPT-6.2 Astra and Google Gemini. The maintainer reproduced his counts (#803,
#840). #840 was closed unmerged on 1 Dec 2026 under the 4-day rule, with points still open (listed in
the closing comment). Nothing in it was rejected.

**His files are not copied here.** They are his work, and he can still push to his branch and reopen
#840. When that happens, his files go in this folder beside ours, and his profile can replace this one.

**Brice Dudout's files (`dudout/`)** are an independent table, K2, built by Claude Opus 5.5 agents from
six cipher/clear pairs. It was frozen on 28 Oct 2026, but that date is only our claim: it rests on local
files and there is no public record. Priority therefore stays open, as the maintainer decided in #803. We
had not seen Andrei Aleksandrov's table before 19 Nov. What these files add:

- **The seventh letter, 5012** (7 Mar 1895, frames 0834-0836), with its contemporary worksheet on frame
  0837. It is not in the #803 set.
- **Five frame readings that correct the #803/#840 table.** The maintainer checked them on the frames
  (#803, #840, 21 Nov 2026):
  - I/787 = яв, not I/387: 757 L05 g16 is 78;
  - I/528 = рт: frame 753, line 6, reads «предлагается»;
  - I/167 = ео, not I/163: 770 L05 g2 is 74;
  - II/399 = ат, not II/394: 770 L08 g18 is 99;
  - II/648: 752 L09 g1 is 16.
- **One correction in Andrei Aleksandrov's favour:** II/245 = ас. It is in the errata, and the frozen
  file is unchanged.
- **A cross-check.** Of the 468 codes both tables fill, 464 agree (99.1%: 282/283 K, 182/185 A). Both
  tables come from the same clear copies, so this checks transcription and alignment. It is not
  independent evidence.

## Files in `dudout/`

| file | what it is |
|---|---|
| `table375_K2.json` | Frozen table, byte for byte, SHA-256 `bbce508f81c3a5423ba580d344c280b6ecc11b27dd121f2a2469f1f55be92e04`. Keys are `code|rank`. 680 cells, 7 of them with two values. |
| `K2-errata-2026-11-19.tsv` | Errata after the frame checks of #803, in French, one row per code (frame, line, group, reason). |
| `working/c*.txt`, `working/p*.txt` | Digits of the seven letters; clear of the six pairs in 24-column transparent lines (`?` = letter left out of the table). |
| `frames.tsv` | NARA frames used: SHA-256 of each TIFF as downloaded, URL, download time (28 Oct 2026, UTC). |
| `scripts/build_K2.py` | Rebuilds `table375_K2.json` byte for byte from the six pairs. |
| `scripts/loo.py` (+ `align.py`, `check.py`, `decode.py`, `pairs.txt`), `loo_out.txt` | Leave-one-out: 1,323 sure bigrams, 856 decided (65%), 851 correct (99.4%). Labels in French: *sûrs* = sure, *couverts* = decided, *justes* = correct. |
| `scripts/cmp_issue803.py`, `scripts/cmp_issue803_out.txt` | Comparison with the 472 values as posted in the body of #803 (464/468 and the 4 + 4 lists). Once `key375.tsv` is in the repository, it should read that file. |
| `SHA256SUMS.txt` | Hashes of the files above. |

```
cd dudout
python3 scripts/build_K2.py | cmp - table375_K2.json
python3 scripts/loo.py
gh issue view 803 -R dbourdeau/cyphersolver --json body -q .body > issue803.txt
python3 scripts/cmp_issue803.py issue803.txt table375_K2.json
```

## Issue #1266 (4 Dec 2026): a clear of 4945 on f.0754, and key No. 381

**impossiblebearclaw** (GitHub account, working with Gemini; no files yet, text only) posted these claims on #1255
and again as #1266. They say they worked independently on catalogue 756 and had not seen #803 or #1255. That
account is also the contributor of the Hautefort page (#1162); no link is shown between the two pieces of work.

- **The clear of 4945 is on f.0754**, right after f.0753 (the clear of 3902). It says that key No. 381 enters
  general use on 1 July 1895 and that keys Nos. 356 and 375 are to be sent back by safe courier or Russian mail.
  f.0732 would be an incomplete first page whose verso was not filmed: 60 codes = 24 + 24 + 12 at the width W = 24 of
  transparent Lit. A, with 2 digits («55») left over. Against a 415-code table made without f.0753 and f.0754, they
  report 31 of 31 clean anchors and 0 conflicts, plus one slip at code 58 (II/404, ва in the table, вы wanted).
- **Key No. 381** (253 codes, 0 conflicts) from four packets on the roll: the worked examples (f.0790-0792,
  109 codes), No. 392 (f.0849), No. 6532 (f.0823-0824) and No. 5657 (f.0818-0819, 23 May 1897) with its worksheet
  on f.0825, whose row B03_R2 is blank. A table made without f.0825 scored 32 of 32 on f.0818-0819. Key 381
  writes щ as «сч»; key 375 has a single щ. «вступит» in the blank row is a reconstruction.
- **II/487 in 519** is in ink on f.0733, so it is a slip of the 1895 clerk and not a misread digit. This agrees
  with what is already recorded here (a slip of the consul's encipherment, ыс on the 5012 worksheet).
- All 11 bigrams with several codes in their 598-code table begin with е.

**What we could check with this folder's files** (review of 4 Dec 2026, none of it needs the frame):
- `dudout/working/c4945.txt` has 91 groups, 182 digits, so 60 codes and 2 digits left over. This is what the issue
  says, and it can be read off the digits.
- K2 was built without 4945 and fills 45 of its 60 codes. In the 24-column lines they read «ключ триста восемьдесят
  первый войдет во всеобщее употребление с ... июля ...» and, on the short last line, «ока-__а_овол /
  ть-с__е_нам-». Of the 18 signs K2 fills there, 17 agree with the «ока-благовол / ть-с-верным-» that the issue
  quotes from f.0754. The 18th is II/404 = ва at code 58, where the issue's clear has вы; K2 has ва for 404 at rank 2
  from 5 occurrences in 3902, 5078, 519 and 4166, so the doubt is about that one code in 4945, not about the table.
- So the opening of 4945 (key No. 381, 1 July) and the end of the first page already follow from K2 and the
  transcription, with no clear. That is consistent with the issue. It does not show what is on f.0754.

**What we cannot check.** f.0754 is not transcribed in this folder (its SHA-256 is in `dudout/frames.tsv`). The
issue gives no file, so we cannot see the clear, the list of 31 anchors, how the transparent was aligned, or in
which order the blind test was done. The count excludes the one slip: with it, 31 of 32. The alignment (width
24, offset) was chosen against f.0732, so the 31 anchors test the table and the layout together. That would
count as a held-out check only if the table and the layout were fixed before the transcription of f.0754 was
compared; the record we have is the author's word. The p-values quoted for key 381 (0.005 and 0.0323) are the
smallest a test with 200 and with 30 shuffled keys can give (1/201 and 1/31). The key No. 381 table and the claim
about «е» are untested here. In K2, 19 of the 31 bigrams with several codes begin with е and 12 do not.

**Earlier mentions of f.0754.** In #803 Andrei Aleksandrov already took II/793 лр and II/282 тд from "the Russian
note on 0754", and the maintainer listed "the contemporary note on 754" among the sources, so f.0754 was known to
hold text that matches the start of 4945. Whether it is the whole clear was not said; Brice Dudout wrote in
#803 that 4945 has no contemporary decipherment. The claim that the whole of f.0754 is the clear of 4945 is first
posted on 4 Dec 2026 (#1255 comment, 14:34 UTC, then #1266); the author gives no earlier dated record. Priority
of the identification stays open, as for the K2 freeze, and credit does not depend on it.

## Issue #1266, later comments (4 Dec 2026): the zip that we could not open

The author answered our request for files with a comment that lists six deliverables "attached" as
`russia756_followup_impossiblebearclaw.zip`, and, in a later comment, `f0847_0848_key381_v3.zip`. Both are GitHub
issue attachments. They could not be fetched from the review session (the download answers 403), so **no file
has been received and none is filed here**. What follows is the text of the comments only, recorded as claims.
The author offers to open a pull request; that is the route that lets us keep the files with their author, as for
the other targets.

- **Checkable here:** the SHA-256 given for `M1486-0083-0754.tif` (80cff132...4ce61d99) is the one in
  `dudout/frames.tsv` line 13, taken on 28 Oct 2026 by Brice Dudout. So the author and we describe the same frame.
- **Corrected count (author):** the 31 anchors are 31 of 32 (96.9%) with the code 58 slip, 44 of 45 against K2 with
  the same single mismatch (II/404). That matches the 31 of 32 we stated.
- **What was fixed before the comparison (author's account, local file times, not an external time stamp):**
  the 415-code table, the transcribed ciphertext, W = 24, offset 0 and parity 0 were fixed before `f.0754` was
  downloaded (18:49 UTC, 2 Dec 2026). The first visual look at f.0754 is dated 19:01 UTC the same day. The words
  `с.г.`, `какого` against the clear `каковаго` and the 12-column cut of the last row were settled during the
  alignment. The author says the record is not an external proof, so priority stays open.
- **Code 58:** the author reads `44 04` on f.0732 L07 as a clear II/404 in ink (a slip of the 1895 clerk, with a crop
  not seen here). K2 has 404 = ва five times, so the slip is in 4945, not in the table.
- **Multi-code bigrams (answer to our point):** the author now looks at K2 itself: of the 12 non-е multi-code bigrams of K2, 7 are typos or slips and 5 are real homophones (I/ач 133 and 207,
  II/яп 129 and 246, II/а- 750 and 804, I/-- 276 and 916, II/-- 483 and 938). So е-initial homophones are enriched
  (19 against 5) and the rule "only е" is withdrawn. Not tested here against K2.
- **Key No. 381:** now a separate folder is proposed (`nyconsulate1895`, 253 codes, then 294 with f.0847 and f.0848
  added). The author reports a test of the 253-code table on f.0847 (circular n 206, 9 Apr 1902)
  made before f.0848 was fetched: 25 of 69 codes matched, and 24 of 25 against the clear on f.0848, the one
  difference being `втораго` for `второго` at code 60. This is the author's account; the clear on f.0848 and the
  table were not seen. Brice Dudout's comment of the same day says the clear on f.0848 announces the Navy key
  No. 394 and that f.0847 is read as incoming number 603, not a "naval cipher 603".
- **Other systems on roll 83 (Brice Dudout, same thread, claims):** f.0731 is a covering letter in clear (no key 400
  table); key 400 could be rebuilt from ff.0706-0708, 0711, 0694, 0709, 0710; letter 530 (f.0842) is in the Navy
  key 394, with 16 of 18 pencil glosses matched in a pre-registered check. All model work, no person has
  re-checked. These are not part of key No. 375 and are not tested here.

## PR #1309 (5 Dec 2026): the author's files, in `impossiblebearclaw/`

The pull request carries what the zips of #1266 could not (author: impossiblebearclaw, with Google Gemini agents;
no person re-checked every frame digit by digit, by the author's own statement). Filed unchanged: the f.0754
transcription, the 60-triple alignment, the 415- and 598-code tables, the comparison with K2, the ciphertext and
clear transcriptions, the timeline and `reproduce_375.py`. The frame itself was not reachable from the review session
(NARA answers 403), so **f.0754 has not been read by us**. What was re-measured here, with our own script and not the
contributor's, from the filed files:

- The digits of `bare_0732_ct.txt` are the same 182 digits as `dudout/working/c4945.txt` (60 triples, «55» left).
- The 415-code table `key375_v2_415.tsv` lists only 5078, 5015 and 5012 as sources (none from 3902 or 4945). Against
  the filed alignment it gives 31 of 32 anchors, the one miss being II/404 (ва against вы, code 58); K2 gives 44
  of 45 with the same miss. The author's counts hold.
- **The aligned "clear" is not the ink of f.0754.** `pair_0754_pt.txt` is the clear laid out in the cipher's own
  words: «ключ триста восемдесят первый войдет в всеобщее ... с первого июля с.г.», where f.0754 as the author
  transcribes it (`f0754_diplomatic.txt`) has «Ключъ 381-й войдетъ во всеобщее ... съ Іюля с. г. послѣ перваго
  пос/лѣ каковаго срока», with a clerk's repetition. The numeral is spelled out, the order «с первого июля» is
  restored, «какого» replaces «каковаго», and the last row is cut at 12 columns; the author names the last three
  as settled during the alignment. Measured by a text alignment, 16 of the 32 anchored cells lie on letters that the
  transcribed ink gives as such (15 hits, and the miss at code 58); the other 16 lie on the spelled-out numeral, on
  «первого июля» and similar, and all 16 are hits. So 31 of 32 tests the table against the clear as the author
  expanded it, with the cipher in view for those words. It is a sound check of K2 and the 415-code table; it is
  not a count of a clear read letter by letter from the frame.
- The transcription of f.0754 is internally coherent and agrees with what K2 alone gave us on 4 Dec: the opening,
  key No. 381 from 1 July (of 1895), and the retirement of keys 356 and 375. It adds the closing lines that fall on
  the verso of f.0732, which was not filmed. That identification is therefore likely, and still rests on a
  transcription made by a model and not seen by us.
- **Blind or not.** Not blind in the sense of the holdout rule: the table, layout and cipher were fixed before f.0754
  was downloaded (19:01 UTC log, local file times only, no external stamp), and f.0754 was then compared. That
  makes the anchors a test of the table against a clear obtained afterwards, not a blind decipherment, and the
  timeline cannot be checked here.
- 4945 stays at 3 of 18 words sure. The clear is not counted until f.0754 is transcribed from the frame by a
  second reader (one frame, Chrome). If it is, the sure words follow the 19 Nov rule: the spelled-out numerals,
  the restored word order and «какого»/«каковаго» are holes, not sure words.
- Code 58 as a slip of the 1895 clerk: the author's audit is of the ink on f.0732 (404 crisp), K2 has 404 = ва five
  times; consistent, the crop is not here.
- The `key375_v4_598.tsv` table adds 3902 and 4945 and is checked against K2 by the author (577 of 581 shared cells
  agree; the four differences are typos or errata in `dudout/working/`). Not independent: same clear copies, and
  4945 enters v4 through the same aligned clear. K2 stays the table of reference.
- Priority: the identification of f.0754 as the clear of 4945 is first posted on 4 Dec 2026; the timeline dates it
  to 2 Dec 2026 by local file times. Andrei Aleksandrov's #803 had already cited "the Russian note on 0754". Open.
- The author withdraws the rule «every multi-code bigram begins with е» (12 non-е bigrams in K2, 5 genuine
  homophones); filed as the author's audit, not tested against the frames.
- Key No. 381 (294 codes) is a separate target, `nyconsulate1895/`, from the same PR.

## Status

The result is "not read", with a partial key recovered from adjacent plaintext, as the
maintainer classed it in #803. 4945 has 3 of 18 words sure with K2; the clear on f.0754 (#1266, files in PR #1309) is
transcribed by the author but not counted until a second reader has checked it against the frame. If it holds, 4945 becomes an eighth pair like the other six, its
counts are in sample, and the gap for 4945 closes; the class of the target does not change, because no letter is
claimed as read here. Whether the paired letters also count as read from the texts of the time is for the
maintainer to decide.

## Remaining gaps

- 4945 against the clear on f.0754 - blocker: not-attempted; transcription and alignment received in PR #1309 (31 of 32
  against the 415-code table, 44 of 45 against K2, re-measured here), but the frame was not reachable here and the
  transcription was made by a model; a second reader on the frame is needed before it is counted
- 4945, II/793 лр and II/282 тд - blocker: not-attempted; sense values until f.0754 is read
- II/487 (яр in 519 by sense, ыс on the 5012 worksheet) - blocker: not-attempted; the author of #1266 also finds it
  in ink on f.0733, which agrees with the slip already recorded
- «23» on 770_L07 (not supported, the decode favours 33) and «17» on 755_L01 (not checked) - blocker:
  not-attempted; need the frames
- `compare_375.tsv`, from a script both contributors agree on, and Andrei Aleksandrov's files (#840) - blocker:
  not-attempted; they wait on the contributors
- the 1906 and 1910 circulars of catalogue 756 - blocker: not-attempted; a different key. Key No. 381 is now its
  own folder, `nyconsulate1895/` (PR #1309)

## Escalation

- [x] siblings: the leaves next to 4945 (f.0753 clear of 3902; f.0754, the clear of 4945, transcribed by the author in PR #1309); the seven letters of key No. 375 are the folder
- [x] clear-pages: f.0754 as the clear of 4945: the author's transcription is filed (PR #1309), not yet checked on the frame by us
- [x] known-keys: K2 applied to 4945: 45 of 60 codes filled; opening and end of the first page read
- [n/a] print: no edition of M1486 (catalogue 756 vetting, 3 Nov 2026)
- [n/a] key-rebuild: wait for the check of the f.0754 transcription; the key is rebuilt from clear copies, not from the cipher
- [n/a] retry: wait for the check of the f.0754 transcription

Open items: a second reading of f.0754 on the frame; #1266 and PR #1309 (answered by the files); #840 (Andrei Aleksandrov's files);
`compare_375.tsv`.
