# Four-way collation: the blind fourth copy, 28 December 2026

**The four copies.**

- **A**, the first copy: `../../transcription.txt`, made on 3 Nov 2026 by the AI agent that Brice Dudout ran for this
  sheet, frozen before any calculation.
- **B**, the blind second copy: `../blind_copy_2026-12-28/`, 28 Dec 2026, an AI agent with no repository access and
  no key.
- **C**, the blind third copy: `../blind_copy3_2026-12-28/`, 28 Dec 2026, an AI agent with no repository access, no
  key and no sight of A or B.
- **D**, the blind fourth copy: the files beside this one (`p2070.txt` telegram, `p2071.txt` docket, `letters.md`
  letter-shape notes, `README.txt`), made on 28 Dec 2026 by an AI agent with no repository access, no key and no
  sight of A, B or C, from the Ball State IIIF images (LSTACivWar 2070 and 2071). Those files are not edited. Its
  README counts 21 doubts; the main ones are the first word of L13 ("M" / "No"), "follwing", "acknwledge", the G-sign
  and newer / never above L11.

No person has copied or checked the sheet. `collate4.py` aligns the four copies word by word (output:
`result_collation4.txt`; with `--strict`, `result_collation4_strict.txt`). All four give the same 13 body lines and
107 words with the interlinear null, so the alignment needs no guessing.

**Rule** (maintainer decision of 28 Dec 2026, four copies, recorded in `../../NOTES.md`). A place is settled when at
least two copies read it undoubted and agree, and no other reading has as many undoubted copies; otherwise it stays a
hole. The rule settles places on the sheet, whatever A read (session decision of 28 Dec 2026, `../../NOTES.md`): a
settled place is counted with its settled reading. Where that is A's word, the word is sure when it was sure in the
first count (not a code word valued from the print, not a probable word, not an emended word). Where it is another
word, the first count's verdict on A's word does not apply and the settled word is judged on its own
(`SETTLED_READINGS` in `collate4.py`). One place is of this kind: token 38, settled as "sig.".

**Doubts.** A counts as undoubted except the five words flagged after the decode (rig., both T., or, me; tokens 38, 3,
21, 17, 106). B's doubts are those of `../blind_copy_2026-12-28/collate.py`, C's those of
`../blind_copy3_2026-12-28/collate3.py`, both unchanged. D's are the body entries of its `letters.md` (`D_DOUBTS` in
`collate4.py`). As before, an I/J alternative, a capital only and "+" / "&" are not doubts on the word. An
alternative that differs only by punctuation is not either: a full stop or comma (C: Capt / Capt., sig. / sig; D:
sig. / sig,, General / General.) or an apostrophe (D: Capt / Cap't). With these counted as doubts (`--strict`), Capt
(token 30) is a hole again and the rig. / sig. place (token 38) is unsettled.

## Places (107 body words)

| | Places | Cipher words | Nulls |
|---|---|---|---|
| agree4 (all four the same, none doubts) | 72 | 64 | 8 |
| settled | 20 | 16 | 4 |
| unsettled | 15 | 10 | 5 |

Words that differ in at least one copy (capitals aside): 7, tokens 3 (T. / T. / T.r / T.), 9 (following / follwing /
following / follwing), 38 (rig. / sig. / sig. / sig.), 66 (acknowledge three times / acknwledge), 99 (newer / never /
never / newer, a null), 106 (me / M / M / M) and 107 (are / are. / are. / are., a null).

### Settled (20)

| Token | Word | Settled by (undoubted) | Note |
|---|---|---|---|
| 9 | following | A + C | B and D read "follwing", both doubted |
| 12 | ink | A + D | code word: a hole in any case |
| 20 | W. | A + B + D | C doubts |
| 22 | the | A + D | **new**: B and C doubt the / tre; D's only question is the capital |
| 23 | his | A + B + D | C doubts |
| 25 | twenty | A + B + D | C doubts |
| 30 | Capt | A + C + D | B doubts; C's and D's alternatives are punctuation only (a hole with `--strict`) |
| 31 | Genl. | A + B + D | C doubts |
| 38 | sig. | C + D | **new**: not A's word (rig., flagged); the sheet reads "sig.", the abbreviation Sig. (signed) before W. T. Sherman, read as written: sure; unsettled with `--strict` (then a hole, A's rig. = probable Sig.) |
| 47 | Sept | A + B + D | C doubts |
| 58 | he | A + D | **new**: B and C doubt he / be; D reads he undoubted |
| 65 | to | A + B + D | C doubts |
| 82 | will | A + C + D | B doubts |
| 85 | Genl | A + B + D | C doubts |
| 94 | know | A + B | C and D doubt Know / Knew |
| 105 | Cypher | A + B + D | D's question is the capital only |
| 10, 55, 81, 91 | | | nulls (now, quiet, hell, well): no effect on the count |

### Unsettled (15)

