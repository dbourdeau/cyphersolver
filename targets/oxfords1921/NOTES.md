# Two British Army Playfair telegrams, Co. Tipperary, 11 and 14 December 1921 (Oxfordshire regiment), copied by I.R.A. intelligence

Status: read in part (Andrew Beling, with AI agents, 14 Dec 2026). 23 of 28 words come out of the key unchanged (the place-name comes out as Kilenfaule, the encipherer's spelling of Killenaule, counted as read); the 5 holes are rebels, who and likely (one restored pair each) and "you get" (two words sharing one restored pair). Each restored pair is one cipher letter away from the copy; whether the slip was the encipherer's, the telegraph's or the I.R.A. typist's cannot be told. The key is the Playfair square of the keyword HALCYON, found by a frozen dictionary search and, independently, by keyword-free annealing on both messages together (an equivalent square). The dictionary result scores 1.57 per quadgram above the best of 20 shuffled controls; the annealing result alone is only 0.21 above its 5 controls (under the pass mark), but it reached the same square. No person has checked the reading; the second transcription and the reading check were made by independent AI readers of ours (below).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Who read it before

**Published first by Drew Carlson, *Police and army ciphers of the Irish War of Independence, 1920-1921*, version 1.0, Zenodo, 11 December 2026 (https://doi.org/10.5281/zenodo.25100937)**, who reads both messages (keyword HALCYON). Our first version is of 14 December 2026, a few days later and, as far as our notes show, without sight of his paper: a second, separate solution. We found it only on 2 January 2027: our search had not covered Zenodo.

No reading is in the file. The intelligence officer of the 2nd Southern Division, I.R.A., typed the two messages, with three others, into his despatch No. L 54 to G.H.Q. of 20 Dec 1921 ("during my absence, the following messages arrived"), without a reading. Mulcahy (Bureau of Military History WS 1468, p. 8) says of 1920-21 that "the military used playfair code ... almost impossible to decipher without the key". Not in this repository (catalogue, targets, issues and pull requests searched 14 Dec 2026). Related targets of ours from the same papers, in separate pull requests: nenagh1921, aerial1921. Two more British Army Playfair messages, each in its own key, have their own folders: [cahir1921](../cahir1921/NOTES.md) (message (4) of the same sheet, PAKSTER) and [mullinahone1921](../mullinahone1921/NOTES.md) (5 Feb 1921, YAPOCK).

## Document

- **Archive:** Military Archives (Óglaigh na hÉireann), Dublin, Collins Papers, IE-MA-CP-05-02-01 (2nd Southern Division and the Director of Intelligence, G.H.Q., Jul 1921 - Jan 1922), PDF p. 104 (archive no. CIV): https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_05_02_01.pdf#page=104
- **Images:** the archive's free online PDF. No image or crop is copied here.
- **The sheet:** typed purple carbon, "December 20th 1921", No. L 54, to D. D/I, G.H.Q., stamped 23 DEC 1921. Para. 5 lists: (1) 11/12/21, To O/C, Oxfords, Killenaule, From O/C, Oxfords, Tipp. [this target, O1]; (2) 14/12/21, To O/C, Troops, Killenaule, "Ftom Oxfordshires, Tipp." [O2]; (3) 15/12/21, From O/C Green Howards, open code words (PART MUTT ... DUBLIN MARY JEFF NELLIE), not a cipher; (4) From Brig. Tipp to Troops, Cahir, a 54-letter cipher in another key (not read here; see [cahir1921](../cahir1921/NOTES.md)); (5) a police message of 17/12/21 in clear. Para. 8: "This machine is about gone, so please excuse irregularities in typing."
- **Oxfords:** the copy names the unit only as "Oxfords" and "Oxfordshires"; which battalion of the Oxfordshire and Buckinghamshire Light Infantry is not established here.

## System and key

- **Playfair**, 5 x 5 square, I and J together, from the keyword HALCYON: HALCY / ONBDE / FGIKM / PQRST / UVWXZ (`key.txt`; `playfair.py` decrypts). Mulcahy's statement that the military used Playfair fits.
- **One key for both messages:** both come from the Oxfordshires at Tipperary to Killenaule, three days apart, and the frozen plan tested them together. Each also reads with the key on its own (O1 and O2 separately in `work/run_keyword.txt`: halcyon tops both).
- **O2 has 45 letters,** one too many for Playfair; the plan tested dropping the last and dropping the first letter; dropping the last (Z) reads, and Z is left as an open unit.
- **Message (4), "From Brig. Tipp"** (54 letters, J used for I) does not read with HALCYON; the dictionary keyword PALSTER (`work/run_keyword_O4.txt`) gives fragments such as SEVENTY TWO HRS ... TO MOVE TO ENG.., only 0.33 per quadgram above its best control (`work/run_kcontrols_O4.txt`) and not a reading; it is not part of this target. Read in part on 22 Dec 2026 with another square, PAKSTER: [cahir1921](../cahir1921/NOTES.md).

## Method

All work was done on 14 Dec 2026 by AI agents (Claude Opus 5.5) run by Andrew Beling. Files are in `work/` (see `work/README.md`).

1. **Triage (before the plan):** O1 80 letters, IC 0.050; O2 45 letters, IC 0.057; no doubled letter falls inside a digraph at the natural alignment, as Playfair requires.
2. **Transcription.** Two transcriptions from 4x renders: the lead agent's, and a blind one by an independent AI reader (Claude Opus 5.5 subagent, 14 Dec 2026). Both have 80 + 45 letters and agree on all of them; Apple Vision OCR agrees too.
3. **Plan.** `work/PLAN.md` (keyword squares from 19 police keywords, 42 context words and /usr/share/dict/words; Playfair annealing in C, `pfsa.c`; plants; controls; pass mark) was hashed in `work/FREEZE.sha256` at 07:22:24 UTC and timestamped by DigiCert (RFC 3161) before any decoding.
4. **Tool first** (`work/run_plants.txt`): the keyword search found the planted key at 80 and 54 letters; annealing recovered three of three plants at 80 + 44 letters (two messages, one key) and none at 80, 54 or 82 letters alone. So annealing decides only the two messages together.
5. **Run.** K (`work/run_keyword.txt`): the dictionary word HALCYON gives the best square for O1, for O2 (last letter dropped) and for both together: -5.226 per scored quadgram. S (`work/run_anneal.txt`): annealing with no keyword on both messages together reached -5.226 with the square WXZUV / LCYHA / BDEON / IKMFG / RSTPQ, which is the HALCYON square with rows and columns shifted cyclically (the same Playfair key). 
6. **A fix after the freeze:** pf.py did not read cipher J as I (pfsa.c did); the K run stopped on message (4), which has J, after O1 and O2 had run. One line was fixed (`work/pf.py` is the frozen file and `work/pf_fixed.py` the fixed one; `work/PLAN_ADDENDUM.md` records it). The O1 and O2 results come from the frozen code.
7. **Controls** (`work/run_kcontrols_O1O2.txt`): 20 shuffles of the 124 letters through the keyword test: best -6.797. Margin 1.571 per scored quadgram (pass mark 0.25). The plan's annealing controls (5 shuffles of the same letters through S, run after the target; `work/run_sacontrols_O1O2.txt`): best -5.434, so S's own score (-5.226) is only 0.208 above them, under the 0.25 mark: annealing on 124 letters does not pass by score alone. What it adds is that it reached the HALCYON square itself; the pass rests on K.
8. **Reading check:** an independent AI reader (Claude Opus 5.5 subagent, 14 Dec 2026), given only the decrypted pairs, split them into the same words and proposed the same restorations (rebels, who, likely; you get), with 81% (O1, counting the place-name) and 86% (O2) of letters in words as decrypted (`work/independent_reading.txt`). Pass mark (80% lead, 70% independent): met on the two messages together (103 of 124 letters, 83%, with Kilenfaule counted as the place-name; strictly, without it, 93 of 124, 75%, and O1 alone 55 of 80, 69%).

## Transcription doubts

The two transcriptions agree on every letter. Four cipher pairs give a garbled plaintext pair; each was compared again with the page of the PDF (by the pull-request reviewing agent) and is as typed, so the copy's letters are kept. The typist's struck group at the start of line 2 of O1 is a cancelled duplicate of TPFUT.

- PO (O1, rebels) - read: PO; checked: image, decode, transcription; gives fh where the sense needs be; DO is the only cipher pair that gives be.
- HL (O1, who) - read: HL; checked: image, decode, transcription; gives ya where the sense needs wh; UL is the only pair that gives wh.
- MP (O1, likely) - read: MP; checked: image, decode, transcription; gives ft where the sense needs ke; MD is the only pair that gives ke.
- YF (O2, you get) - read: YF; checked: image, decode, transcription; gives hm where the sense needs ug; VF is the only pair that gives ug.

Each needed pair is one letter away from the copy. Whether the slip is the I.R.A. typist's (whose machine was "about gone") or the Army encipherer's cannot be told.

## Remaining gaps

- O1 re[be]ls, [wh]o and li[ke]ly, one restored pair each - blocker: needs-physical-access; the only witness is the I.R.A. typed copy, and no Army original or telegraph form is known.
- O2 yo[ug]et ("you get"), one restored pair - blocker: needs-physical-access; the same limitation.

Context, not reading gaps: which Oxfordshire battalion this was, and who sent and received the messages, is not established. The place-name decrypts as Kilenfaule (Killenaule); it is counted as read, as the encipherer's spelling. Counted strictly it would be a hole as well (22 of 28 words).

## Escalation

- [x] siblings: message (4) on the same page, a different key; not read here (fragments only); see [cahir1921](../cahir1921/NOTES.md). PDF p. 100, the same key: [fermoy1921](../fermoy1921/NOTES.md) (Andrew Sabo, issue #4332).
- [x] clear-pages: the clear messages in the same despatch were read for context.
- [x] known-keys: the 19 R.I.C. keywords of 1921 from the Collins Papers are not this key.
- [x] print: Mulcahy (BMH WS 1468 p. 8) on military Playfair; no printed reading of these messages found.
- [x] key-rebuild: found by the dictionary search and independently by keyword-free annealing.
- [x] retry: 15 Dec 2026, each of the four garbled pairs tried against every cipher pair under the square: exactly one gives the letters the sense needs, and it differs from the copy in one letter. The copy's letters are kept and the four stay marked.

## Independent check, 20 December 2026

A third AI reader of ours (Claude Opus 5.5), given only the page images of IE-MA-CP-05-02-01 p. 104 and no transcription, key or reading, transcribed both messages again: 80 + 45 letters, identical to `transcription.txt`, with the struck group read as a cancelled TPFUT as before. A separate script of ours rebuilt the HALCYON square from the keyword and decrypted that transcription: 15 of 18 words of O1 and 8 of 10 of O2 come out unchanged, 23 of 28 as recorded. The words given literally by the key in O1 are: ref, today's, Irish, papers, stop, report, in, Kilenfaule, area, are, to, back, up, de, Valera; rebels, who and likely each rest on one restored pair. The summaries in `profile.json` and the modern English in `reading.md` now carry the same brackets as the readings. No person has checked this. The blind transcription, the script and its output are in `verification/`.
