# A period key sheet for family G (catalogue 2634): Cremona, Biblioteca Statale, ms. Albertoni 97, f. 47, "Cum Johanne bono de Mortario"

Added 12 Dec 2026 by Andrew Beling (ajbeling), with AI agents (Claude Opus 5.5). No person has checked it. A second AI agent
of ours (Claude Opus 5.5, 12 Dec 2026), which did not build it, checked the identification evidence on the same images and reran
every script below. The sheet survives
only as DECODE's small image of the page (about 880 px wide); every reading of it below is an AI reading of that image.

**Two frozen tests of the sheet as a decoding key missed** (details at the end). What is offered here is a probable identification
of the sheet as the key of family G, which rests on what the images show, not on a decode.

## What the sheet is (seen on the image)
Albertoni 97 is the Milanese chancery's register of cipher keys, 1444-1466, with a contemporary index of correspondents
(DECODE record 2853, the whole volume as one PDF, 216 pages; single pages as records 9678-10169). Its index lists
"Cu Johe bono de Mortario fo 47", its only entry for him. f. 47 (PDF page 60, right half) is headed "M[edio]l[an]i vi februarii Mcccc[l...]ij" and "Cum Johanne bono de Mortario". The year is unclear on the small image: the builder reads 1452 or 1453; three blind readers read lxij or lxiij (1462/63), the third with about even confidence against lij; the checking agent could not decide. The register's order puts f. 47 among keys dated 1452-1453 (f. 42v, 1452; ff. 45-46, May and July 1453; f. 48, Pietro Cotta, 8 March 1453). It gives a homophonic alphabet a-z with extra signs
for a, i, o and u, double letters ("Geminate"), about 45 names and words (papa, re de Raona, re de Franza, duca de Modena,
marchese de Mantoa, Sigismondo Pandolfo, la Signoria de Venetia, Dose de Genoa, Messer Tiberto, Conte Jacomo Piccinino,
Quelli da Corezo, Roma, Bologna, Milano, Cremona; si, no, che, perche, pertanto, tanto, quanto, como, pratica, dinari,
cavalli, fanti, soldo, prestanza, qua, que, qui), a row of nulls ("nulle": groups read as 8ap, q/ fr, a cross, v', qq, lp,
8, zp, oo, gr, ti, cur, qn), and a note: "Quicquid ponetur inter hec duo signa [a circle crossed both ways; a trefoil] in cifra
et in latino nil importat".

## Why it is probably the key of family G (seen on the images unless marked)
- R5516 p. 1 is signed "Servitor Johannes Bonus"; R5522 p. 1 and R5519 p. 1 "Idem Servitor Johannes Bonus" (DECODE images).
  The sheet is for Johanne Bono.
- R5522 names "Messer Tiberto" in clear; the sheet has a sign for Messer Tiberto.
- The letters carry the sheet's null groups: runs of qq after cipher passages and the group "cur qn" (R5516, R5522). "cur" is
  also a null of the facing key (f. 46v), so it is a chancery habit and does not single out this sheet by itself.
- R5516, line 2: a passage between a circle crossed both ways (written above the line) and a trefoil, the two signs of the
  sheet's note. The passage opens with the Latin words "quid quid non est", as the note's "in cifra et in latino" allows. On
  the sheet these two signs are close to the signs for Conte Jacomo Piccinino and Sigismondo Pandolfo; a decode has to tell
  them apart.
- Inferred: family C, the letters of Tiberto Brandolini from Fosa near the Mirandola in January-February 1453
  (`targets/brandolini1453`), is the same war and season; this fits the earlier reading of the date (6 February 1452 or 1453).
  Tiberto Brandolini, captain of Venice until November 1452, was arrested in April 1462 and died in September 1462 (DBI, as
  cited there): a key of February 1462 naming him is possible, one of 1463 unlikely.

## Compared with Prabal Gupta's key
Prabal Gupta recovered a key for R5516, R5519 and R5522 from the ciphertext alone (`outside_prabal-rje_2026-11-19/`,
pull request 825; "key not confirmed" for R5516 in the review). His labels are local to each page and his files describe
no shapes, so the comparison goes through two blind readings of R5522 made for another purpose (`cremona_key_f47/readings/`):
each reader (H1, H2; Claude Opus 5.5) read the sheet and the letter with one catalogue of shape names. Where a row of his
transcription has as many signs as the reader's row, signs are paired in order; each of his labels takes the reader's
commonest shape, and that shape's value on the sheet is set against his value (`compare_gupta.py`; output
`compare_H1.tsv`, `compare_H2.tsv`).

