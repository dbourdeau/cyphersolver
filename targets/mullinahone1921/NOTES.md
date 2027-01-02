# A British Army Playfair telegram, Troops, Mullinahone (Co. Tipperary), 5 February 1921, copied by the I.R.A.

Status: read in part (Andrew Beling, with AI agents; planned on 14 Dec 2026 but never run that day, key found on 22 Dec 2026). 10 of 18 words come out of the key unchanged, with a hole in every sentence, so this is a partial reading at its low edge: "Cave search [... 3]. Watch Private Smith [..] nu[mb]er one Coy [..] he giving away informat[io]nz [..]". The key is the Playfair square of the keyword YAPOCK. It scores above all of 400 shuffles run through the same two-stage search. A fresh AI reader, told only that the strings were decipherment outputs of early twentieth-century English telegrams, most of them on scrambled input, picked it as genuine among 24 control decodes. No person has checked the reading.

We call the message W2, its label in our plan of 14 Dec 2026. The first message on the same sheet is a police telegram in another cipher, Brice Dudout's waterford1921 (PR #3131); it is not part of this target. Two other targets hold British Army Playfair messages from the Collins Papers, each in its own key: [oxfords1921](../oxfords1921/NOTES.md) (HALCYON) and [cahir1921](../cahir1921/NOTES.md) (PAKSTER).

## Who read it before

No reading is in the file, and none is known. The O/C East Waterford Brigade, I.R.A., sent the copy to the Director of Intelligence, Dublin, on 7 Feb 1921; G.H.Q.'s note in ink says "Neither of above will work." Mulcahy (Bureau of Military History WS 1468, p. 8) says of 1920-21 that "the military used playfair code ... almost impossible to decipher without the key". In this repository, the waterford1921 page notes that this message is ours; no other reading is known.

## Document

- **Archive:** Military Archives (Óglaigh na hÉireann), Dublin, Collins Papers, IE-MA-CP-05-02-12, PDF p. 4 (archive no. IV): https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_05_02_12.pdf#page=4
- **Images:** the archive's free online PDF. No image or crop is copied here.
- **The sheet:** typed; the O/C East Waterford Brigade, I.R.A., to D/I Dublin, 7 Feb 1921 ("I enclose herewith copies of enemy coded telegraph messages"), stamped received 10 FEB 1921. The first message ("FROM D. I.") is the police cipher; the second, "7.5 P.M. 5/2/21 ... TROOPS. MULLINAHONE.", is this one. Mullinahone is a village in South Tipperary, about 25 km north-east of Clonmel. The copy does not name an addressee.

## System and key

