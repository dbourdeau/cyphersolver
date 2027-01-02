# Royal Irish Constabulary cipher telegram, County Inspector, Nenagh, to the District Inspector, Newport, 16 May 1921

Status: read (Andrew Beling, with AI agents, 14 Dec 2026). 24 of 24 words come out of the key uncorrected (102 of 102 letters; the first three and last three letters are dummies by the period rule). The first planned test passed: a reciprocal alphabet recovered from the cipher text alone, under a plan frozen and timestamped before any decoding, 0.97 per letter above the best of 20 shuffled controls. The key turns out to be the keyword PASTURE set out in the layout G.H.Q. Intelligence taught this brigade (22 Jan and 9 Mar 1921). No person has checked the reading; the second transcription and the reading check were made by independent AI readers of ours (below).

## Who read it before

**Published first by Drew Carlson, *Police and army ciphers of the Irish War of Independence, 1920-1921*, version 1.0, Zenodo, 11 December 2026 (https://doi.org/10.5281/zenodo.25100937)**, who reads this telegram (keyword PASTURE). Our first version is of 14 December 2026, a few days later and, as far as our notes show, without sight of his paper: a second, separate solution. We found it only on 2 January 2027: our search had not covered Zenodo.

In 1921 nobody read it, as far as the file shows. The Intelligence Officer of Tipperary No. 1 Brigade copied the telegram into his despatch of 17 May 1921 because he "cannot strike on the keyword". G.H.Q. Intelligence (Michael Collins's department) answered on 23 May 1921: "Sorry I could do nothing with the message contained in para. 2 of yours of the 17th" (same file, PDF p. 37). It is not in this repository (catalogue, targets, issues and pull requests searched 14 Dec 2026 for Nenagh, Newport, Collins Papers, IE-MA, RIC). The only other Collins Papers cipher here is `targets/gowna1920` (Larry Beck, issue #829; Brandon Murphy, PR #1388), a police telegram of May 1920 in the same system. Mahon and Gillogly, *Decoding the IRA* (2008), deal with the I.R.A.'s own transposition ciphers of the later 1920s and 1930s from the Twomey papers at UCD, not with police telegrams of 1921; the book itself was not seen, its coverage is taken from the publisher's description and reviews.

## Document

- **Archive:** Military Archives (Óglaigh na hÉireann), Dublin, Collins Papers, IE-MA-CP-05-02-18: communications between Tipperary No. 1 (North Tipperary) Brigade and G.H.Q. Intelligence, 21 Dec 1920 to 18 Jul 1921, 46 PDF pages. The cipher is on PDF p. 33 (archive number XXXII, brigade page 19): https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_05_02_18.pdf#page=33
- **Images:** the archive's free online PDF of the file. No image or crop is copied here.
- **The sheet:** the Brigade I/O's handwritten despatch "To D/I, G.H.Q., Dublin" from "Bde. H.Q., Nenagh", dated "May 17th 192[?]" (the last figure is a 0 with a 1 written over it; the G.H.Q. stamp "21 MAY 1921" and the reply of 23 May 1921, which calls "yours of the 17th" page 19, the number on this sheet, fix the year), para. 2: "The following passed through yesterday. I beleive [so] it is important, but cannot strike on the keyword." Then "To D.I., Newport.", the cipher in block capitals (six lines, groups of five), and "C/I. Nenagh." So: the County Inspector at Nenagh to the District Inspector at Newport, Co. Tipperary, 16 May 1921, taken from the telegraph.
- **Context in the same file:** G.H.Q. Intelligence sent this brigade the police keywords and the rules for the letter cipher: PORTSAID (22 Jan 1921, p. 6, with the rule that "the first three letters and the last three letters are invariably dummies, and the divisions in the words make no difference. These divisions exist for Post Office purposes of charging"), PERSIAN GULF (p. 14), CUMBERLAND (9 Mar 1921, p. 18, with the table PERSIANGULFBC over ZYXWVTQOMKHDC as the "absolutely invariable" way to set the alphabet out), and on 1 Jul 1921, answering a despatch of 15 June, wrote "try SICAMORE" (p. 41: "it is not now always possible to get these words ... They have decentralised the thing"). No keyword for May is given in the file.

## System and key

- **Simple substitution with a reciprocal alphabet** (`key.tsv`), the police "letter cipher": A-Y, B-N, C-M, D-L, E-O, F-K, G-I, P-Z, Q-R, S-X, T-W, U-V; H stands for itself; there is no J.
- **The key is the keyword PASTURE in the period layout:** write the keyword, then the unused letters in alphabetical order (J left out) to make 13: PASTUREBCDFGH; under the first twelve write the remaining twelve letters in reverse order: ZYXWVQONMLKI; the thirteenth, H, stands for itself. This is the layout of G.H.Q.'s letter of 9 Mar 1921 (PERSIANGULFBC / ZYXWVTQOMKHDC) and of Sharkey's printed CUMBERLAND example (Bureau of Military History WS 1100, p. 9), and the INTERVAL key of `targets/gowna1920`. `work/keyword_check.py` rebuilds the key from PASTURE exactly; of the words in /usr/share/dict/words only PASTURE and PASTURER (repeated R dropped) give it.
- **Order of work:** the key was recovered by the solver first; PASTURE was found afterwards by testing the layout, as the plan's descriptive item 4. It was not used in the solve.
- **The keyword in a period source (found after the solve):** G.H.Q. Intelligence to O/C Louth Brigade, 15 Apr 1921 (Collins Papers IE-MA-CP-05-02-25, PDF p. 13, typed), para. 5: "For the keywords, it would be worth while trying REMOVAL and PASTURE." ([link](https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_05_02_25.pdf#page=13)) So PASTURE was a police keyword G.H.Q. knew of a month before this telegram. This page was found on 14 Dec 2026 after the solve and the keyword search, by a page-by-page scan of the brigade files; it played no part in the solve.
- **What the telegram itself fixes:** 22 distinct cipher letters occur in all 108 letters, 20 in the 102-letter body (cipher P only in the dummies ZPZ and SZP, cipher S only in SZP); cipher F, I, J, R never occur, and their values (k, g, j, q) come from the reciprocal pairing and the PASTURE layout alone.
- **Dummies:** the first three letters (ZPZ, giving pzp) and the last three (SZP, giving xpz) are dummies, as G.H.Q.'s letter of 22 Jan 1921 says and as Patrick Mulcahy describes for the Clare police ciphers ("after crossing out the first three letters (which were always 'dead')", BMH WS 1468, p. 8).
- **Spelling:** a doubled letter is written once (wil, arive, Birdhil, met for meet), the habit also seen in the Gowna telegram. The reading keeps the cipher's spelling.

## Method

All work was done on 14 Dec 2026 by AI agents (Claude Opus 5.5) run by Andrew Beling. Files are in `work/` (see `work/README.md`).

1. **Find.** The Military Archives' Collins Papers search (terms cipher, ciphers, codes, figure, enemy messages) led to this file; its catalogue note says it concerns "how messages can be interpreted using an alphabet and figure cipher". Page text was machine-read (Apple Vision OCR) to find blocks of cipher groups; p. 33 held this one.
2. **Transcription.** Two transcriptions from 4x renders of p. 33: the lead agent's, and a blind one by an independent AI reader (Claude Opus 5.5 subagent, 14 Dec 2026) given only the images. They agree on all 108 letters (`transcription.txt`; `work/blind_transcription_T2.txt`).
3. **Plan.** `work/PLAN.md` (hypotheses H1 reciprocal, H2 general substitution, H3 variants; controls; a three-part pass mark plus one descriptive item) was hashed with the transcription, solver and plants in `work/FREEZE.sha256` at 05:48:18 UTC and timestamped by DigiCert (RFC 3161, `work/FREEZE_digicert.tsr`, granted 05:48:18 GMT), before any decoding of the target. The page had been opened and transcribed before the plan was written; the decode had not been run.
4. **Tool first.** `work/plants.py`: ten police-style English messages of 96-105 letters with three dummies at each end, enciphered with random reciprocal keys and with products of two reciprocal keys: 10 of 10 recovered in each mode (90% or more of letters).
5. **Solve.** H1, the first planned test: simulated annealing over reciprocal alphabets on English 4-grams, 40 restarts, on letters 4-105. Best -4.417 per letter; 40 of 40 restarts reach the same key (`work/run_H1.txt`, `work/run_controls.txt`). H2 and H3 were not needed.
6. **Controls.** 20 shuffles of the same 102 letters, solved the same way: best -5.385 per letter (mean about -5.62). Margin 0.968 per letter (pass mark 0.25).
7. **Reading check.** An independent AI reader (Claude Opus 5.5 subagent, 14 Dec 2026), given only the 102-letter decode, split it into the same words and put 102 of 102 letters in English words or names (pass mark 70%; ours 100%, pass mark 80%) (`work/independent_reading.txt`).
8. **Pass mark:** all three parts met (score margin, reading by us and by the independent reader, key stability); the keyword fit (plan item 4) is descriptive, not part of the pass.

## Transcription doubts

- The nine G's (L1 group 4 letter 1; L2 g3 l3, g4 l2; L3 g1 l1, g2 l2, g3 l1, g4 l2; L5 g3 l5, g4 l3) - read: G; checked: image, decode. The writer makes G like a 9 or a hooked S; his S (SZP, line 6) is a different shape. Both readers read G; read as S they give no words.
- L3 g3 l2 and g4 l3 (D with a stroke across the top; D drawn as a triangle) - read: D; checked: image, decode. Both give l, in Birdhi(l) and rai(l) (groups GDNAQ = ilbyr, YGDYN = ailab); D is also the l of "constable lenihan" elsewhere, so the reading does not hang on these two.
- L4 g1 l2-3 (V with a blot of ink on its right stroke, not a separate dot; W with a long last stroke, not a bar) - read: V, W; checked: image, decode; decodes u, t: EVWXO gives "outse", the end of "about" and the start of "seven".

Not a sign doubt: on line 6 the writer puts a stop after QOZDA and a stop under the P of SZP, then a dash; punctuation, not letters.

## Outside check, 29 December 2026

Bryce Adams, with Antigravity / Gemini, copied all 108 cipher letters from PDF p. 33 before opening the files here, by their account, and found no difference (issue #4964). The key table built again from the rule gives the same 24 words. They also corrected the count of distinct letters in the body (20, not 21; counted again here) and three details of the sheet (looked at on the scan here). The check was made by an AI model under a person's direction; no person is recorded as having compared the letters by eye.

## Remaining gaps

None in the reading: 24 of 24 words come out of the key, and no code group or letter is left unread.

Outside the reading:

- The text is the I.R.A. officer's hand copy. No police original or Post Office form is known; the copy's letters all decode, so no copying slip shows.
- Constable Lenihan is not identified further, and the date rests on "yesterday" in a despatch of 17 May 1921.
- Not done: other brigade intelligence files (IE-MA-CP-05-02-xx, 04-xx) say they hold police ciphers; not all were searched page by page. Such messages would be targets of their own.

## Escalation

- [x] siblings: the same file's other cipher messages were looked for: the despatches of 14 and 18 Jan, 18 Feb and 19 Jun 1921 refer to cipher messages sent to G.H.Q. that are not in the file (only G.H.Q.'s readings of some survive).
- [x] clear-pages: G.H.Q.'s letters on the system and keywords (pp. 6, 14, 18, 26, 41, 42) were read.
- [x] known-keys: PORTSAID, PERSIAN GULF, CUMBERLAND, SICAMORE (this file) and INTERVAL (gowna1920) are not this key; PASTURE is named as a keyword to try in G.H.Q.'s letter to Louth Brigade of 15 Apr 1921 (IE-MA-CP-05-02-25 p. 13).
- [x] print: Archer (BMH WS 819 pp. 18-19), Sharkey (WS 1100 pp. 9-11) and Mulcahy (WS 1468 p. 8) describe the system; none gives this message.
- [x] key-rebuild: recovered from the cipher text alone and then matched to PASTURE.
- [n/a] retry: every letter decodes; there is no unread group or doubtful reading left.
