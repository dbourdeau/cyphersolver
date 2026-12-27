# WORKLOG: catalogue 1245, targets/barlow1807

One line per step, failures included. Work by shwetank gupta with Claude (Claude Code, model claude-opus-5-6).
Credit for what this builds on: WAINUT (key and first reading, #231), Harumi-Matsuba (second reading, #253).

## 2026-12-26 (times IST)

- 13:07 Read the brief (solve/1245), NOTES.md, the scripts, `matsuba/`. Checked issues and PRs: #231 and #253 closed, no open claim seen.
- 13:09 Hypothesis: the digits 1 and 2 are null digits inside any number, and a 0 left alone is null. Grouping every sign by
  what remains (3, 13, 23, 31, 32 -> 3; 10, 11, 12, 20, 21, 22, 100, 1100, 2200 -> nothing) was compared with the two
  existing keys. Not yet tested place by place.
- 13:11 Fetched images 1-10 from Commons. Image 11: HTTP 429 (five refusals); download stopped.
- 13:11-13:15 Claude read images 1-10 on enlarged strips WITH the key in view. This is not a blind reading and
  is not used as evidence for a sign on its own.
- 13:15 New rules from the user: time and subagent limits, blind second reading first, no sign changed because of sense.
- 13:15 Started three subagents: print search; blind transcription of images 1-4; blind transcription of images 5, 6, 7, 9
  (images and answer format only). Images 11-19 fetched again at one per 35 s, no refusal.
- 13:17 Null-digit rule, control (`scripts/null_digit_test.py`, letters from Harumi-Matsuba's key, made without the rule): with
  1 and 2 removed, 63 of 82 sign pairs that fall together carry the same letter (0.77); best other digit pair 0.45. Every
  exception but one is a sign his key gives as 10 = e and 12 = d (null under the rule); the other is 14 = e (4 places).
- 13:17 New key values tested at every occurrence on the old transcription (1 Dec layer, no sign changed): c = 3, 13, 23, 31, 32;
  m = 4, 14, 24, 41, 42; h = 5, 15, 25, 51, 52, 151; e = 8, 18, 28, 81, 82; a = 9, 19, 29, 91, 92; f = 59; l = 93; b = 67.
  Failures seen: 56 is y in 6 words and w in 3; sign 6 has no settled value (5 places). 7 and 94 (q) occur once each.
- 13:19 The user approved the claim text; posted as issue #4156 (Working on: catalogue 1245).
- 13:19 Commons refused image 11 again (HTTP 429); the script waits 4 minutes between tries.
- 13:21 Key of 26 Dec 2026 written (`key_2026-12-26.tsv`), with `scripts/check_2026-12-26.py` (WAINUT's marks and headline). Trial with
  the key only, no sign changed from the 1 Dec 2026 layer: headline 1196/1379 (86.7%) -> 1318/1377 (95.7%); cipher words 605/664
  (91.1%); a letter changed 53, doubtful 6. (1377: two words that are nulls only are no longer counted.)
- 13:22 Commons answers 429 with retry-after 600; not used again. Images 11-19 fetched from the holding library's own server instead
  (Cleveland Public Library, cdm16014.contentdm.oclc.org, IIIF p4014coll9:50874-50899 = images 1-26), one per 5 s, no refusal.
- 13:27 Print search finished: a CLEAR COPY of the letter exists. Manuscript copy: National Records of Scotland, Melville Castle Papers,
  GD51/3/132 (catalogue entry read; manuscript not seen). Printed: Dharampal (comp.), Some Documents on Christianisation of India, Archival
  Compilations vol. XIV, 2000, item 9, pp. 22-24 (text read, Wayback copy of library.bjp.org vol14.pdf). Typed transcript: Centre for Policy
  Studies, Dharampal Archives EA-24, scan pp. 107-110. None mentions a cipher. No decipherment and no key found. Not found in HMC
  Dropmore VIII-X. Blocked: HathiTrust, Google Books, TNA Discovery, BL catalogue, DECODE. Not searched: Mss Eur F176, Add MS 41851-59,
  Huntington Stowe, NLS Minto, Duke.
- 13:28 Work stopped by the user's rule (stop and tell when a print is found). Both blind readers paused; their files p01-p07 and p09 are on
  disk but not all proofread. Images 10-15, 17, 18 not started. The key and the 95.7% trial (13:21) were made before the clear copy was known.
- State: no file of WAINUT or Harumi-Matsuba changed; nothing committed, pushed or posted except claim #4156.
- 13:30 The user chose to continue: finish the blind readings (readers do not see the clear copy), settle differences on the image, then use the
  clear copy as an outside test only. Codes taken from it will be marked "from the clear copy". Key, rule and check script are fixed from here:
  094d91f026a3d64aafbf4eaa20ff7babd6861f56a4214b6ac5ae8e417b0ca481  key_2026-12-26.tsv
  17548b925b0ec1a337b484ba8eb750969a526e47c6656935d4609bccd4cada4c  scripts/check_2026-12-26.py
  289f7c56c2a2dd453814d9de879937311300ee8cf5dca828df5bea062225dfa9  scripts/null_digit_test.py
- 13:29 Blind reader C (images 10-13) started; readers A and B resumed. Blind reader B finished (images 5, 6, 7, 9). It reported one broken
  rule: a search showed it about 17 lines of reader A's files (images 1-4), no key, no old transcription, no lines of its own pages.
  Blind reader D (images 14, 15, 17, 18) started with its own output folder.
- 13:32 Blind reader A finished (images 1-4). After its files were ready, a last command showed it reader B's files (other pages); no key, no old
  transcription. The dark mark over 65 on image 2 and under 33 on image 4 may be holes in the paper, not pen marks.
- 13:33 Images 1-7 and 9: blind against WAINUT's transcription, 49 places compared on enlarged crops (value differences and every "?" of the
  blind reader; the two candidates shown without saying whose they are), and 11 full stops. 31 rows in `corrections_2026-12-26.tsv`. Not changed
  although the sense wants it: image 2 87 (are), image 3 60 (theology) and 73 (operation), image 6 33 (danger), image 9 79 (enlightened).
- 13:36 Images 8, 16, 19 (blind-checked on 3 Nov 2026 for WAINUT, so no new blind reading): open places looked at on crops by Claude, who knew the key.
  11 rows added. Image 8 hole: 78 is 18 on the image (e), the run has stops after 18, 96 and 99, so "state / wd / be / employed" with 56 = w by
  the sense only (56 is y elsewhere). Cancel marks: dots above and below (images 1, 9, 16); a short bar above and below (90 on image 16, 9 on
  image 18), both on surplus numbers. Not settled: image 16 35 or 65 (delicacy).
- 13:37 Blind reader D finished (images 14, 15, 17, 18), no rule broken. Cancel dots found blind: 83 (image 14 line 7), 90,77,21,97 (image 14
  lines 15-16), 75 (image 17 line 9).
- 13:39 Images 14, 15, 17, 18: 38 places and 9 stops compared on crops, 21 rows added. Count 1350/1385 (97.5%), cipher words 637/672 (94.8%).
- 13:40 Blind reader C finished (images 10-13), no rule broken. All blind readings are done (images 1-7, 9-15, 17, 18).
- 13:41 Images 10-13: 43 places and 5 stops compared on crops, 26 rows added. All images done: 89 rows in `corrections_2026-12-26.tsv`, 23 of them
  marked "doubt" (first written here as 90 and 24, a counting error). Count with key and layer of 26 Dec 2026: 1366/1384 (98.7%), cipher words 653/671 (97.3%), letter changed 18, doubtful 0.
  One row goes back to WAINUT against the 1 Dec layer (image 10: 48,9 "be adduced", 9 = a).
- 13:41 Outside test with the clear copy (`scripts/clear_copy_test.py`): 636 of 671 cipher words are the same as in the copy (94.8%), most of the
  other 35 are "ye" for "the"; signs laid on the copy's words 3406/3462 right (98.4%), 20 shuffled keys 16.7-26.3%. The copy also has "guarding
  by", without "against", which the clerk cancelled with dots on image 9. Codes by position in the copy: 4087 English, 5089 Bengal, 4600 European,
  4845 Fort William (one place each).
- 13:42 Independent checker started (subagent 6 of 8): 59 blind questions (47 changed numbers, 12 decoys), then the files and the counts.
- 13:44 Full reading written (`reading_2026-12-26.md`) and tested against the word-by-word files; the test showed three wrong clear words (some, of, and), seen on the image.
- 13:51 Independent checker finished: 44 of 47 changed numbers supported blind, 1 refused, 2 not visible; decoys 11 of 12. Taken back: 106 (image 12), 16 (image
  18). Added: a stop on image 16. "any" (image 17) now counted as a changed letter. Layer now 88 rows, 21 "doubt".
- Final count 1366/1385 (98.6%), cipher words 653/672 (97.2%); without the doubtful number changes 1349/1385 (97.4%), cipher words 636/672 (94.6%).
- Outside test after the last changes: 3406/3464 signs (98.3%), shuffled keys 16.7-26.2%.
- NOTES.md (new dated section only) and profile.json updated; `_check_profile.py barlow1807`: valid. Six subagents used. Nothing committed or pushed.
- 15:47 shwetank gupta judged the five most doubtful places on enlarged crops: 96 over an earlier 53 (image 14), 77 (image 11), 37 (image 13), 51 (image 12), 30 (image 7).
  All five are the values in use. Not a blind test (value and word were known), so the "doubt" marks and the counts stay.
- 15:52 Full texts written by `scripts/build_docs_2026-12-26.py`: numbers, unedited decryption and marked reading with the same line numbers; the key applied to the
  numbers gives the decryption (186 lines, 699 runs). `codes_2026-12-26.tsv` added. "Transcription doubts" list (26 lines) added to NOTES.md. profile.json now points to the new files.
- 15:52 Correction: the notes said that the read bar is met. That is so only by this folder's measure (97.2%). By the strict rule of README Conventions (19 Nov
  2026, a supplied letter is a hole) the key alone gives 274 of 672 cipher words in full (40.8%). Notes and profile corrected; the class stays "read in part".
