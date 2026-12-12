# Blind second reading (reader B): Add MS 20681 key sheet and three letters

Started 18:58 UTC, finished about 19:12 UTC, 11 Dec 2026 (clock times from `date -u`).
Worked from the five images only. I read nothing else in the project apart from a crop script and ready-made crops of the key sheet. I did not use the key to choose between letter readings, and I decoded nothing.

## How I worked
- Key: I read the ready-made crops k01-k32 first. I then made my own crops at native resolution or upscaled 2-3x, with autocontrast (`zc.py` here), wherever a digit was doubtful. That covered the header, the alphabet, the syllable row, the code-number columns at the binding fold, the right-hand block and the strip. Digits in these crops are 60-200 px high.
- Letters: `mk.py` cuts each page into two-line bands, each split into left and right halves with overlap, at 1.2x scale (`crops/p1_*` R8374, `p2_*` R8376, `p3_*` R8380 f.1, `p4_*` R8380 f.2). Lines show 80-120 px high. I made extra 1.6-2x zooms for every doubtful spot (`*_z*.jpg`), plus a few full-line checks (`v1_*`, `v3_*`).
- Spaces in the letters follow visible gaps only. The gaps in this hand are slight, so spacing is the least reliable part of the transcription.

## Counts
- Key (`key_B.tsv`): 455 rows. Header 10 (8 signs, plus the null "4·44" split over two rows, plus a row for the large mark at left), alphabet 32 numbers for 22 letters, syllables 29, code words 269 (six columns: 31, 53, 43, 42, 49, 51), right block 52 (9 words, 12 months, numerals 1-31), strip 63 (54 main strip plus 9 in the extra block).
- R8374 (img38745): 1 page, 14 lines, 420 digits, 35 # signs.
- R8376 (img38747): 1 page, 14 lines, 388 digits, 22 # signs.
- R8380 (img38776, img38777): 2 pages, 21 + 10 lines (the first line is the heading "Roma 1. Agosto 1747."), 600 digits, 101 # signs not struck out. Many words are in clear.
- The digit counts leave out struck signs `{..}`, the alternatives in `(?..)` and the heading date.

## Conventions beyond the brief
- `'` is a free-standing apostrophe-like tick between or above digits. Most sit next to a 1 or an 8 and may be a dot on a 1 or a flourish of a tall 8. I recorded them rather than drop them. Flourishes attached to the 8, and the many dotted 1s written like "i", are not marked. The 1 in R8374 line 10 "...20888150" is written exactly like an "i".
- `=` at a line end is the writer's double-hyphen continuation mark (R8376).
- `ꝑ` is kept as written, the per/par abbreviation: [ꝑ], [ꝑsuaderlo], [ꝑsuaso]. [secõda] and [secõdo] keep the tilde.
- In the letters, 1 is often written with a foot (like L). I read it as 1 throughout. It is distinguished from 2 by having no hooked top. In the R8380 hand, 2 looks like "r" or "a", and 5 like a long s.

## Doubtful places
### Key
1. Header, first null: written "4." then a smaller raised "44". It could be two nulls (4 and 44) or one (444). Entered as two rows with a note.
2. Header, Parentesi: "4?4". The middle sign is small, like a comma or 1 (?414, ?404).
3. Large "7." or "F." sign at far left of the alphabet table. Its meaning is not stated.
4. Alphabet c: second number 63 (?65). Alphabet t: 82 (?87).
5. Syllable cell at the fold after "ne": reads "el". Its number is hidden in the fold; only a ")" stroke shows.
6. Qualche 5086. The 8 is clear, though column order would give 5056. Written as on the sheet.
7. Tuttavia 5056 (?5066). The third digit looks like 5.
8. "Contumissione" spelled as it looks (?Commissione). Also "Svetesi" (?Svedesi) and "Santimento" as written.
9. Column 4: the last digit of 517x, 518x, 519x and 520x is hidden in the binding fold for 25 entries. Faint traces are given in the notes column, but the code column keeps "?". Only Inglesi 5176, Inviato 5178, Italia 5179, Mon.r Vescovo 5199 and Offizio 5209 onward are fully visible.
10. Ragguaglio 5250: the "5" of 50 is written over another figure.
11. Turco 5326 (?5320): it sits in a crease and the last digit is faint. Scrittura 5278 and Scrive 5279 are faint.
12. Right block, words Cadente to Settimana: only "541, 541, 542, 543, 545, 546, 547, 548, 549" is visible. A fourth digit is probably hidden in the fold; it is entered as "541?" etc.
13. Months: Febrajo 5581 and Maggio 5588 have their last digit at the fold. Settembre 559? (looks 6) and Ottobre 559? (looks 7) have the last digit at the fold. Settembre and Agosto are marked "+", and Agosto is written after Ottobre. Dicembre is clearly 5900.
14. Strip: 06 = letter written like "6" or "b". 80 = "b", with the number partly in the fold. In the extra block, 93 (?95) = di, and the skewed cells make the alignment 96 r and 97 l slightly uncertain. I also found 88 = p at the far right of the main strip.

