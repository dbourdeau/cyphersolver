# A British Army Playfair telegram, "From Brig. Tipp" to the Troops at Cahir (Co. Tipperary), December 1921, copied by I.R.A. intelligence

Status: read in part (Andrew Beling, with AI agents; square found on 14 Dec 2026 and set aside as a miss under our rule that 80% of letters must fall in words, taken up again on 22 Dec 2026). 10 of 14 words come out of the key unchanged: "All [... 2] held at seventy two hrs notice to move to Eng[la]nd [..]". The holes are the nine letters after "all" (two words at least), England (its pair holds a letter lost in the copy) and the closing letters. The key is the Playfair square of PAKSTER, which is the square of the word PALSTER with K and L exchanged. It scores above all 200 shuffles run through the same search of 3,459,914 squares. A fresh AI reader, told only that the strings were decipherment outputs of early twentieth-century English telegrams, most of them on scrambled input, picked it as genuine among 24 control decodes. No person has checked the reading.

We call the message O4, its label in our plan of 14 Dec 2026. Two other messages typed on the same sheet, O1 and O2, are in another key (HALCYON) and have their own folder, [oxfords1921](../oxfords1921/NOTES.md). A third Army Playfair message from the Collins Papers, in a third key (YAPOCK), is [mullinahone1921](../mullinahone1921/NOTES.md).

## Who read it before

