# D.80 (catalogue 4398): rounds

## Round 1: frozen key on frozen transcription

- Key: `keyB/key_v2.json` (hash in `keyB/freeze_v2.sha256`, commit 971d06f59), attested values only. It holds no
  value taken from D.75 or D.80.
- Transcription: `transcription_round1.txt` (SHA-256 `5b0740e2...`, commit 45e02bd05), made before the decoder ran.
- Output: `decryption_round1.txt`, `round1_stats.json`: 170 signs; 143 valued (all grade C), 6 nulls, 21 with no
  value (19 types); 87.6% of signs covered.
- Nulls (`round1_nulls.json`, 1,999 draws each, seed 20261208): observed -2.2528 per letter on 293 letters;
  shuffled signs -2.6724 (z 7.2); shuffled key -2.9325 (z 5.6); random key -2.9427 (z 3.8); random letters -4.2269
  (z 14.3). No draw of any null reached the observed value (p = 0.0005 each).

## Round 2: two groups renamed; inferred values added

Image comparison with D.75 (`data/093/crops/D80_cmp.jpg`, `D75_cmp.jpg`, 6x):

| line | round 1 | round 2 | what the image shows |
|---|---|---|---|
| c8 | ?urt: | ?uit: | the same group as D.75 p3.09 `uit'`: u, a short undotted letter, t. Named alike; the middle letter stays doubtful in both hands |
| c9 | ul_: | Al_: | the same underlined group as D.75 p2.08 (named Lil_ there, renamed Al_): a letter like A or U joined to l, underlined; here followed by a colon |

No sign was read differently. `key_additions.json` holds 11 values inferred for this letter (grade I), each with
its basis: four carried from D.75, four by the two attested mark rules, one cell of the syllable table, two from
context. Output: `decryption.txt`, `round2_stats.json` (170 signs: 155 valued, of which 143 C and 12 I; 6 nulls; 9
with no value, 8 types).

## Count

`work/count_words.py` (rule in D.75's ROUNDS.md): 98 cipher words (37 words in clear are not counted); 78 sure =
79.6%: **read in part**. Holes: 11 words on inferred values, 9 with an unvalued code. Sure and probable words
together: 89 = 90.8% (information only).
