# P96: Zabłocki No 96, Berlin 17 Apr 1790 (training pair)
Read by one AI reader on 3 Dec 2026. Nothing here was checked by a person. Key v6.1 was used to anchor the alignment and was not edited.

## Headers (confirmed at full size on both sides)
- Cipher: ZbPop 14 scan 70, right page: "Nro 96." / "Berlin ce 17. Avril 1790." (pencil folio 65). Continues on scan 71 (both pages) and scan 72 LEFT page only.
- Clear copy: ZbPop 372 scan 535 (p. 641): "No. 96." / "Berlin ce 17. Avril 1790." / "reçuë 23." Continues on scan 536 (pp. 642-643) and 537 (p. 644).
- Number and date agree. No barred scan touched (fetched: 14 s70, s71, s72; 372 s535, s536, s537).
- Scan 72: the image holds two pages. Only the left half (end of No 96) was cropped and viewed; the right half (inventory: No 97) was not viewed.

## Shape of the despatch
- Part cipher, part clear. Cipher: s70 R (21 lines), s71 L (26), s71 R lines 1-12. Then in clear in the despatch itself: "Jeudi dernier dans la Seance ordinaire de l'Academie ... et remettre une Copie"
  (s71 R lines 12-23, s72 L lines 1-6). Then cipher again to the end: s72 L, 17 lines, the first starting mid-line after "Copie".
- Two hands: s70-s71 cipher in hand A (flagged 5, 7 with a long tail); the s72 cipher lines are in a second hand with ordinary upright digits (as the brief says of the 1791 hands).
- The clear passage of the despatch was read only as far as needed to fix where the cipher stops and starts; it is not re-transcribed here (clear_No96.txt has the Warsaw copy of it).

## Counts (scripts/stats.py on align_No96.txt; full output in stats_No96.txt)
- Cipher lines 76 (21 + 26 + 12 + 17). Groups 1022 = 257 + 388 + 182 + 195.
- S 723, P 183, T 92, X 13, N 11 (723 + 183 + 92 + 13 + 11 = 1022).
- Conf was set by rule (scripts/build.py from draft_No96.txt): S = agrees with an S or P value of key v6.1, or a stop; P = same value twice or more in this despatch, or same value in pair No 83,
  or agreeing with a T value of the key; T = the rest. X and N were set by hand. So S here means "the key already had it", not an independent check.
- Small letters under groups: 30 tokens. No underlines seen. Not counted as groups: catchwords (2066 foot of s70; 2734 foot of s71 left), the written "f." on s72 L02.
- New codes against key_v6_1: 112 (list in stats_No96.txt; 6 of them are X or N readings: 1860, 2222, 2851, 3161, 3803, 625, and 3001, 2350, 2700, 2266x, 681x, 2170p as N).
- Value differences against key_v6_1: 19 listed in stats_No96.txt. Those that matter: 1051 qu'on (4 places; key -é/T; No 200 clear copy also had qu'on at 1051); 2082 -ance (key -ence/T);
  304 Léopol- (key que/T); 880 Prussienne (key pû/T); 2764 défen- (key d'autant/T); 1305 seul (key -fus/T; N in No 200); 2007 at- (key -sa-/T); 2733 da- (key ve-/T); 1213 -s (key -ro-/T);
  1 H- (key Cte/T; No 83 had 1 at -ph of Joseph); 1637 voit and voir both; the rest are spelling.
- Clear copy: 88 body lines by `grep -vc` on clear_No96.txt (header, catchword and signature lines are bracketed and not counted).

## Structure
- No preamble groups, no opening 3371. 3371 twice: s71 R09 (before "Tant notre traité") and s72 L13 (before "Il est très sûr"). Before the first of these stand 330 2700 with no counterpart.
- After the signature (1781 2212 2262 183) a stop and three groups: 2350 1640 330, with a written full stop. 330 therefore closes both the paragraph on s71 R09 and the despatch; it also stands at "non" (sine qua non, s71 L11).
- Small letter under a group with no counterpart in the clear copy: 2266x (s71 R08), 681x (s72 L12, "pu" before "plu"), 2170p (s72 L14, "avec" one place too early). These look like the clerk's own cancellations. 3 cases; not made a rule.
- 3374 and 3375 stand at the brackets "/:" and ":/" of the clear copy (s71 L05, L06).
- Spelled names: Ewart = 3000 1732 2120b and 3000 1734 1053 1435; Hertzberg = 1 3017 1550 2250o 3304, 20c 1053 1550, 18c 1053 1550 2204 1053 3304; Denina = 2734 485 483; Denhof = 2781a 5 3183.
  They give letters: 1053 -r-, 1550 -tz-, 3304 -g (also in indi-g-nation), 1435 -t, 483 -na, 485 -ni-.

## Disagreements and doubts (X and N)
- s70 R04 pos 13: 2222 at "beaucoup"; 2226 at the three other places. X.
- s70 R07: 3001 no counterpart (N); 2737 at "de (tous cotés)" (X).
- s70 R08 pos 5: 1275 or 1273 at -sen- of Arsenal. X.
- s71 L02: 2117 at "avec" (2170), 3161 at "guerre" (3361). X, X.
- s71 L04 pos 4: 2433 or 2435 at "concili-". X.
- s71 L05: no group for "Cour" in "bras de la Cour de Londres".
- s71 L08 pos 12: 40 at "média-" (400). X.
- s71 R04: 2851 at "doit" (2852); 630 (-oit) at "mettront". X, X.
- s71 R05 pos 12: 625 or 620 at "offens(i)-". X.
- s71 R06 pos 8: 3803 at "des". X.
- s71 R09 pos 4: 3181 where the stop 3381 is expected. X. Then 330 2700 (N, N).
- s71 R11 pos 1: 1860 at "à" (1806). X.
- s72 L02: 1237 followed by a written "f." (N). The letter under 2250 is read "o" with doubt (T).
- s72 L12: 3378 with no counterpart, 681x. s72 L14: 2170p. s72 L17: 2350 1640 330. (N)
- Several of the X groups on s71 are one stroke away from the expected code (2117/2170, 3161/3361, 40/400, 2851/2852, 3803/2803, 1860/1806). They may be my misreadings of hand A or slips of the clerk; a second reader should look.

## What this pair says about pair No 83 (P83 is frozen and was not changed)
- "peu" is 763 here twice (s70 R16, s71 R11); P83 has 765 at "peu" (s41 R17). One of the two readings is wrong, probably P83's.
- 2731 = -d (Léopol-d, différen-d-s) here: the doubtful group on P83 s42 R05 pos 3 is then 2731.
- 632 = -oient here (auroient), as in key v6.1; P83 gave 632 = -ont for the clear copy's "auront" (s41 R16). The cipher there may say "auroient".
- 2233 484 = bonne(s) here (s71 L14), which supports the 2232/2233 reading of Ratisbonne in P83.
- 3378 before 1022 at "de ce qui" (s71 R01): 3378 is a comma there, so on P83 s41 R13 the cipher simply has no group for "qui".
- 1273 (P83 "semaine") against 1275/1273 here at -sen-: unresolved.

## Method limits
- One reader. Every line read on 2x half-line crops; 3x zooms for the listed doubts only, not for every 3 and 5. In hand A the 3/5 and 2/7 pairs are the weak point.
- The alignment leans on key v6.1; agreement with the key is not independent evidence. T values are single guesses, and where a word is split over groups the split point is a guess.
