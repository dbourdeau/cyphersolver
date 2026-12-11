# D.75 (catalogue 4396): rounds

## Round 1: frozen key on frozen transcription

- Key: `keyB/key_v1.json` (163 signs; SHA-256 `2c81c5e9...`, commit 475b281ad), built from the three glossed pairs
  D.66/67, D.68/69, D.70/71 and the copies D.76, D.73, D.77 before D.75 was opened at reading size.
- Transcription: `transcription_round1.txt` (SHA-256 `5deda249...`, commit 75b60cfb7), made before the decoder ran.
- Output: `decryption_round1.txt`, `round1_stats.json`: 1,020 signs; 932 valued, 11 nulls, 10 cancelled, 67 with no
  value (49 types); 93.4% of signs covered.
- Nulls (`round1_nulls.json`, 1,999 draws each, seed 20261208, Spanish letter trigrams): observed -2.2147 per
  letter; shuffled signs -2.8099 (z 19.4); shuffled key -2.9247 (z 5.6); random key -2.9363 (z 4.3); random letters
  -4.2304 (z 33.7). No draw of any null reached the observed value (p = 0.0005 each).

Round 1 is the test of the key: it was fixed before the target was read, and it turns the target into Spanish.

## Round 2: image checks where the sense broke

Each place was enlarged 6x from the PARES frame (`work/ztok.py`). The 23 sign differences between
`transcription_round1.txt` and `transcription.txt`, as the diff gives them, and what the image shows:

| line | round 1 | round 2 | what the image shows |
|---|---|---|---|
| p1.01 | ?9 | 9 | closed loop and short straight tail of the figure 9; doubt settled (c of c-reciendo) |
| p1.04, p2.01 | lix | Lix | name only: the same tall l as in Lim, Liz, Lom: (no change of sign) |
| p1.05, p1.07, p1.12 | ?sit | sit | one minim between s and t; sut at p1.03 and p2.20 has two joined minims, set has a looped e; doubt settled |
| p1.11 | yi | 91 | typing slip in round 1: the sign is a closed 9 and a 1 (que of Mastri-que) |
| p1.14 | 16 16^h4 | ib ib^h4 | i and a b with a looped ascender, twice, the second cancelled (sa-li-r) |
| p1.19 | 164 | ?16 ?4 | three figures, the 4 set a little apart; one code 164 or the signs 16 and 4. The image does not decide; the sense does (y a-b-ri-gu-e). Kept doubtful |
| p2.03 | ls | D1 | tall stroke with the heavy dot at lower left (o of disposici-o-n) |
| p2.03 | y | y_ | a stroke under the y (d of d-el Imperio) |
| p2.03 | g ox^h4 | ?pox^h4 | one cancelled group, pox rather than g and ox; cancelled either way |
| p2.05 | xof o x | xef ox | e, not o, in the first group; o and x are one group (re-s-pe-to) |
| p2.09 | 91 | yi | open y and i (entenda-is) |
| p2.11 | 119' | 11 91 | two groups with a point after each (antever que) |
| p2.16 | TH | ?e | round body with a bar inside and none outside; between e and TH. Kept doubtful (gra-n-des) |
| p2.17 | s | S | a tall long s with a descender, not the small s (= g); a sign with no value in the key |
| p2.17, p2.20 | fer^TRI | fer^CAR | the mark over fer is an open caret, point up; the null triangle (p2.06, p3.09) is closed and stands on its point |
| p2.18 | z4 | 4 | a plain 4 (señor-a) |
| p2.18 | set | sit | one minim (mi tia) |
| p3.02 | ?e | e | an e with the tail drawn out at the line end; doubt settled (do-n) |
| p3.12 | 91 | yi | open y and i (-e-is) |

Places looked at and left as transcribed, because the image shows what round 1 has: p1.05 and p1.07 `12` and `h`
(h-r-mi-l-la-r); p1.13 `46` (to-ra); p2.01 `op y_` (so d); p2.02 `ap` (sa); p2.05 `7` (s t as); p2.07 `for` (ol);
p2.11 `ex^4` (prese-te te-); p2.15 `yo ya` (podri-os-as-er); p2.21 no `ha` after `44` (Cordo); p3.02 plain `x`
(alemane-p); p3.04 `?16` (asi-s-y-ti-r; the 6 is open, the sign stays doubtful); p3.07 `94` (corresponde-de-s);
p3.08 `e4` (co-u); the codes 103, 113, 130, 190, PI, pE, nE, Lil_, Lin, Lin:, Luc, may, pat, faz and `?nul`.
These are the clerk's text; the reading emends thirteen of them and counts each as a hole.

Key after round 2:

- `keyB/key_v2.json` (SHA-256 in `keyB/freeze_v2.sha256`): v1 with two corrections to the training alignments
  (the code for mucho is named Lam; the doubling mark `^4` of D.66 line 4 is entered). No value was added to it
  from D.75.
- `key_additions.json`: 38 values inferred for this letter (grade I), each with its basis (37 in round 2, one more
  in round 3). None is attested in an
  aligned pair, so no word that needs one is counted. Two of them (103, faz) rest on a printed parallel found
  after the reading (PRIOR_ART.md).
- `keyB/grid_v2.json`: cells of the syllable table filled only in rows with at least two attested cells.

Output after round 3: `decryption.txt`, `round2_stats.json` (1,020 signs: 990 valued, of which 931 C, 4 P, 55 I; 11
nulls; 8 cancelled; 11 with no value). With the attested key alone (`round2_stats_attested_key_only.json`) 936 signs
are valued and 65 have none. Nulls on the round-2 files (`round2_nulls_attested_key.json`, `round2_nulls.json`): no
draw of any null reaches the observed value.

## Round 3: one group renamed after D.80 was read

The underlined group at p2.08, named Lil_ in rounds 1 and 2, is the same group as the underlined `Al_:` of D.80 line
c9 (6x comparison, `data/093/crops/D75_cmp.jpg`, `D80_cmp.jpg`): a letter like A or U joined to l, underlined. It is
named `Al_` in both letters now. D.75 has it before "prudencia y zelo de mi servicio", D.80 (with a colon) before
"parecer": vuestra and vuestro. Entered as an inferred value; the word is still not counted. No sign was read
differently and the number of sure words did not change.

## Count

`work/count_words.py` checks `reading_src.txt` letter for letter against the decryption and writes `words.tsv`,
`count.json`, `reading_es.md`. Rule: a word is sure when every sign in it has a value attested in an aligned letter
(grade C or P), no sign is still doubtful, and the reading prints what the key gives.

- 445 cipher words (16 words in clear and the 6 repeated words are not counted).
- 358 sure = 80.4%: **read in part** (the bar for "read" is 95%).
- Holes: 56 words on inferred values, 13 emended, 12 with an unvalued code or unread, 6 on a doubtful sign or mark.
- Under the rule written in PREREG.md (a cell of the syllable table counts when it occurs in two different words):
  362 = 81.3%.
- Sure and probable words together: 420 = 94.4% (information only).

What keeps it under 95%: the nomenclator. The three training letters are short and about one matter; D.75 uses
49 signs they do not contain, most of them word codes.
