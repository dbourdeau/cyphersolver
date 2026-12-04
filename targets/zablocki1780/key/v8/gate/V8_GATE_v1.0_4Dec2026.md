# V8 gate: does the H1 miss table of key v7 show a fixable cause? v1.0 4Dec2026

Made by an AI agent on 4 Dec 2026 (Brisbane), before any v8 alignment or build. No person has checked it. PRIVATE.
Rule (PROTOCOL_v7_prereg.md line 8): "Key v8 only if the miss table of the v7 test shows a fixable cause, tested once on H2. Cap: two key versions."
No H2 page, header or barred neighbour was opened for this gate.

## Decision

**YES: the miss table shows a fixable cause. Key v8 may be built, once, and tested once on H2.**
Across the six H1 despatches, 359 of 648 misses (55.4%) are in the classes that more aligned pairs can change (MISS_TABLE.md v1.0 definition).
With the 112 misses that fall after the last hit (no clear text left to match: mainly No 312's catchword cut) taken out,
312 of 536 (58.2%) remain fixable. The largest fixable classes are T-only values (135) and wrong P values (126),
which the two-context rule changes when new contexts arrive; 115 of the 126 wrong-P misses and 35 of the 72 T-right misses
are codes that occur as sure groups in the new T3+T4 ciphers.

## Sources

- MISS_TABLE_H1.tsv (h1/results/verification), classify() of zab_p1/scripts/miss_table.py unchanged, key_v7.tsv, six scorer A ledgers (headline S+P strict).
- Recount by v8/scripts/gate_v8.py (gate_counts.json) and v8/scripts/gate_tail.py (gate_tail.txt): same counts as MISS_TABLE_H1.tsv in every cell.
- Coverage: the 22 frozen T3+T4 CIPHER files only (sure groups: no '?', braced clear words dropped; '_a' read as lettered form). No clear file was read for the gate.

## Classes

Fixable by more pairs (MISS_TABLE.md v1.0): unseen bare, unseen lettered (base in key / base unseen), T right, T wrong, wrong P.
Not fixable by pairs alone: wrong S (includes places where the clear copy words it differently), doubt (A13), null/mark.

| No  | scored | hit | misses | UB | UL in | UL out | T right | T wrong | wrong P | fixable | wrong S | doubt | mark | not fixable |
|-----|--------|-----|--------|----|-------|--------|---------|---------|---------|---------|---------|-------|------|-------------|
| 240 | 965 | 867 | 98  | 5  | 4  | 0 | 17 | 12 | 12  | 50  | 37  | 4  | 7  | 48  |
| 241 | 521 | 458 | 63  | 6  | 5  | 0 | 6  | 10 | 12  | 39  | 17  | 5  | 2  | 24  |
| 312 | 500 | 341 | 159 | 10 | 8  | 2 | 7  | 12 | 39  | 78  | 74  | 6  | 1  | 81  |
| 123 | 724 | 635 | 89  | 10 | 7  | 0 | 18 | 5  | 10  | 50  | 25  | 10 | 4  | 39  |
| 178 | 909 | 759 | 150 | 13 | 10 | 5 | 15 | 16 | 38  | 97  | 33  | 16 | 4  | 53  |
| 183 | 535 | 446 | 89  | 7  | 4  | 2 | 9  | 8  | 15  | 45  | 17  | 21 | 6  | 44  |
| all | 4154 | 3506 | 648 | 51 | 38 | 9 | 72 | 63 | 126 | 359 | 203 | 62 | 24 | 289 |

## Arithmetic

- Misses = scored - hits: 965-867 = 98; 521-458 = 63; 500-341 = 159; 724-635 = 89; 909-759 = 150; 535-446 = 89.
- Fixable per despatch: 240: 5+4+0+17+12+12 = 50; 241: 6+5+0+6+10+12 = 39; 312: 10+8+2+7+12+39 = 78; 123: 10+7+0+18+5+10 = 50; 178: 13+10+5+15+16+38 = 97; 183: 7+4+2+9+8+15 = 45.
- Not fixable: 240: 37+4+7 = 48; 241: 17+5+2 = 24; 312: 74+6+1 = 81; 123: 25+10+4 = 39; 178: 33+16+4 = 53; 183: 17+21+6 = 44.
- Row checks: 50+48 = 98; 39+24 = 63; 78+81 = 159; 50+39 = 89; 97+53 = 150; 45+44 = 89.
- Scored: 965+521+500+724+909+535 = 4154. Hits: 867+458+341+635+759+446 = 3506. Misses: 4154-3506 = 648.
- Fixable: 50+39+78+50+97+45 = 359. Not fixable: 48+24+81+39+53+44 = 289. 359+289 = 648. Share 359/648 = 0.554.
- Class totals: UB 5+6+10+10+13+7 = 51; UL in 4+5+8+7+10+4 = 38; UL out 0+0+2+0+5+2 = 9; T right 17+6+7+18+15+9 = 72; T wrong 12+10+12+5+16+8 = 63; wrong P 12+12+39+10+38+15 = 126; 51+38+9+72+63+126 = 359.
  Wrong S 37+17+74+25+33+17 = 203; doubt 4+5+6+10+16+21 = 62; mark 7+2+1+4+4+6 = 24; 203+62+24 = 289.

## Misses after the last hit (gate_tail.txt)

Groups after a despatch's last hit have no clear text left to match: no key can hit them.
- Tail misses: 240: 4 (mark 3, P 1); 241: 3 (P 2, doubt 1); 312: 96 (wrong S 57, wrong P 27, T wrong 6, UB 2, UL in 2, UL out 1, doubt 1); 123: 1 (doubt 1); 178: 6 (mark 2, P 2, UL out 1, T wrong 1); 183: 2 (P 1, T wrong 1). Total 4+3+96+1+6+2 = 112.
- Fixable-class tail: 1+2+(27+6+2+2+1)+0+(2+1+1)+(1+1) = 1+2+38+0+4+2 = 47. Not-fixable tail: 3+1+(57+1)+1+2+0 = 65. 47+65 = 112.
- Outside the tail: misses 648-112 = 536; fixable 359-47 = 312; not fixable 289-65 = 224; 312+224 = 536. Share 312/536 = 0.582.
- No 312: 96 of its 159 misses (60.4%) lie after the last hit (the clear sheet stops at a catchword; H1 flag). Its weakness is mainly that cut, not the key; v8 is not expected to change it much.

## Coverage of the missed codes in the new T3+T4 ciphers (miss tokens whose code occurs as a sure group)

| class | all H1 | code in T3+T4 |
|-------|--------|---------------|
| unseen bare | 51 | 13 |
| unseen lettered, base in key | 38 | 3 |
| unseen lettered, base unseen | 9 | 2 |
| T right | 72 | 35 |
| T wrong | 63 | 43 |
| wrong P | 126 | 115 |
| wrong S (not fixable, shown for reference) | 203 | 202 |

T3+T4 ciphers: 13,868 sure group tokens, 1,642 distinct codes. Presence of a code is not a new value: the build rule decides.

## Fixed choices for v8 (made here, before alignment)

- Inputs: v7 inputs unchanged + the 22 T3+T4 pairs (stamp manifest 38222b5c...), aligned by scorer A with key v7 as anchor, numbered despatch only (cut_clear.py v1.0).
- H1 ledgers (Nos 240 241 312 123 178 183): NOT entered. Reasons: (1) protocol section 2 names the spent-test ledgers for v7 only; line 8 adds no input for v8; (2) No 240 is a barred neighbour of H2 No 239 (section 6); (3) the H1 lines lie on the closed ZbPop 14 scans that build_v7.py F3 guards, some of them spreads shared with H2 neighbours; (4) H1 hits are look-ups of key v7 itself and add no independent value.
- T3+T4 against the bars: none of the 22 Nos is in H1, H2, the barred neighbours (112 114 122 124 126 177 179 182 184 195 197 238 242 244 245 247 311 313), the kept-out set (73 81 89 98 105 148 171 255), and no cipher line is on a closed ZbPop 14 scan (s107 s122-125 s209-210 s217-218 s232-233 s299-305 s309-312).
- Build rule: build_v7.py's rule unchanged (two-context rule, S/P/T/N, E6, slot rule, audit syll_init protect 4, --noread); only input lists change. Regression: leaving out the 22 must reproduce key v7.
