# Two Royal Irish Constabulary cipher telegrams, Strokestown and Elphin (Co. Roscommon), 11 August 1921

Status: read in part (Andrew Beling, with AI agents; tested and filed as a miss on 14 Dec 2026, key found on 22 Dec 2026). 14 of 20 words come out of the key unchanged. The reply (E2) is read under the short-text floor (5 of 7 words, 2 holes); the District Inspector's question (E1) is read in part (9 of 13 words, 4 holes). The key is the keyword ATHLONE in the alphabet layout G.H.Q. Intelligence circulated in 1921. All 294,487 keyword alphabets of a 261,640-word list were tried on both telegrams together: ATHLONE scores 0.74 per quadgram above the best of 1,000 shuffled controls run through the same search. A fresh AI reader, told only that the strings were decipherment outputs of early twentieth-century English telegrams, most of them on scrambled input, picked it as genuine among 24 control decodes, two known readings and one other candidate. No person has checked the reading.

## Who read it before

**Published first by Drew Carlson, *Police and army ciphers of the Irish War of Independence, 1920-1921*, version 1.0, Zenodo, 11 December 2026 (https://doi.org/10.5281/zenodo.25100937)**, who reads both telegrams (keyword ATHLONE). Our first version is of 22 December 2026, a few days later and, as far as our notes show, without sight of his paper: a second, separate solution. We found it only on 2 January 2027: our search had not covered Zenodo.

In 1921 nobody read them, as far as the file shows. The O/C North Roscommon Brigade, I.R.A., typed the two telegrams on a sheet headed "COPY." and sent it to the Adjutant General, G.H.Q., on 15 Aug 1921 (same file, PDF p. 27): "I cannot make them out. Please make out same and let me have result." No answer from G.H.Q. was found in the file. We tested the telegrams on 14 Dec 2026 under four frozen plans and filed them as a miss (`work/dec14/`). The second of those tests had reached most of the right alphabet, but the decode fell under the plan's mark of 80% of letters in words. Not in this repository (catalogue, targets, issues and pull requests searched 22 Dec 2026 for Elphin, Strokestown, Roscommon, Athlone and IE-MA-CP-04-36). Related targets of ours from the Collins Papers: nenagh1921, aerial1921, oxfords1921, cahir1921, mullinahone1921. The system was first set out here in gowna1920 (Larry Beck, issue #829; Brandon Murphy, PR #1388).

## Document

- **Archive:** Military Archives (Óglaigh na hÉireann), Dublin, Collins Papers, IE-MA-CP-04-36 (North Roscommon Brigade), PDF p. 26 (archive no. XXV): https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_04_36.pdf#page=26 ; covering letter p. 27.
- **Images:** the archive's free online PDF. No image or crop is copied here.
- **The sheet:** a typed copy. E1, headed "SGT ELPHIN.", dated "11/8/21", signed "D.I. STROKESTOWN.": the District Inspector at Strokestown to the Sergeant at Elphin. E2, headed "D.I. STROKESTOWN.", dated "11/8/21", signed "SGT ELPHIN.": the reply. Groups of five separated by stops.

## System and key

- **The police letter cipher:** simple substitution with a reciprocal alphabet (`key.tsv`): A-Z, T-Y, H-X, L-W, O-V, N-U, E-S, B-R, C-Q, D-P, F-M, G-K; I stands for itself; there is no J.
- **The key is the keyword ATHLONE in the period layout:** the keyword, then the unused letters in alphabetical order without J to make 13 (ATHLONEBCDFGI); under the first twelve, the remaining twelve in reverse order (ZYXWVUSRQPMK); the thirteenth, I, stands for itself. This is the layout of G.H.Q. Intelligence's letter to Tipperary No. 1 Brigade of 9 Mar 1921 (IE-MA-CP-05-02-18 p. 18), used in nenagh1921 (PASTURE), aerial1921 (MICHAEL) and gowna1920 (INTERVAL). G.H.Q.'s other set-up, of 22 Jan 1921, gives the same alphabet for this word (`work/key_check.py`), so the telegrams cannot tell which the sender used.
- **The layout's rules, checked on the telegrams** (`work/run_key_check.txt`): I is the only self-paired letter, and the eight cipher I's give i in window, ordinary (twice), motive and asigned; no J occurs; the first three and last three letters of each telegram are dummies (E1 NQB ... XCH, E2 YER ... KVZ), as G.H.Q.'s letter of 22 Jan 1921 (IE-MA-CP-05-02-18 p. 6) says.
- **ATHLONE:** an R.I.C. Divisional Commissioner sat at Athlone: the I/O Sligo's letter of 16 May 1921 (IE-MA-CP-04-31 p. 16, read on the page) copies a figure wire "sent by the Divisional Commissioner, Athlone, to the County Inspector, Sligo". Whether Roscommon was in his division is not checked here. That fit is context, not evidence used in the test. No period source naming ATHLONE as a keyword was found.
- **Spelling:** a doubled letter is written once (Murays, glas, asigned), as in nenagh1921 and gowna1920. The reading keeps the cipher's spelling.

## Method

1. **14 Dec 2026, the miss** (AI agents, Claude Opus 5.5; `work/dec14/`). The plan was frozen and timestamped by DigiCert before decoding. T1 tried the keyword layout over /usr/share/dict/words; ATHLONE is not in that list. T2 ran reciprocal annealing; in every restart it reached an alphabet that gives "murays ... orginary ... no motive", under the 80% mark. A second plan tried double-keyword layouts and missed. A keyword battery (the 19 keywords named in the Collins Papers, singly and in pairs) also missed. An exploratory general substitution, run after the plans, gave fragments. Filed as a miss.
2. **22 Dec 2026, the second look** (AI agents, Claude Opus 5.5; not blind). We went back through tests filed as misses after Brice Dudout published the key of a Waterford police telegram (PR #3131) that our own 14 Dec search had ranked first and filed as a miss. Reading the 14 Dec outputs, an agent worked out from their letter pairs that a keyword layout had to begin A T . . O N E, and saw ATHLONE. A plan was then written and hashed (`work/plan_2026-12-22.md`; not stamped by a timestamp authority).
3. **Search with controls.** The candidate list (`work/wordlist.py`, 261,640 words) adds about 960 Irish place, regiment and person names and every word of our machine reading of 21 Collins Papers files and three witness statements to /usr/share/dict/words. That machine reading (`ocr_words.txt`, 32,551 lines) is not kept here; `work/wordlist.py` gives its hash and how to rebuild it. That gives 294,487 distinct alphabets in both set-ups (`work/build.py`), scored on both telegrams together on English 4-grams (`work/srch.c`). ATHLONE ranks first at -5.276 per scored quadgram. The same search on 1,000 shuffles of the same letters: best -5.929 in the first run, -6.018 in a rerun with another seed by a second agent; none at or above in either run (`work/run_search_controls*.txt`).
4. **Blind reading check.** One fresh AI reader (Claude subagent, 22 Dec 2026) received 30 strings (`work/blind_sheet.txt`, key in `work/blind_sheet_key.tsv`, answers in `work/blind_reader.md`). There were four candidate decodes, two known-right decodes and 24 controls; each control is the best decode of the same search on shuffled letters. The reader had no files; it was told only that the strings were outputs of a decipherment program on short English telegrams of the early twentieth century, that most were output on scrambled input, and that slips and dummy letters might occur. It called this decode genuine (97). It found both known decodes, called none of the 24 controls genuine, and rejected the fourth candidate (a police message from Mitchelstown under another keyword, not part of this target).
5a. **Held-out half** (suggested by the cold check of 22 Dec 2026, rerun with our own code; `work/run_halves.txt`): E1 alone puts ATHLONE first of all 294,487 alphabets (-5.285; best of 200 shuffles of E1 through the same search -5.808), and E2, not used, then reads "rewire ordinary xlas no motive asixned". E2 alone also ranks ATHLONE first, but at 33 letters it does not beat its shuffles (2 of 200 as high).
5. **Image check** (22 Dec 2026): every group compared again with the page of the PDF, the slipped ones first; all as transcribed.
6. **Count** (`docs/_replay.py`): 20 words; 14 exact, 6 marked (one letter each, from the sense). Statistical validation (`validation.tsv`, `docs/_validate.py`): too short.

## Transcription doubts

- KWZLV, WZLZU (E1, glas twice) - read: KWZL; checked: image, decode, transcription; the key gives glaw, and glas would need E for the fourth letter; the same group of four letters stands in both places.
- TFVYI (E1, motive) - read: D in DSTSY-preceding group TFVYI DSTSY; checked: image, decode; the key gives motipe from cipher D; motive needs O.
- BTHWZ (E2, glas) - read: H; checked: image, decode; the key gives x, glas needs cipher K.
- EIHUS (E2, asigned) - read: H; checked: image, decode; the key gives x, asigned needs cipher K. With BTHWZ, the same slip twice in E2 (H for K).
- NQBIL (E1, opening) - read: NQBIL; checked: image, decode; after the three dummies, IL gives iw; with E for L, the same slip as in glaw, it gives is (i[s], a hole).

Whether a slip is the encipherer's, the telegraph's or the I.R.A. typist's cannot be told from a typed copy.

## Remaining gaps

- E1 i[s], gla[s] twice and moti[v]e, one letter each from the sense (the first three the same slip, L for E) - blocker: needs-physical-access; only the I.R.A. typed copy survives; the police originals or telegraph forms are not known.
- E2 [g]las and asi[g]ned, one letter each from the sense - blocker: needs-physical-access; the same limitation.

Context, not reading gaps: the Murray of "Murays broken window" is not identified. A search of the web for a report of the window (22 Dec 2026, two searches) found nothing; a local paper of August 1921 (Roscommon Herald, Roscommon Journal) was not seen.

## Escalation

- [x] siblings: the same sheet holds only these two telegrams; the file's other pages were read for context.
- [x] clear-pages: the covering letter (p. 27) was read.
- [x] known-keys: the 19 police keywords named in the Collins Papers, singly and as pairs, are not this key (`work/dec14/kwbattery_run_target.txt`).
- [x] print: Archer (BMH WS 819), Sharkey (WS 1100) and Mulcahy (WS 1468) describe the system; none gives these messages.
- [x] key-rebuild: the 14 Dec annealing reached most of the alphabet; the keyword was then found and tested against 1,000 shuffles.
- [x] retry: 22 Dec 2026, every slipped group checked on the image; each is typed as the key gives it, so the reading's brackets stay.