- With H1 (10 of 17 rows pair, 357 signs): 243 agree (68%), 79 differ, 35 fall on shapes H1 did not find on the sheet.
  - Agree, among others: e (27 signs), l (23), a (22), n (19), r (17), d (14), t (13), m (12), i (12), c (12), s (11), o (11 + 11), p (9), g, u, h.
  - 12 differences are signs that the sheet gives as words or names and his key as letters: Messer Tiberto (his l, 3 signs),
    che (his e, 4), tanto (his i, 2), Venetia (his t, 1), Conte Jacomo Piccinino (his i, 2).
  - 16 are signs that the sheet gives as nulls and his key as letters (his i, r, e, t, z).
  - 51 are letter against letter. The largest are his a against the sheet's f (22 signs) and his i against the sheet's a (13). Both rest on the sheet's x-shaped signs, which the small image does not separate well: the first blind reader of the sheet read a as x.
- With H2 (only 4 rows pair, 116 signs): 58 agree, 46 differ, 12 off the sheet as read.

Most of the 51 letter differences fall on shapes that the small image does not separate well (the two x shapes, 35 signs; a
shape read as F, 8), so they do not show that his key is wrong. Where the sheet's che and Messer Tiberto fall in his own decode,
row C09 "dapoi e ho veduto l inimicho" becomes "da poi che ho veduto Messer Tiberto inimicho"; in the same row one of the sheet's
null calls breaks his "veduto", so not every difference is a correction (observed after the tests, not scored). So most of his
values recur on the sheet, and the sheet adds word and name signs that his key spells as letters. Nothing in his files is changed.

## The two frozen tests (registered misses)
1. **R5516 p. 1** (`cremona_key_f47/test1_R5516/`; plan time-stamped by DigiCert 12 Dec 2026 03:38:25 GMT, before any
   decoding). The key was read blind by one AI reader, and the letter by two others. The builder mapped the key reader's shape
   names onto the letter readers' names. Italian word coverage 0.086. All 1,000 shuffled keys scored lower (maximum 0.079),
   but the pass mark was 0.15: **miss**.
2. **R5522 p. 1** (`cremona_key_f47/test2_R5522/`; stamped 04:12:09 GMT). Each of two new blind readers read the sheet and
   the letter with one set of shape names. Coverage 0.174 for H1 (shuffled maximum 0.076) and 0.041 for H2 (19 of 1,000
   shuffled keys at or above). The mark was 0.20 in both arms: **miss**.

A pass would have said that the sheet as read decodes these letters. The misses do not rule the sheet out: the readers'
shape names did not line up, and the image is small. After the second run, arm H1's decode was read as Italian in part.
That reading was not scored and is not offered here.

## Rerunning the files
From `targets/sforza1598/`:
- `python -I cremona_key_f47/compare_gupta.py outside_prabal-rje_2026-11-19 H1 cremona_key_f47/readings/key_H1.tsv cremona_key_f47/readings/letter_H1.txt` (and the same with H2) gives `compare_H1.tsv` and `compare_H2.tsv`.
- In `cremona_key_f47/test1_R5516/`: `python -I measure_G.py key_settled_G.tsv lex_italian.txt 1000 inputs/settled_R5516.txt` gives `RESULT_G.txt`.
- In `cremona_key_f47/test2_R5522/`: `python -I measure_H.py lex_italian.txt 1000 inputs/key_H1.tsv inputs/letter_H1.txt` (and with H2) gives `RESULT_H.txt`.
- The time-stamped manifests hash the files under these names. The plans' own text uses earlier names: `settled.txt` is
  `inputs/settled_R5516.txt`, `decode.py` is `decode_G.py`, and `../freeze/` is `../test1_R5516/`; `decode_G.py` cites the plan as
  `PROTOCOL_T.md`, which is `PROTOCOL_G.md`. The frozen files are left as stamped.

## Open
- A better image of f. 47 (Biblioteca Statale di Cremona), then the sheet settled against the letters' shapes, and its year.
- A test written down first on R5519, with one shape catalogue shared by key and letter readers.
