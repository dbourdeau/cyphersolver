# Maury to Richard Taylor, Mobile, 19 and 22 November 1864

Status: read in part (14 read of 24 cipher words: 3 of 5 on 19 November, 11 of 19 on the 22 November copy; every gap
blocked from outside: a hole in the paper, a letter the encipherer did not write, and the copyist's errors). Contributed
by Andrew Beling (ajbeling), with AI agents, PR #1663 (10 Dec 2026). Write-up: `docs/maury1864b.html`.

Two telegrams from Maj. Gen. Dabney H. Maury at Mobile to Lt. Gen. Richard Taylor, in the Brent Collection of the Louisiana State Museum (Louisiana Historical Center, New Orleans, RG 55, LSM 8932.1 items 95 and 96). Both use the Confederate keyword COMPLETEVICTORY, run on continuously over the cipher letters, as in Maury's telegram to Beauregard of 13 November 1864 (`targets/maury1864`).

- **19 November 1864 (item 95)**, received copy on a Southern Telegraph Companies form. The four cipher groups give the strength figure: "My last field return exhibits **forty four hundred an[d] two** effective total." "Forty four hundred" is fixed by the key at the rule's own starting point; "two" needs one keyed letter (the D of AND) to be missing from the sheet. The rest is in clear: a raid from Pensacola captured a cavalry picket commanded by a lieutenant and returned to Pensacola. We found no written decipherment of this telegram; a pencil note on the back may be an earlier reader's trial of the key (Prior readers).
- **22 November (item 96)**, a copy on plain ruled paper dated "Mobile 22nd Nov 63". It is a second, defective witness of the telegram that the Rosenbach holds as a received copy with a decoded copy (AMs 434/16), already published by the Rosenbach in 2014. It bears on the length difference at the tenth group that `targets/maury1864` left open: the copy has the same twelve letters, so the two letters of REINFORCEMENTS were already missing in 1864 and were not lost by the exhibit transcription. Whether they were dropped by the encipherer or in transmission cannot be told, because it is not known whether this copy was made at Mobile or from the received copy.

## Frozen test: missed for both telegrams

The protocol (`verification/PROTOCOL.md`, sha256 4cdb734c…459c, RFC 3161 time stamp from timestamp.digicert.com at 17:03:02 GMT on 9 Dec 2026; FreeTSA was failing that day) fixed the rule, the key order (COMPLETEVICTORY, MANCHESTERBLUFF, COMERETRIBUTION), the measures, a 75% pass mark and two nulls of 1,000 each before any scripted decoding. The settled transcription was hashed and stamped at 17:06:18 GMT (`verification/freeze/settled.sha256`). One decode was then run (`verification/decode.py`, output `decode_v1.txt`).

| Telegram | Measure (frozen) | COMPLETEVICTORY | MANCHESTERBLUFF | COMERETRIBUTION | Null maxima (key shuffle / letter shuffle) | Verdict |
|---|---|---|---|---|---|---|
| 19 Nov | share of letters in English words of 3+ letters | 0.600 | 0.150 | 0.500 | 0.750 / 0.800 | missed |
| 22 Nov | letters agreeing with the period decoded copy | 58/115 (0.504) | 8/115 | 26/115 | 29 / 12 | missed the 0.75 mark; above both nulls |

The 19 November measure was too weak for 20 legible letters: any three-letter dictionary word counts, so shuffled decodes score high. The 22 November test missed because the frozen rule runs the key over the letters on the sheet, and the sheet lacks letters that the encipherer had keyed (below). Neither miss rules the key out.

Order of work, disclosed: the lead agent tried COMPLETEVICTORY by eye on the four short groups of 19 November while transcribing, before the protocol existed, and before settling item 96 had seen the Rosenbach exhibit text and the cipher re-encrypted from its decoded copy (our 6 Dec work). The blind second transcription (`verification/blind2/TRANSCRIPTION.md`) was made by an AI agent of ours (9 Dec 2026) that saw only the four scans. The order rests on local file times and on the two time stamps; the protocol was stamped before the settled transcription. The protocol refers to the settled hash as `freeze/settled96.sha256`; the file was written as `freeze/settled.sha256` and covers both items.

A third AI reader of ours (Claude Opus 5.5, 9 Dec 2026; the same model as the two earlier readers), an agent that had not built the package, transcribed both fronts from the scans before reading these files. On item 95 it read the same twenty letters, HCDIJ JHYM PWGRI?FOZ EAH, with the same hole. On item 96 it differed only inside the letter classes listed under Transcription doubts (T or I, M or N, W, N or U, G, J, Y or Q; it first read A for the U of JSWAKUZV and accepted U on the enlarged crop). It reran every script here twice with identical output and verified both time stamps against the DigiCert certificate chain.

`verification/decode.py` reads the system word list `/usr/share/dict/words`, which differs by machine (here Webster's Second, 235,976 entries, SHA-256 be41ad97…bab9) and is missing on many systems. `verification/words_used.txt` holds the 1,281 entries that the run actually found, and `verification/replay_decode.py` runs the unchanged `decode.py` (its SHA-256 is checked) with that file in place of the system list and compares the output with `decode_v1.txt` byte for byte. The frozen hashes do not cover `decode.py`; it is the file that was run.

## After the freeze: where the sheets and the key stream part

`check.py` (`python3 check.py`) replays both telegrams and lists every place where the key stream and the letters on the sheet part company (`EVENTS` in the script). These are findings after the freeze, not the registered test.

**19 November.** Under the strict rule the groups give FORTY / FOUR / HUNDR?DAN / PPD. If one keyed letter is missing at the end of the third group (the D of AND, which would have been S under key letter P), the fourth group gives TWO. How strong each step is:

- FORTY FOUR. The key, its fifteen-letter order and the starting point (C at the first cipher letter) were all fixed before this sheet was seen, by Maury's telegram of 13 November (`targets/maury1864`); nothing was tuned. At that starting point a 5-letter and a 4-letter number word arise from nine random cipher letters with a chance of about 3 in 10^12 (5 in 10^11 if any of the fifteen starting points were allowed), and at no other starting point do HCDIJ and JHYM give number words (`verification/posthoc95_phases.py`). The same check by simulation: of 100,000 shuffles of the fifteen key letters, none turns both groups into number words and ten turn one (`check.py`; `verification/posthoc95.py`). The lead agent's trial of the key by eye does not touch these nine letters: three transcriptions, two of them blind, read them identically.
- HUNDR?D AN. Follows on at the rule's own phase with no adjustment; one letter is under the hole.
- TWO. This is the weak step. It needs one keyed letter to be absent between the third and fourth groups; at the strict phase EAH gives PPD. EAH gives a number word at only one of the fifteen phases, the one a single skip gives, and three random letters would give some 3-letter number word at some phase about 3 times in 1,000. The skipped letter falls exactly where AND needs its D. The reading "two" is therefore likely but rests on that assumption, and the H of EAH sits on a pinhole (N gives TWS).

The sixth letter of the third group is under a hole in the paper; the key wants C there (for E of HUNDRED), and the blind reader's description of the remaining ink (a lead-in and a small closed loop) does not decide it.

The figure is of the same size as, not equal to, the printed returns. The abstract of Taylor's department for 20 November 1864 gives the District of the Gulf an effective total present of 3,726, from its return of 10 November, and notes that McCulloch's brigade in Florida did not report, its last return being 774 effective (Official Records, series I, vol. XLV, part 1, p. 1232). Together these make 4,500. Maury's telegram of 22 November gives "effective total now four thousand and eighty eight". The clear part of the telegram fits a Union report: Lt. Col. Andrew B. Spurling, Second Maine Cavalry, reports from Barrancas on 18 November 1864 a raid of 16-17 November to Pine Barren bridge that captured the pickets and a camp of the Fifteenth Confederate Cavalry, "including the lieutenant commanding", and returned to Barrancas, at Pensacola (Official Records, series I, vol. XLIV, pp. 418-419).

**22 November.** With the key phase taken from the word lengths of the period decoded copy, 87 of the 98 letters in groups of the expected length agree with the re-encrypted decoded copy. The differences:

| Where | Brent copy | Key replay | Kind |
|---|---|---|---|
| REINFORCEMENTS | FVGPTAGWIIBU | FVGPTAGNIFIIBU | two keyed letters missing; the Rosenbach exhibit prints the same twelve letters |
| THOUSAND (1st) | FWZGKEIL | FWZYLEIL | K for L also in the Rosenbach received copy (photograph): the error was already in the 1864 text |
| FROM, REINFORCEMENTS, POSSIBLE | W | N | in this hand W and N are both a hooked double arch (compare "Nov" and "Will" on the sheet); counted among the 11 differences where the replay wants N (FROM, POSSIBLE); FROM is a hole in the word count because the strict text has W |
| DESERTERS, FARRAGUTS, URGES | K K, H, Z | X X, X, X | the copy's X is miswritten; the Rosenbach photograph shows X X and X in the first two (URGES is beyond the photographed part) |
| FARRAGUTS, THOUSAND | G, G | Y, Y | the copy's Y is miswritten; the Rosenbach photograph shows Y |
| DESERTERS, POSSIBLE | T, J | V, I | copying errors |
| after FOUR | WMWFW | WMWF + FWZYLEIL CGR VGIVFN | the copy leaves out the groups for "thousand and eighty" and adds a W; PMZLO (EIGHT) then reads at the phase the omitted groups imply |
| GEORGIA | OGFXGC | OGHFXGC | one letter missing in the copy; the Rosenbach exhibit has OGHFXGC |

The copy also leaves out the clear words "force at Pensacola" that the received copy has after "contemplation". With those omissions, "92 W-Col 1552" at the foot, and the year written 63, item 96 is a later or office copy rather than the message as filed or received (inferred). Its year is 1864: the content is the Rosenbach telegram received at Montgomery on 22 Nov 1864, Taylor was promoted lieutenant general in 1864, and Fort Morgan was in Union hands from August 1864.

**The Rosenbach exhibit transcription** of the 22 November cipher (2014) agrees with the key replay at 102 of 122 letters in groups of the expected length. Its usual misreadings are P for S (FPETC, PZETH, LPER, TPDT, IPNA), T for J and N for W. The Brent copy agrees with the replay at LSER and SZEJH, where the exhibit has LPER and PZETH (the exhibit photograph also shows SZEJH), and with the exhibit photograph at FSETC. At JSDT and RKIUCPQQ (exhibit TPDT, RKIVCOQQ) the copy also agrees with the replay as settled, but there its letters are of forms this hand does not separate well (J or Y; U in an ink blot; Q, G or Y), and the received copy of that part is not photographed.

## Sources

- Louisiana State Museum, Louisiana Historical Center, Brent Collection, RG 55, LSM 8932.1 items 95 (19 Nov 1864) and 96 (22 Nov, "1863 (year may be incorrect)" in the inventory). Front and back of each were scanned for Andrew Beling by the Louisiana Historical Center on 9 Dec 2026, as a paid research copy. The scans are not public and are not included here. [Collection guide](https://louisianastatemuseum.org/louisiana-historical-center-manuscript-collection) · [Brent inventory, PDF p. 14](https://static1.squarespace.com/static/58092328579fb31efea7a49e/t/603819888712e72c6da19e0e/1614289292785/RG_055.pdf#page=14)
- Rosenbach Museum and Library, *The telegraphic history of the Civil War, 1861–1865*, AMs 434/16: received copy of 22 Nov 1864 and its decoded copy, transcribed on the exhibit. [Exhibit](https://civilwar.rosenbach.org/?p=4379) · [Photograph](https://civilwar.rosenbach.org/wp-content/uploads/2011/04/Telegram112264MaurytoTaylor10mp_thumb.jpg)
- Official Records, series I, vol. XLV, part 1, p. 1232 (abstract from return, 20 Nov 1864). [UNT Libraries page image](https://texashistory.unt.edu/ark:/67531/metapth142228/m1/1264/)
- Official Records, series I, vol. XLIV, pp. 418-419 (Spurling's report of the expedition from Barrancas to Pine Barren bridge, 16-17 Nov 1864). [Internet Archive](https://archive.org/details/warofrebellion0144rootrich)

## Prior readers

- 19 November: Taylor's headquarters presumably read it on receipt (inferred; no decipherment is written on the sheet or its back). The pencil "C m V" on the back is exactly what the fourth group, EAH, gives if the key is started again at C for that group (C, O, M against E, A, H); it may be a later reader's group-by-group trial of the key, which would also have given FORTY for the first group, or simply a note of the key's initials (inferred; the hand and date are unknown). The museum inventory describes the item as relative to troop strength, coded. Text searches of the Official Records, series I, vol. XLV, parts 1 and 2, vol. XXXIX, part 3 and vol. LII, parts 1 and 2 (OCR of the Internet Archive copies) found no text of the telegram; the Rosenbach exhibit has no 19 November item; the Louisiana Digital Library holds only the RG 55 inventory for this collection. We found no earlier decipherment.
- 22 November: deciphered at the time (the decoded copy filed with the Rosenbach received copy); published by the Rosenbach in 2014 with cipher and decoded text; key replay and the open tenth group in `targets/maury1864` (6 Dec 2026). On item 96 a later reader drew five grey pencil strokes between cipher letters. The four that fall inside groups (WG|TFMVFHL, RKIUC|PQQ, FVG|PTAGWIIBU, JS|DT) come after the 15th, 45th, 60th and 75th letters on the sheet, counting every letter as written; the fifth follows FWZGKEIL, at the 40th. Fifteen is the length of all three Confederate keys, and four strokes placed at random inside groups would all land on multiples of 15 about 3 times in 100,000 (7 of the 97 gaps inside groups are multiples of 15; (7/97) to the fourth power). This is inferred to be someone counting off a 15-letter key; the hand and date are unknown, and no deciphered words are written.
- Not seen: the Louisiana National Guard's Richard Taylor Papers (accession 1955.002.004) record 8, "Six Telegrams late 1864 addressed to L.G. Taylor from M.G. Dabney Maury reference ships in Pensacola Bay, etc.", also on Louisiana State Archives film reel LAG1.6. A copy or decipherment of either telegram may be there. [Guard Taylor inventory, p. 3](https://geauxguardmuseums.com/wp-content/uploads/2022/12/1955.002.004_richard_taylor_collection_finding_aid.pdf#page=3)

## The sheets

- **Item 95, front.** Printed form "THE SOUTHERN TELEGRAPH COMPANIES." (J. R. Dowell, Gen'l Sup't; W. S. Morris, Pres't, Richmond). "Received at" blank; year "186[4]" completed by hand; no hour. "By telegraph from Mobile Nov 19. To Lt Genl Taylor." Signed "D H Maury / Maj Genl"; "30 Words" lower left. A small two-part hole in the third cipher group. A thin lighter-brown "(" and "/" around the F of that group are later marks. **Back:** mirror show-through of the front; grey pencil "C m V" and "m S" written sideways along the right edge (see Prior readers). No written decipherment.
- **Item 96, front.** Plain blue-ruled paper, no form. "Mobile 22nd Nov 63"; "Lt Gen Taylor"; signed "D H Maury / Maj Genl"; "92 W-Col 1552" lower left (perhaps words, collect, charge: not established). Later grey pencil strokes divide several groups (see Prior readers); a pencil "P", a small pencil "e" above the P of the tenth group, and small ticks. An ink blot and a burnt hole before the tenth group; no letters are recoverable there, and the received copy has none. **Back:** mirror show-through of the front; two thread loops at the top edge; an upside-down pencil word at the top, perhaps "Dever"; faint offset "Lt Gen" from another sheet. No decipherment.

## Transcription doubts

- 19 Nov, group 3, letter 6 (under a hole in the paper) - read: ? (unread); checked: image, decode, transcription; the blind reader saw a lead-in and a small closed loop at the hole's edge ("e or o; C or E possible"); the key wants C (E of HUNDRED). Counted as a hole.
- 19 Nov, group 4, letter 3 - read: H; checked: image, decode, transcription; the crossbar falls on a pinhole, so the blind reader allowed N or U; H gives TWO, N gives TWS.
- 22 Nov, W/N in groups 3, 4, 7, 9, 11, 15, 17 and 18 - read: W; checked: image, decode, transcription; in this hand capital W and N are both a hooked double arch (compare "Nov" in the dateline with "Will" on line 17); both readers wrote W. The replay wants N in groups 3, 11 and 15 and W elsewhere.
- 22 Nov, group 8, letters 7-8, and group 16, letter 4 - read: Q; checked: image, decode, transcription; a broad oval with a long looped descender that matches neither this hand's G (JGMGM) nor its J (JSDT, TJ); the blind reader read G in group 8 ("by elimination; J or Y possible") and J in group 16. Q gives PRUDENCE and EFFECTIVE.
- 22 Nov, group 8, letter 4 - read: U; checked: image, decode, transcription; lower half in an ink blot, two pointed tops; the blind reader allowed M, N or W. U gives the D of PRUDENCE.
- 22 Nov, group 2 - read: N; checked: image, decode, transcription; a small letter between dashes at the line end; the blind reader allowed M or N. N gives the S of DESERTERS.
- 22 Nov, letters that differ from the replay (K K T in group 1, G H in group 4, G K in group 7, Z in group 9, J in group 15) - read: as written; checked: image, decode, transcription; both readers agree on each, so they are counted as errors of the copy, not doubts. The Rosenbach photograph shows the replay's X X V, Y X and Y at the first five of these.

## Image check (issue 2365, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all internal) checked the six cipher groups visible on the front of the received telegram (Rosenbach AMs 434/16) with the key `COMPLETEVICTORY`. Reproduced here by script: running the key through the 40 cipher letters of his six groups (`FSETCXXVN`, `NTHA`, `WYTFMVFXL`, `JGMGM`, `SZEJH`, `FWZYKEIL`) gives his literal outputs *DESERTERS*, *FROM*, *FARRAGUTS*, *FLEET*, *EIGHT* and *THOURAND*. His letter choices (N at the first dash, X before the L of the third group, J in `SZEJH`) agree with the notes above (the received copy's `XX`, `N` and `SZEJH`); his K near the right edge of the last group, which gives *THOURAND* where *THOUSAND* would need L, is his reading of the 640-pixel photograph and is not compared with the scan here. No key or reading change.

His "human review" is his own check with AI tools, not a second independent reader.

## Remaining gaps

- 19 Nov, HUNDRED: one cipher letter under a hole in the paper - blocker: illegible; no other copy of this telegram is known (the Louisiana National Guard Taylor Papers, record 8, are unseen; see Prior readers).
- 19 Nov, AND: the D is not in the cipher - blocker: illegible; the letter was never written on the received copy.
- 22 Nov copy: eight of its 19 cipher words (DESERTERS, FROM, FARRAGUTS, THOUSAND, URGES, REINFORCEMENTS, POSSIBLE, GEORGIA) have a miswritten or missing letter and are counted as holes; they read only with the Rosenbach received or decoded copy. The copy also lacks the groups for "thousand and eighty" and the clear words "force at Pensacola" - blocker: needs-physical-access; the continuation of the Rosenbach received copy (from "near") and its decoded copy are not photographed online.

## Escalation

- [x] siblings: Maury to Beauregard, 13 Nov 1864 (`targets/maury1864`), same key and rule; the neighbouring Brent items 94 and 97-106 (Maury's telegrams of 5 Nov to 9 Dec 1864) are not described as coded in the inventory and were not seen; the Louisiana National Guard's Taylor Papers, record 8 (six late-1864 Maury telegrams to Taylor), not seen.
- [x] clear-pages: the backs of both sheets checked; no decipherment on either. The Rosenbach decoded copy of 22 Nov used.
- [x] known-keys: COMPLETEVICTORY, MANCHESTERBLUFF and COMERETRIBUTION tried in that order (frozen test).
- [x] print: Official Records, series I, vol. XLV, parts 1 and 2, vol. XXXIX, part 3 and vol. LII, parts 1 and 2 searched by text for the 19 November telegram (not found); the abstract of returns for 20 Nov 1864 (vol. XLV, part 1, p. 1232) compared; the Union report of the Pensacola raid of 16-17 November found and compared (vol. XLIV, pp. 418-419).
- [x] key-rebuild: not needed; the key is complete and fixed. The places where the sheets lack keyed letters were located (`check.py`, EVENTS).
- [x] retry: every doubtful letter re-read on enlarged crops and regraded against the replay (Transcription doubts).

## Maintainer review (round 33, 10 Dec 2026)

- `check.py` and `verification/replay_decode.py` rerun: output as above (87/98 and 102/122; decode.py identical to
  `decode_v1.txt`). An independent decode of the 19 November groups with COMPLETEVICTORY from C gives
  FORTYFOURHUNDR?DANPPD, and TWO with one keyed letter skipped after AN, as stated.
- Both DigiCert replies verify (`openssl ts -verify`) against `freeze/protocol.sha256` and `freeze/settled.sha256`, and the
  four hashed files match them. The registered test missed; the reading rests on the post-freeze evidence above.
- Counted in words for the read bar: 14 read of 24 cipher words (the profile had given the letter share, 0.985, as
  `fraction_read`). TWO is counted as read: the skipped key letter is the D that AND needs, so one missing letter
  explains both; its H sits on a pinhole (N gives TWS).
- The scans are a research copy and were not seen at review. Same key as `targets/maury1864` (Maury to Beauregard,
  13 Nov 1864); kept as its own folder because the letters are another collection and recipient.

## Files

- `transcription_1119.txt`, `transcription_1122.txt`: diplomatic text of the fronts, line by line; cipher groups in `< >`.
- `ciphertext_1119.txt`, `ciphertext_1122.txt`: the groups.
- `decryption_1119.txt`, `decryption_1122.txt`: written by `check.py`; `{+..}` marks letters the key stream needs that are not on the sheet, `[x:W]` a letter with no place in it.
- `reading.md`: the two messages in modern form.
- `check.py`: the replay, the shuffled-key check and the word-by-word comparison with the Rosenbach exhibit text.
- `verification/`: the frozen protocol, the settled transcription, the blind transcription, the hashes and time-stamp replies, and the scripts and outputs of the registered run (`decode.py`), the post-freeze diagnostic (`diagnostic.py`) and the post-freeze number-word check (`posthoc95.py`), copied unchanged; added at the cold check: `posthoc95_phases.py` (all fifteen phases and the exact chances quoted above, output `posthoc95_phases_v1.txt`), `words_used.txt` and `replay_decode.py` (runs the unchanged `decode.py` without the system word list and checks `decode_v1.txt`). No script needs anything outside the folder except `decode.py` run directly.
