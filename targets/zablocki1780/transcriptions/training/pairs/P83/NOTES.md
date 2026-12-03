# P83: Zabłocki No 83, Berlin 2 Mar 1790 (training pair)
Read by one AI reader on 3 Dec 2026. Nothing here was checked by a person. Key v6.1 was used to anchor the alignment and was not edited.

## Headers (confirmed at full size on both sides)
- Cipher: ZbPop 14 scan 41, right page: "No. 83." / "Berlin ce 2. Mars 1790." (pencil folio 38). Continues on scan 42 (left page 22 lines, right page 10 lines, pencil folio 39). Scan 43 not opened (inventory: No 84).
- Clear copy: ZbPop 372 scan 406 (p. 469): "No. 83." / "Berlin ce 2. Mars 1790." / "reçue - 8." Continues on scan 407 (pp. 470-471). Scan 408 (p. 472) is blank.
- Number and date agree. No barred scan touched (fetched: 14 s41, s42; 372 s406, s407, s408).

## Counts (scripts/stats.py on align_No83.txt; full output in stats_No83.txt)
- Cipher lines 52 (s41 R 20, s42 L 22, s42 R 10). Groups 703 = 253 + 298 + 152.
- S 465, P 96, T 125, X 10, N 7 (465 + 96 + 125 + 10 + 7 = 703).
- Groups with a small letter under them: 25 tokens. Straight-underlined: 4 (s42 L16, 2408b 2262 1484 2411b, "collection com-": they carry text). No wavy underline seen.
- Not counted as groups: catchwords (2333 foot of s41; 636 foot of s42 left), one written dash on s41 R11 (Brunsvic—Hannovre), one hyphen after 1483 on s42 L21 (Tiers-Etat), the full stop after the last group.
- New codes against key_v6_1: 87 (list in stats_No83.txt). Value differences against key_v6_1: 16 listed there. Those that matter:
  3133 Etat (3 places) against key de/T; 788 plus against point/T; 374 march- against -obé-/T; 632 -ont against -oient/T; 588 on against -pera/T; 2284 cri- against -scrire/T;
  1248 -oissan- against -nois-/T; 1 -ph against Cte/T; 2852 dois against doit/S (same verb); 3153 eux against -euse/P; 40 J- (Joseph) against -i-; the others are spelling only.
- Clear copy: 53 body lines transcribed (clear_No83.txt): s406 16 + catchword, s407 left 19 + catchword, s407 right 18 + signature (16 + 19 + 18 = 53), plus the header lines.

## Structure
- No preamble groups and no opening 3371. 3371 stands at four places (s42 L10, L16, L20, R07); the clear copy starts new paragraphs at three of them (Ce seroit, Tel que, L'indisposition); at "Comme il ne peut" it runs on after a full stop.
- After the last stop (3381, s42 R10): 3078 1686 1778 1806 2212 2262 183 2160 1350 557. The middle five are set against the signature Zabłocki as a guess (T). 1350 also stood in the preamble of No 200.

## The 3 and 5 in this hand
- 5: s-shaped body with a short flag at the top right, often detached. 3: zigzag top, starts with a dot or hook at the left. Read at 2x on half-line crops for every line; 3x or more for the doubts below.
- A 2 in the middle of a group has no flourish and can look like a pointed 3. This matters on s41 R14 pos 8 and R20 pos 8: by shape 2332 and 2333, taken as 2232 (bon-) and 2233 (bonne) because the key has 2233 = bon (S)
  and because the catchword and s42 L01 pos 1 are a clear 2333 (certitude, alphabetical next to 2334 ces). This is the key steering the reading: both groups are P, and a second reader should look (view/z5.jpg, z6.jpg, z7.jpg).
  If they are right, key 2332 = certaines (T, one context) should be looked at again on its own page.

## Disagreements and doubts (X and N)
- s41 R01 pos 8: 3424 where the clear copy has "22". If numbers run 3400 + n (key 3404 = 4; 3403 = trois on R02), the cipher says 24. X.
- s41 R13 pos 7: 3378 (comma) where the clear copy has "qui". X.
- s41 R16 pos 2-3: 282 1577 328. Clear copy "dès long(tems) exprès", "tems" added above the line. By the key 1577 = -ve/-ue and 328 = main: "de longue main". No group for "exprès". X, X.
- s42 L03 pos 3: 3178, no counterpart. N.
- s42 L04 pos 4: 1137 where "son" is expected (1337 on L01, L06). X. pos 11: 3353 (third digit flagged) where "Etats" is expected (3133). X. Both may be slips of the cipher clerk; both are in the range of other letters (R, G).
- s42 L06 pos 11: 3017 inside Goltz (3308 3017 1550). X.
- s42 L09 pos 12: 2770 before 2757c; clear copy "qui la demande". X.
- s42 L18 pos 12: 2740, no counterpart. N.
- s42 R05 pos 3: 2751 or 2731 at the d of "differends". X.
- s42 R08 pos 1: 137 where "quelques" stands. X.
- s42 R10: 3078 1686 and 2160 1350 557, no counterpart. N (5).
- s42 L07 pos 2: 1235 (se), third digit could be a 5; P.
- s42 L12 pos 7: 653 (os-), last digit could be a 5; T.
- Letters under groups: 1208 has "d" on s42 L15 and "c" on s42 R02, both for Roya-; 364 has no letter on s41 R11 and "a" on s42 L02, both for May-. Recorded as seen.
- 587 (s42 R03, R04) and 588 (s42 R06) both stand for "on".
- Punctuation of the clear copy does not follow the cipher stops everywhere (s41 R09: 3377 against ";"; several commas of the clear copy have no group).
- Plurals: the clear copy often has a plural where the cipher gives no -s (lettres, Electeurs, restrictions, memoires). Values are given in the singular there.

## Method limits
- One reader; the alignment leans on key v6.1 for known codes, so agreement with the key is not independent evidence for those codes.
- T values are single guesses from position; many are splits of one word across two or three groups and the split point is a guess.
