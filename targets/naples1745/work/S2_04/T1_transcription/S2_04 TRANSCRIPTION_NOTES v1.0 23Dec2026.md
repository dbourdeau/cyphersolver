# S2-04 transcription notes v1.0, 23 Dec 2026 (written before any decode)

1. [measured] This freeze holds four new records: R8107 (1 image read, 16 lines), R8092 (recto only, 16 lines), R8091 (4 images, 16 + 16 + 16 + 6 = 54 lines), R8090 (1 image, 7 lines). Lines: 16 + 16 + 54 + 7 = 93.
2. [measured] Blindness: no key file was opened and no decoder was run in this session before this freeze. The reader had read the S2-01, S2-02 and S2-03b RESULT files (structure and figures, no key values), the S2-03b notes and tok.py, and a structure-only frequency count of groups in the earlier frozen transcriptions (which two-digit groups are common; no values). Key-blind, not context-blind.
3. [measured] Lone digits that fit no structural rule ("d!"), from flags.log: R8107 14, R8092 22, R8091 25, R8090 1. Total 14 + 22 + 25 + 1 = 62.
4. Method: each page was deskewed where needed, each line cut into three to five strips at full resolution (work_s2/s4: rot.py, rb.py, rt.py, band.py, band4.py), with extra single-stretch zooms for doubtful runs. Digits were typed glyph by glyph into raw files and split by the structure-only tok.py.

## Glyph rule for the hard hand (R8090, R8091, R8092)
5. [derived] This clerk's 2 and 7 are different glyphs once seen at full size: 2 is a round-topped loop with a flat foot (like a small "a" or "z"); 7 is an angular chevron (like ">"). 1 is a single slanted stroke with a small foot. The S2-01 reader took the chevron for 2, which is why R8090 would not parse. The rule was fixed from the look of the glyphs and from structure only: read this way, the chevron pair is the commonest group and the loop falls at word ends, as in every other system-A letter.
6. [derived] Residual doubt under this rule: a hurried chevron with a short top can be a 1; a 1 with a long foot can be a 7. Where a run of three or more chevrons or strokes occurs the count is the weak point, not the identity.

## Doubtful digits and alternatives (also marked "?" or "x" in the raw files)
7. R8107, lines 1 to 6 (ink bleed through the whole upper page, with a second bleed pattern from the facing leaf): low confidence throughout. Line 1: the first group and five other groups are guesses; the run of four terminators after the fifth group may be three. Line 2: "71?1?4" may be "7714" or "7144". Line 3: start may carry one more marginal glyph; "5?8?x9?" is three guessed digits. Line 4: "13?" may be "11" or "17". Line 5: "17?" may be "11"; "32?" may be "37". Line 6: "84?" may be "81"; "81?7?" may be "877" or "817".
8. R8107, lines 7 to 16: clean. Line 8 "772372774606151123" the run "151123" may be "157123". Line 10 "27?7?0550" the two 7s may be 1s. Line 11 "7?47772" first digit 7 or 1; "7?5042" 7 or 1. Line 13 "90?" may be "96". Line 15 "0?03" the first 0 may be 6. Line 16 "84?" may be "81"; last digit "6?" may be 0.
9. R8107: faint smaller glyphs stand in the left margin before lines 3, 4 and 5. They were left out as probable show-through or offset. If they are text, those three lines each lack one to three leading digits.
10. R8092 recto, lines 1 to 12: heavy show-through and soft focus. Low confidence. Worst places: line 1 "2?2?0", "5?4?", "5?4?"; line 2 first digit illegible, "1?83?", "2?3?1?7?"; line 3 "7?5?x6x4?"; line 4 "4?", "1?06x00"; line 9 "7?7?"; line 10 "05?x"; line 12 "03?0?2?0". 6 and 0 are hard to tell apart where the bleed fills the loop; 4 and 9 are alike where the tail is lost.
11. R8092 recto, lines 13 to 16: clean.
12. R8092 verso (image P1): NOT transcribed. Soft focus, bleed and gutter curve together left too many digits unreadable in the two line-pairs opened. This letter is therefore about half a letter (16 of about 29 lines).
13. R8091 page 1 (f.73r): line 1 last five digits; line 3 "2?" after "06044" may be 7; line 4 "7?6144", "7?40 2?05"; line 6 "7x2?5?x" is a blot of three or four digits; line 7 "447?" may be "441", "51?5" may be "575"; line 8 "227?1" may be "2211", "3?325" may be "7325"; line 9 "3?39", "0?4?77"; line 11 one blotted digit; line 12 one deleted group and "2?02"; line 14 "507?2?14"; line 15 "87?80"; line 16 "2?50".
14. R8091 page 3 (f.73v): line 1 last digit; line 2 last digit; line 4 last digit; line 6 "2?9x5415?0" (blot); line 8 "3x3?"; line 9 "15?" and "07?"; line 10 "7?250"; line 11 "12?7"; line 12 "72?9017"; line 14 last digit.
15. R8091 page 4 (f.74r): line 1 first digit; line 2 "7?94401 7?"; line 3 "327?7?0?"; lines 10, 11, 12 and 14 each lose one or more digits at the right edge where the page curves away (typed x); line 13 "2?"; line 15 "7?", "8?"; line 16 "1?2601?6".
16. R8091 page 2 (f.74v): the right ends of lines 1 to 5 curve down the page edge and are small: line 1 "4?5?4?5?"; line 2 "0?0?0?"; line 3 "2?4?4?4?". The last strokes of line 5 may be two more digits. Lines 6 onward are show-through from f.74r plus one closing group.
17. R8090: one doubt, "6?04" in line 3 (6 or 0). The date in the head reads 29 Gen 1745; the S2-01 triage had 19.
18. Dates in headers: R8107 from the S2-01 triage and the S2-03b note (23 Nov 1745; head not re-read). R8091 and R8092 heads read at overview size only ("Roma 6 Feb 1745"; day unsure for both).
19. Page order: R8091 reading order is P1, P3, P4, P2. R8092 P2 is the recto. R8107 P2 is a blank verso with show-through.
20. Not done: a second independent pass over every line; a blind second reader.

AI-checked; no person has checked this by hand.