### R8374
15. Line 5: "12(?overwritten)". The 2 after 1 is written heavily over another sign.
16. Line 1-3 and 6: the ticks (') after 3, 7, 8 and 1 are of uncertain status (see conventions).
17. Line 4 "08'19": the mark between 8 and 1 may be the dot of the 1.

### R8376
18. Line 7 "102081(?2)9723=". The sign after the tall 8 has a flat foot and a slight top tick: 1 or 2.
19. Line 12 ends "...26777.22": a small dot before the last two digits, and the final 2 is retouched in heavier ink.
20. Line 2 "831961" and line 1 "831993": the dotless 1 before a 9 is thin. Reread at 2x and kept as 1.

### R8380
21. f.1 line 5 "52#(?4)7": the third sign is an upright H-like sign, smaller than the usual # but not plainly a digit.
22. f.1 line 6: "33" is followed by an ink blot. The word read [mulissimo] may be ?multissimo.
23. f.1 line 7 "90892297{#}##.2607199061#60.07289{?}777": one # after 7 is crossed by a heavy vertical stroke (struck). After "89" there is an ink blot that may cancel a sign; it is shown as {?}.
24. f.1 line 9 "3601(?2)": the last sign is a footed 1, or possibly 2. There may also be a faint dot after "62" in "2719628786"; it is not recorded.
25. f.1 line 10 [aveverlo]: written so (letters a-v-e-v-e-r-l-o), probably a slip for averlo.
26. f.1 line 16 "[cati]{##}12 822711#07(?)11 ...": the two # signs after "cati" are heavily overwritten or struck. The 7 in "0711" is blotted or retouched.
27. f.1 line 17 "#9#[e] [sentite]": the last # runs into a small "e". It may be "e sentite" or only "sentite".
28. f.1 line 18 ends "[Roma]##;". The last mark may be ";" or a flourish.
29. f.1 line 19 "#{#}{#}": two signs after the first # are heavily overwritten or struck.
30. f.1 line 3: a pointer mark (like a small hand or arrow) in the left margin, and small marks above "secõda". Pencil foliation "38" is top right; it was not transcribed.
31. f.2 line 3 "99908{?}{#2#}12 51#9#9#": after 08 there is a scribbled-out sign with a small 1 or 2 written above it. "#2#" is crossed by one horizontal line, possibly cancelled.
32. f.2 line 6 "26{#}0711...": a blotted # (struck).
33. f.2 line 7 "272860992 7(?2)96199033": the sign after 2 is a looped 7, or possibly 2.
34. f.2 line 10 "...#3#0(?10)#": the 0 has a lead-in stroke that could be a 1.
35. Bleed-through from the versos is visible on every letter page, mirrored. It was ignored.

## Files
- `key_B.tsv`, `letter_R8374_B.txt`, `letter_R8376_B.txt`, `letter_R8380_B.txt`
- `zc.py` (upscaling crop), `mk.py` (two-line band crops), `lines.py` (line-position profile)
- `crops/`: all working crops. These are licensed-image derivatives; keep them local.
