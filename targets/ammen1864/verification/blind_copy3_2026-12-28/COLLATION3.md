# Three-way collation: the blind third copy, 28 December 2026

**The three copies.**

- **A**, the first copy: `../../transcription.txt`, made on 3 Nov 2026 by the AI agent that Brice Dudout ran for this
  sheet, frozen before any calculation (see `../blind_copy_2026-12-28/COLLATION.md` for what is known of its order).
- **B**, the blind second copy: `../blind_copy_2026-12-28/`, 28 Dec 2026, an AI agent with no repository access and
  no key.
- **C**, the blind third copy: the files beside this one (`p2070.txt` telegram, `p2071.txt` docket, `letters.md`
  letter-shape notes, `README.txt`), made on 28 Dec 2026 by an AI agent with no repository access, no key, no route,
  no reading and no sight of A or B, from the Ball State IIIF images (LSTACivWar 2070 and 2071, fetched once each).
  Those files are not edited.

No person has copied or checked the sheet. `collate3.py` aligns the three copies word by word (output:
`result_collation3.txt`; with `--strict`, `result_collation3_strict.txt`). All three give the same 13 body lines and
107 words with the interlinear null, so the alignment needs no guessing.

**Rule** (maintainer decision of 28 Dec 2026, recorded in `../../NOTES.md`). A place where A and B agree and neither
doubts stays settled whatever C reads: two of the three copies still agree undoubted. A place where A and B differ,
or where either doubts, is settled when C reads it undoubted and agrees with an undoubted reading of A or of B, so
that two of the three copies agree undoubted; otherwise it stays a hole. A cipher word is sure when it was sure in the
first count (not a code word valued from the print, not a probable word, not an emended word) and its place is
settled with A's word, the word the reading uses.

**Doubts.** A's doubts are the words NOTES.md names under "Transcription doubts" (rig., both T., or, me), and B's are
those of its `letters.md`, both exactly as in `../blind_copy_2026-12-28/collate.py`. C's doubts are the entries of its
`letters.md` (`C_DOUBTS` in `collate3.py`). As for B, an I/J alternative, the place of an i-dot and a capital only
are not doubts on the word. For C two more kinds are not: an alternative that differs only by a full stop (Capt /
Capt., sig. / sig, hell / hell.), and "+" / "&", one sign. With the stop-only entries counted as doubts
(`--strict`), Capt (token 30) stays a hole and the count is 72 of 90 (80.0%).

## Places (107 body words)

| | Places | Cipher words | Nulls |
|---|---|---|---|
| agree3 (all three the same, none doubts) | 73 | 64 | 9 |
| settled 2 of 3 | 14 | 12 | 2 |
| unsettled | 20 | 14 | 6 |

Words that differ in at least one copy (capitals aside): 6, tokens 3 (T. / T. / T.r), 9 (following / follwing /
following), 38 (rig. / sig. / sig.), 99 (newer / never / never, a null), 106 (me / M / M) and 107 (are / are. / are.,
a null).

### Settled two of three

Settled by C where A and B differed or one of them doubted (4): following (9: B "follwing", doubted; C "following"
undoubted, with A), Capt (30: B doubted C / L; C undoubted, with A), will (82: B doubted will / well; C undoubted,
with A), and the null hell (81).

Settled by A and B, where C alone doubts (10; C does not unsettle them): W. (20), his (23), twenty (25), Genl. (31),
Sept (47), to (65), Genl (85), Know / know (94), Cypher (105), and the null quiet (55).

### Unsettled (20)

| Token | A | B | C | Note |
|---|---|---|---|---|
| 3 | T. (doubted) | T. (T / J) | T.r (T.r / S.r / T.) | W. **T.** Sherman; all three doubt; B and C both see a raised mark after the T |
| 7 | G | G (G / 4) | G (G / y / 4) | A. A. **G.** |
| 12 | ink | ink (ink / inh) | ink (ink / irk) | code word; a hole in any case |
| 17 | or (doubted) | or (or / n) | or (or / n / w) | emended N.; a hole in any case |
| 21 | T. (doubted) | T. (T / J) | T. (T. / S.) | emended L.; a hole in any case |
| 22 | the | the (the / tre) | the (the / tre) | to **the** nearest |
| 38 | rig. (doubted) | sig. (sig. / rig.) | sig. | C reads sig. undoubted, but no undoubted A or B reading agrees with it; probable Sig., a hole in any case |
| 44 | recd | recd (recd / reed) | recd (recd / reed / recol) | I have just **recd** |
| 53 | D | D (D / to) | D (D / ?) | J. **D.** Webster |
| 58 | he | he (he / be) | he (he / be) | that **he** has |
| 66 | acknowledge | acknowledge (n / m) | acknowledge (written ackrnvledge) | and **acknowledge** receipt |
| 74 | a | a (all a / alla) | a (all a / alla) | A. **A.** [G.] |
| 88 | G | G (G / 4) | G (G / y / 4) | **G.** M. Bascom |
| 106 | me (doubted) | M (M / me / Mr) | M (M / m / Mr) | emended M.; B and C read M, both doubted; a hole in any case |
| 71, 72, 73, 91, 99, 107 | | | | nulls (G, Odd, all, well, newer / never, are / are.): no effect on the count |

In every unsettled place the three copies give the same word (C adds a raised mark after the T. of token 3), or C
gives the word B gives, and the grid and the print want that word: none of them changes the reading. They stay holes because two of the copies doubt a letter there.

## Heading, foot and docket (outside the count)

| Place | A | B | C |
|---|---|---|---|
| H1 | Knoxville, Sept. 29 '64 | Knoxville, Sept. 29" 64 | Knoxville, Sept. 29th 64 (doubt: 29" / 29) |
| H2 | Brig Gen Ammen | the same | the same |
| H3 | Comdg Dist. E. Tenn. | Comdg Dist. E. Tenn: | Comdg Dist. E. Tenn: |
| Foot | 54 | 54 (54 / S4) | 54 (54 / 34) |
| Docket | Knoxville Sept 29 '64 / No signature / To Brig Gen Ammen / Dispatch in cypher | Knoxville Sep 29" 64 / No Signature / to / Brig Gen Ammen / Dispatch in cypher | Knoxville Sep. 29" 64 / No Signature / to / Brig Gen Ammen / Dispatch in cypher |

The date (29 Sept 1864), the address, the foot figure 54 and the docket agree in all three, apart from the mark after
29, stops, capitals and the interlinear "to".

## Count

90 cipher words; **73 sure (81.1%)** by the two-of-three rule (72, 80.0%, with `--strict`); 17 holes: the 8 of the
first count (ink, muscle, maxim, was, rig., T. = L., or = N., me = M.) and 9 copy holes (tokens 3, 7, 22, 44, 53, 58,
66, 74, 88: T. of W. T., G of A. A. G., the, recd, D of J. D., he, acknowledge, the second A. of A. A., G of G. M.).
After the two-copy collation: 70 of 90 (77.8%); before it: 82 of 90 (91.1%). Three copy holes move to sure:
following (9), Capt (30), will (82). Nine places where only C doubts, and A and B agree undoubted, stay sure (W., his,
twenty, Genl. twice, Sept, to, know, Cypher). No word of the reading changes.

The 9 copy holes are workable: a person reading the Ball State images can settle them (a further AI copy would need a
new decision on how it counts). No copy calls the scan illegible at any of them (C: "0 unreadable").