| Token | A | B | C | D | Note |
|---|---|---|---|---|---|
| 3 | T. (doubted) | T. (T / J) | T.r (T.r / S.r / T.) | T. (T. / S. / J.) | W. **T.** Sherman; all four doubt; B, C and D see a raised mark after the T |
| 7 | G | G (G / 4) | G (G / y / 4) | G (G / Y / 4) | A. A. **G.** |
| 17 | or (doubted) | or (or / n) | or (or / n / w) | or (or / n / ov) | emended N.; a hole in any case |
| 21 | T. (doubted) | T. (T / J) | T. (T. / S.) | T. (T. / J. / F.) | emended L.; a hole in any case |
| 44 | recd | recd (recd / reed) | recd (recd / reed / recol) | recd (recd / reed / recol) | I have just **recd** |
| 53 | D | D (D / to) | D (D / ?) | D (D / J / S) | J. **D.** Webster |
| 66 | acknowledge | acknowledge (n / m) | acknowledge (written ackrnvledge) | acknwledge (acknwledge / acknowledge) | and **acknowledge** receipt; only A undoubted |
| 74 | a | a (all a / alla) | a (all a / alla) | a (all a / alla) | A. **A.** [G.] |
| 88 | G | G (G / 4) | G (G / y / 4) | G (G / Y / 4) | **G.** M. Bascom |
| 106 | me (doubted) | M (M / me / Mr) | M (M / m / Mr) | M (M / No / Mr / Me) | emended M.; B, C and D read M, all doubted; a hole in any case |
| 71, 72, 73, 99, 107 | | | | | nulls (G, Odd, all, newer / never, are / are.): no effect on the count |

In every unsettled cipher place the four copies give the same word, apart from D's "acknwledge" (doubted, with
"acknowledge" as its alternative) and the raised mark after the T. of token 3; the grid and the print want that word.
They stay holes because at most one copy reads it undoubted.

## Heading, foot and docket (outside the count)

| Place | A | B | C | D |
|---|---|---|---|---|
| H1 | Knoxville, Sept. 29 '64 | Knoxville, Sept. 29" 64 | Knoxville, Sept. 29th 64 | Knoxville, Sept. 29 "64 (doubt: 29th 64) |
| H2 | Brig Gen Ammen | the same | the same | the same (doubt: Ammer / Amnen) |
| H3 | Comdg Dist. E. Tenn. | Comdg Dist. E. Tenn: | Comdg Dist. E. Tenn: | Comdg Dist. E. Tenn. |
| Foot | 54 | 54 (54 / S4) | 54 (54 / 34) | 54 (54 / 84) |
| Docket | Knoxville Sept 29 '64 / No signature / To Brig Gen Ammen / Dispatch in cypher | Knoxville Sep 29" 64 / No Signature / to / Brig Gen Ammen / Dispatch in cypher | Knoxville Sep. 29" 64 / No Signature / to / Brig Gen Ammen / Dispatch in cypher | Knoxville Sep 29 "64 / No Signature / to / Brig Gen Ammen / Dispatch in cypher (doubt: No / M) |

The date (29 Sept 1864), the address, the foot figure 54 and the docket agree in all four, apart from the mark beside
29 and 64, stops, capitals and the interlinear "to".

## Count

90 cipher words; **76 sure (84.4%)** by the four-copy rule (74, 82.2%, with `--strict`: Capt a hole and the rig. /
sig. place unsettled); 14 holes: 7 of the first count (ink, muscle, maxim, was, T. = L., or = N., me = M.) and 7 copy holes (tokens 3, 7, 44,
53, 66, 74, 88: T. of W. T., G of A. A. G., recd, D of J. D., acknowledge, the second A. of A. A., G of G. M.).
After the three-way collation: 73 of 90 (81.1%; strict 72, 80.0%); after the two-copy collation 70 of 90 (77.8%);
before it 82 of 90 (91.1%). Two copy holes move to sure: the (22) and he (58); and token 38 moves to sure with its
settled reading "sig." (the first version of this collation, earlier on 28 Dec 2026, kept it a hole because it counted
places with A's word only: 75 of 90, 83.3%). No sure word becomes a hole. The reading's words are unchanged; at token
38 the sheet is now read "sig." as written, where the reading had {Sig.} as a probable correction of "rig.".

The rig. / sig. place is settled as "sig." by C and D (B doubts it, A has rig.): two copies undoubted, and no other
reading has as many. The word is the abbreviation Sig. (signed) before "W. T. Sherman", read as written. A's "rig."
(the contributor read r from the letter shape) and the explanations offered for it, a Morse slip of one space or a code
word of the unknown card, are superseded (`../../NOTES.md`). With `--strict` the place is unsettled and A's word keeps
its first-count hole. No other place is settled with a reading that differs from A's: "M" for me (106) and "n" for or
(17) are doubted in every blind copy and stay unsettled. The 7 copy holes are workable: a person reading the Ball State
images can settle them. No copy calls the scan illegible at any of them.