- **Playfair**, 5 x 5 square, I and J together, from the keyword YAPOCK: YAPOC / KBDEF / GHILM / NQRST / UVWXZ (`key.txt`; `playfair.py` decrypts). Yapock is an English word, the water opossum, also spelled yapok. YAPOK and the other near squares read worse; no word or two-word phrase tried gives a better square (`work/tries_*_top40.tsv`), and no single exchange of two cells improves it (`work/run_w2_swaps.txt`). That the encipherer's keyword was YAPOCK is probable, not proved.
- **Lost letters:** the copy has three short groups (KUES, "L LBH", "CQL T") and "aaa" in lower case between ZYFUZ and VPZFI. Playfair needs pairs, and the copy as typed puts two doubled letters inside a pair, which Playfair cannot produce. Read as a lost letter after KUES, three unread letters for "aaa" (the typist's mark for what he could not read) and a lost letter at each typed gap, the text runs in step: the second part reads from VPZFI on. The place of the letter lost in KUES is not settled; the first part reads only "cave search".
- **FF** (RMBUY FFDSY): Playfair never produces a doubled pair, so one F is a slip in the copy. The pair HF would give "mb" (nu[mb]er); counted as a hole.

## Method

AI agents (Claude Opus 5.5) run by Andrew Beling. Files are in `work/` (see `work/README.md`).

1. **14 Dec 2026, the plan.** The message was in the frozen plan of oxfords1921 (`../oxfords1921/work/PLAN.md`, DigiCert stamp) in two forms: W2a as typed, and W2b with "aaa" as three unknown letters and one lost letter at each typed gap. The run stopped on a bug at the message now in cahir1921, before it reached this one, so no result was saved; our report of that day called the search a miss, which the saved files do not support.
2. **22 Dec 2026, second look.** We went back through that day's tests after Brice Dudout published the key of the police telegram on the same sheet (PR #3131), which our own search had ranked first and filed as a miss. Every keyword square of a 261,640-word list (229,520 squares) on the second part alone put YAPOK first, but under 3 of 200 controls (`work/run_w2_part2_allwords.txt`).
3. **Two-stage search** (`work/w2_twostage.py`): the best four words of the first stage and every string within two edits of them, over 16 placements of the lost letters. YAPOCK scores -5.203 per scored quadgram (`work/run_w2_target.txt`). The search was designed after its decode had been seen (`work/plan_addendum_2026-12-22.md`), so its controls repeat all of it: 400 shuffles of the letters through the same two stages (seeds 0-199 by one agent, 1000-1199 by a second) give a best of -6.139, none at or above (`work/run_w2_nulls_*.txt`).
4. **The lost letters** were placed by a rule written before any decoding, the plan's W2b. Only the letter lost in KUES was added on 22 Dec; no counted word depends on it.
5. **Keyword tries:** every word of the list and every pair of 258 vocabulary words (`work/w2_kw.py`): none beats YAPOCK.
6. **Blind reading check.** One fresh AI reader (Claude subagent, 22 Dec 2026) received 30 strings. It had no files; it was told only that they were outputs of a decipherment program on short English telegrams of the early twentieth century, that most were output on scrambled input, and that slips and a few meaningless letters might occur. There were four candidates (this message; cahir1921; elphin1921; a police message from Mitchelstown, not in this repository), two known-right decodes (O1 of oxfords1921 and waterford1921) and 24 controls, each the best decode of the same search on shuffled letters. It called this decode genuine (92), found both known decodes, called no control genuine and rejected the Mitchelstown candidate (`work/blind_sheet.txt`, `blind_sheet_key.tsv`, `blind_reader.md`).
7. **Held-out part** (suggested by the cold check below, rerun with our own code; `work/run_halves.txt`): on the last 30 letters alone YAPOCK scores -4.900, above all 229,520 squares of the word list (best -5.515) and 200,000 random squares; the unused first 58 letters then read "cave search ... watch private smith ... one coy". The square was found on the whole text, so this shows that each part carries the key, not a search made blind to the other part.
8. **Image check** (22 Dec 2026): compared again with the page of the PDF; all letters as transcribed.
9. **Cold check** (22 Dec 2026) by an AI agent of ours that did not build this: its own transcription from the PDF (82 letters agree), its own decoder and 4-gram table, 3,000 shuffles each of letters and of pairs (best -5.823 and -5.782 against -4.982 for the message); counts confirmed.

## Transcription doubts

- First letter - read: Y; checked: image, decode; with Y the first pair gives "ca" of cave; on an enlarged crop the mark inside the Y is the opening quotation mark retyped (the same two short tapered strokes as the quotation mark above it), not a T; the Y is certain.
- KUES, "aaa", "L LBH", "CQL T" - read: as typed, with lost letters marked '?' (System and key); checked: image, decode; the text runs in step with the letters placed so, but the place of the one lost in KUES is not settled.
- FFDSY - read: FF; checked: image, decode; a doubled pair cannot come out of Playfair; HF would give "mb" (nu[mb]er).

## Remaining gaps

- The first part after "cave search" (elaeydxk ... uckz, at least three words) - blocker: needs-physical-access; the copy has a lost letter in KUES whose place is not settled and three letters the typist could not read ("aaa").
- The f after Smith, nu[mb]er, the pair after Coy, informat[io]n and the closing letters - blocker: needs-physical-access; lost or slipped letters in the copy (FF, the typed gaps); no Army original or telegraph form is known.
- The keyword: YAPOCK gives the square; that the encipherer wrote it is not established - blocker: no-key-material; no list of British Army Playfair keywords for February 1921 is known.

Context, not a reading gap: Private Smith and his company are not identified.

## Escalation

- [x] siblings: the police message on the same sheet is waterford1921, another cipher; YAPOCK was tried on the three messages of oxfords1921 and cahir1921 and reads none.
- [x] clear-pages: the covering letter and G.H.Q.'s note on the sheet were read.
- [x] known-keys: the 19 R.I.C. keywords of 1921 from the Collins Papers, HALCYON and PAKSTER do not read it.
- [x] print: Mulcahy (BMH WS 1468 p. 8) on military Playfair; no printed reading of this message found.
- [x] key-rebuild: the two-stage search and the keyword tries above.
- [x] retry: 22 Dec 2026, 16 placements of the lost letters; the message checked again on the image.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Mullinahone, 5 February 1921](https://www.ww1ciphers.com/m/3880) (his count: deciphered). 94% of his words stand without brackets; our key on our transcription gives 61% letter for letter. The folder has a stricter count of its own (a word on a rare, probable or corrected cell is a hole), which its replay holds the profile to. State kept (read in part).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Mullinahone, 5 February 1921](https://www.ww1ciphers.com/m/3880). 94% of the words of his text stand without brackets. Our own key on our own transcription gives 61% letter for letter. State kept: no higher state by our count.
