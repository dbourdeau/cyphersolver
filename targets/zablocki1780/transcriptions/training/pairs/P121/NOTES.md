# P121: Zabłocki No 121, Berlin 17 Jul 1790 (training pair)

Status: in progress (training pair for the key; not a target write-up). Read by one AI reader on 3 Dec 2026. No person has checked any group.

## Sources
- Cipher: AGAD, Zbiór Popielów 14, scan 120 (right page, 20 cipher lines and a catchword) and scan 121 (left page 22 lines and a catchword; right page 15 lines, then an Apostille of 8 lines in a second hand). Scan 122 is the next despatch and was not fetched.
- Clear copy: Zbiór Popielów 372, scans 701-702 (ff. 865-867), Warsaw fair copy. Scan 703 (f. 868) is blank.
- No barred scan was fetched or viewed (372 s694-698 and 14 s116-117 lie before this pair and were not touched). No other P folder except my own P111, and no held-out or blind folder, was opened.

## Headers (full size)
- Cipher s120: "No 121." and "Berlin ce 17. Juillet 1790".
- Clear s701: "No: 121.", "Berlin ce 17. Juillet 1790.", "reçuë 23.".
- Number and date agree on both sides.

## Files
- align_No121.txt: the alignment, format of align_v6_1_pairs.txt.
- cipher_No121.txt: the bare group transcription, line by line (same groups as the alignment; checked by script).
- clear_No121.txt: clear copy as written.
- stats_No121.txt: output of work/stats.py (counts, new codes, conflicts).
- crops/: 2x part-line crops of every cipher line, 4x zooms (z_*, y_*), clear-copy crops (k70*). img/: the five scans.

## Counts (work/stats.py, not by hand)
- Cipher lines 65 (20 + 22 + 15 + 8). Groups 846.
- S 493, P 207, T 113, X 9, N 24. Sum 493 + 207 + 113 + 9 + 24 = 846.
- Straight underline 7 (2008 1762 244 572 = au-xi-li-o; 2165c 572 = auxili-o; 2175 with a shallow arc). Wavy underline 0. Groups with a small letter under them 32.
- Distinct codes 351. Not in key_v6_1 as the exact code: 108 (97 with the bare number absent too).
- Script: all digits, two hands. Body: hand A (5 with a detached flag, tailed 7). Apostille: a second hand with ordinary 5s and untailed 7s. Clear copy: French, 64 written lines (3 header, 52 body, 1 signature, 8 apostille).

## Method notes
- Every line was read on 2x part-line crops. About 120 groups with a 3 or 5, a letter underneath, or a new code were read again at 4x. Not every 3 and 5 on the page was zoomed to 4x; those not zoomed were judged at 2x.
- Structure: 4 preamble groups, 3371, text. Body ends with 3181, the signature Za-blo-c-ki, then 3088 557. The apostille follows without preamble and ends with 3381, a second signature Z-ab-lo-c-ki in other codes, then 2370 1357 1640.
- The clear copy was read at reduced size (about 1500 px across a page), enough for the words, less sure for accents and capitals.
- The key was used only to anchor the alignment.

## Disagreements and doubts (the 9 X tokens)
1. s120 R06 pos 6, 2783: no flag seen; R19 has 2785 for the same word. 3/5 doubt.
2. s120 R16 pos 4, 1806: an extra a/à between "fera" and "plustôt".
3. s121 L04 pos 12, 1355: third group of "requiert"; the code lies in the S range. Perhaps the cipher wording differs.
4. s121 L10 pos 11, 284: where the clear copy has "n'"; the code lies in the L range.
5. s121 L22 pos 4, 2428: clear copy "conservation"; 2428 is Comte. 2458 would fit the table. Possible misreading or slip.
6. s121 R04 pos 12, 483: clear copy "ni"; 485 is -ni-. 3/5 doubt.
7. s121 R05 pos 14, 3077: clear copy ":" (3377). Probably a slip in the cipher.
8. s121 R11 pos 2, 2060: "ainsi" with no counterpart, after a blot.
9. s121 R22 pos 2, 3385: clear copy "fe-" of "feroit".

Other points, not X:
- s120 R07: no cipher group for "Cour" in "à cette Cour". s121 L14: no cipher group for "a faites".
- Extra stops (3378) in the cipher at s120 R15, s121 L21, s121 R07 (end), s121 R20: marked N.
- s121 L18-L19: six groups with the letters n, r, x, o, l, z underneath, no counterpart: taken as cancelled (N). This repeats what FREEZE_v6_1 reports for No 201.
- s121 R09 and R15: 3181 and 3171 where 3381 and 3371 would be expected. Read with a clear 1 at 4x. Given as "." and paragraph mark, P. key_v6_1 has 3181 = fê- (T) and 3171 = Ce (T): both differ.
- s121 L03: 3152 kept as -eur although the clear copy reads "flateux".
- s121 R05: clear copy "des contracter", cipher 2734 (de).
- s121 L01: 33 (j'ai) has an unclean first digit.
- Catchwords 601 (s120) and 242 (s121 left) are not counted.
- 2003 at the end of s121 R15 is in the second hand and belongs to the apostille.

## Value conflicts with key_v6_1 (same exact code)
From stats_No121.txt (13) plus two the script cannot see because the value is a stop:
- 126 jointes | key inter-/T (other value joint; agrees with No 111 "joins")
- 2733 -da (2 times) | key ve-/T (other value dai; agrees with No 111)
- 481 -an- (2 times, and -n- once) | key -en-/T
- 811 possible | key -b-/T
- 1577 -ue | key -ve/P (same code if U = V)
- 880 Prussien- | key pû/T
- 1302 servi | key toujours/T
- 3328 -gu- | key tom-/T
- 1305 seule- | key -fus/T
- 1143 répondu | key répan-/T
- 3132 étant | key est/T (agrees with No 111)
- 246 -lu- | key les/P (other value lu)
- 1466 tems | key temps/P (spelling only)
- 3181 "." (2 times) | key fê-/T
- 3171 paragraph mark | key Ce/T
Only 246 and 1577 touch a P value; none touches an S value.

## Agreement with P111 (my other pair, frozen first)
385 mauvais, 2802 dernier, 3432 29, 3203 Flo-/flo-, 3186 fi-, 3237 fer-, 2066 alliance, 3101 entière, 680 po-, 414 mention, 3132 étant, 126 join-, 2733 -da- have the same value in both pairs. 2483 is "corps" (X) in No 111 and "copie(s)" twice here: the No 111 reading of 2483 was probably a real 2485.

## Remaining gaps
- Preamble and closing groups without value (3088 1820 2160 2500; 3088 557; 2370 1357 1640). Blocker: no counterpart in the clear copy.
- The nine X tokens. Blocker: one reader; needs a second reader.
- Many T values are single guesses at a syllable split. Blocker: one context only.

## Escalation
- Not applicable to a training pair. Other 1790 pairs will confirm or reject the T values.
