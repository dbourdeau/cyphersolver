# Protocol, fixed before any score was computed (24 Dec 2026)

Origin of the hypotheses. The values below were found by hand, by reading the clear French around the open stretches
of `brackx/decode_tvd_r5.txt` and the part of the marginal gloss that shows on the figure already in the repository
(`docs/noailles1558_f60r.jpg`, blocks A and B only). They were therefore known before this protocol. What follows
measures them; it is not a held-out test, and no held-out test is claimed.

Proposed changes to key r5 ("r6"):

| label | r5 | r6 | where |
|---|---|---|---|
| 7 | t | c | A2 conduicte, C2 prouffict, C2 d'accumul-, C5 charitables (all 4 tokens) |
| y | v | de | A2 peu de conduicte, C3 deuiennent (both tokens) |
| Ob | open | c | C2 d'accumul- |
| ag | open | m | C2 d'accumul- |
| + | open | a | C5 charitables |
| qx | i | b | C5 charitables |
| lp | open | est | C5 este |
| 4o | o (tentative) | g | C6 guer-es |
| tri | st (tentative) | dit | B2 me dit |
| FF | t (tentative) | [ambassadeur] | B3 son ambassadeur |
| B2 token after O? | 8 = qui | ag = m | B2 me dit; a correction of the label, not of the key |

C6 `6` stays d in the key: "guerdes" is printed as decoded and "guerres" is marked as a repair.

Tests (character 5-gram model without spaces, add-k interpolation, trained on French printed letters of the late 16th
century; u/v and i/j folded; score = mean log-probability per letter over blocks A, B, C, the word sign FF, the
vocative OO and the signs without a value breaking the text):

- T1. r6 minus r5 on the same letters. Because r6 fills signs that r5 leaves open, the decisive comparison is T2.
- T2. 5,000 random alternatives to r6: the same labels receive random values of the same length, drawn from the
  corpus frequency of 1-, 2- and 3-letter strings. Pass: r6 above every one of them.
- T3. One label at a time, the others at r6: rank of the proposed value among all 23 letters (or, for y, lp, tri,
  the 300 commonest strings of 2 or 3 letters). Supported: rank 1. Not contradicted: rank 2 or 3. Otherwise dropped.
- T4 (calibration of T3). The same ranking for every label of r5 that is firm, one letter long, and not changed here:
  share recovered at rank 1, by number of tokens. T3 for a one-token label is worth what T4 gives for one-token labels.
- T5. "charitables": stretch C5 `7 dag3 + Zo dag A t qx 5 q f` with 7, + and qx unknown (pattern ?h?rita?les), looked up
  in a lexicon from the same corpora plus the repository French list. Controls: the same search for 2,000 patterns
  made by putting the 8 known letters through random permutations of the r5 letter values. Reported: matches for the
  real pattern, and share of controls with at least one match.
- Gloss. A second reader who has seen neither the cipher, the key nor this file copies the gloss of blocks A and B
  from the figure and compares sign shapes given under neutral names. y = de, tri = dit and FF = ambassadeur are kept
  only if that copy has "peu de", "dit" and "(am)bassad-". The B2 relabelling is kept only if the reader finds the sign
  closer to the described `ag` than to the A2 `8`.

Grades: "firm" needs two tokens in two different words, or one word plus the gloss. Everything else is tentative.
The class stays "read in part" whatever the outcome.