**Published first by Drew Carlson, *Police and army ciphers of the Irish War of Independence, 1920-1921*, version 1.0, Zenodo, 11 December 2026 (https://doi.org/10.5281/zenodo.25100937)**, who lists this message as read with certainty, in a second square. Our first version is of 22 December 2026, as far as our notes show without sight of his paper: a second, separate solution. We found it only on 2 January 2027: our search had not covered Zenodo.

No reading is in the file. The intelligence officer of the 2nd Southern Division, I.R.A., typed the message, with four others, into his despatch No. L 54 to G.H.Q. of 20 Dec 1921 ("during my absence, the following messages arrived"), without a reading. Mulcahy (Bureau of Military History WS 1468, p. 8) says of 1920-21 that "the military used playfair code ... almost impossible to decipher without the key". In this repository, oxfords1921 has mentioned the message since 14 Dec 2026 as fragments under PALSTER.

## Document

- **Archive:** Military Archives (Óglaigh na hÉireann), Dublin, Collins Papers, IE-MA-CP-05-02-01 (2nd Southern Division and the Director of Intelligence, G.H.Q., Jul 1921 - Jan 1922), PDF p. 104 (archive no. CIV), para. 5(4): https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_05_02_01.pdf#page=104
- **Images:** the archive's free online PDF. No image or crop is copied here.
- **The sheet:** typed purple carbon, "December 20th 1921", No. L 54, to D. D/I, G.H.Q., stamped 23 DEC 1921. Para. 5 lists five messages: (1) and (2), the two of oxfords1921, 11 and 14 Dec; (3) 15 Dec, from the O/C Green Howards, open code words, not a cipher; (4) this one, "From Brig. Tipp" to "Troops, Cahir", with no date; (5) a police message of 17 Dec in clear. Para. 8: "This machine is about gone, so please excuse irregularities in typing."

## System and key

- **Playfair**, 5 x 5 square, I and J together (the copy writes J for I): PAKST / ERBCD / FGHIL / MNOQU / VWXYZ (`key.txt`; `playfair.py` decrypts).
- **The word behind the square is not established.** It is the square of the dictionary word PALSTER with K and L exchanged; PALSTER itself gives a garbled text wherever a pair touches K or L (akkram ..., heotft for "held at", nkdice for "notice"; `work/tries_words_top40.tsv`). No word of a 261,640-word list and no pair of 258 vocabulary words (places, regiments, military terms, the keywords of our other Irish ciphers) gives this square or a better one (`work/tries_*_top40.tsv`), and no single exchange of two cells improves it. The encipherer may have set out PALSTER with a slip, or used another word.
- **The letter lost in BWNG:** 54 letters as typed, in groups of five except BWNG. Every letter at each of the five places in that group was tried with the square: only a T after the G gives a word (ENGLAND; `work/run_lost_letter_scan.txt`). The transcription marks the place with '?'; the T is not counted as read.

## Method

AI agents (Claude Opus 5.5) run by Andrew Beling. Files are in `work/` (see `work/README.md`).

1. **14 Dec 2026, first plan.** The message was in the frozen plan of oxfords1921 (`../oxfords1921/work/PLAN.md`, DigiCert stamp). HALCYON does not read it. Every dictionary keyword was tried: PALSTER came first, only 0.33 per scored quadgram above its best control, with fragments (`../oxfords1921/work/run_keyword_O4.txt`, `run_kcontrols_O4.txt`).
2. **14 Dec 2026, two more frozen rounds** (`work/dec14_round4/`, `work/dec14_round5/`, DigiCert stamps). Round 4, squares near PALSTER, found PAKSTER. Round 5 kept it as the best of 3,459,914 squares (every string within three edits of it, and two-word phrases): -4.963 per scored quadgram against 5 controls (best -5.914). Both were filed as misses, because about 70% of the letters fell in words against a mark of 80%.
3. **22 Dec 2026, second look** (not blind: the decode was known). We went back through tests filed as misses after Brice Dudout published the key of a Waterford police telegram (waterford1921, PR #3131), which our own 14 Dec search had ranked first and filed as a miss. The 3,459,914 squares were run again on the text with one letter lost after BWNG, with 200 shuffles of the same letters through the whole search: PAKSTER -4.729, best shuffle -5.549, none at or above (`work/run_brigtipp_family.txt`).
4. **Keyword tries:** every word and every pair of vocabulary words, as said above (`work/bt.py`).
5. **Blind reading check.** One fresh AI reader (Claude subagent, 22 Dec 2026) received 30 strings. It had no files; it was told only that they were outputs of a decipherment program on short English telegrams of the early twentieth century, that most were output on scrambled input, and that slips and a few meaningless letters might occur. There were four candidates (this message; mullinahone1921; elphin1921; a police message from Mitchelstown, not in this repository), two known-right decodes (O1 of oxfords1921 and Brice Dudout's waterford1921) and 24 controls, each the best decode of the same search on shuffled letters. It called this decode genuine (95), found both known decodes, called no control genuine and rejected the Mitchelstown candidate (`work/blind_sheet.txt`, `blind_sheet_key.tsv`, `blind_reader.md`).
6. **Held-out part** (suggested by the cold check below, rerun with our own code; `work/run_halves.txt`): on the first 28 letters alone the PAKSTER square scores -4.607, above all 229,520 squares of the word list (best: PALSTER, -5.365) and 200,000 random squares; the unused rest then reads "hrs notice to move to eng..nd". The square was found on the whole text, so this shows that each part carries the key, not a search made blind to the other part.
7. **Image check** (22 Dec 2026): compared again with the page of the PDF; all letters as transcribed.
8. **Cold check** (22 Dec 2026) by an AI agent of ours that did not build this: its own transcription from the PDF (54 letters agree), its own decoder and 4-gram table, 3,000 shuffles each of letters and of pairs (best -5.078 and -4.983 against -4.699 for the message); counts confirmed.

## Transcription doubts

- BWNG (the only four-letter group) - read: BWNG; checked: image, decode; a letter is lost; only a T after the G gives a word (ENGLAND), so Eng[la]nd is marked and counted as a hole.
- GDPNDNQGTP ("ramrunist" after "all") - read: as typed; checked: image, decode; no word; an independent AI reader suggested "R.A.M.C. units" with two slips; two holes.

## Remaining gaps

- Two words after "all" (ramrunist), Eng[la]nd (a lost letter) and the closing letters (rm, d) - blocker: needs-physical-access; only the I.R.A. typed copy survives, and no Army original or telegraph form is known.
- The keyword: PAKSTER gives the square; the word the encipherer wrote is not established - blocker: no-key-material; no list of British Army Playfair keywords for December 1921 is known.

Context, not a reading gap: which brigade staff sent the message, and which troops were at Cahir, is not established here.

## Escalation

- [x] siblings: O1 and O2 on the same page are in another key (oxfords1921); PAKSTER was tried on them and on mullinahone1921 and reads neither.
- [x] clear-pages: the clear messages in the same despatch were read for context.
- [x] known-keys: the 19 R.I.C. keywords of 1921 from the Collins Papers, HALCYON and YAPOCK do not read it.
- [x] print: Mulcahy (BMH WS 1468 p. 8) on military Playfair; no printed reading of this message found.
- [x] key-rebuild: the search of 3,459,914 squares and the keyword tries above.
- [x] retry: 22 Dec 2026, the lost letter tried at every place; the message checked again on the image.
