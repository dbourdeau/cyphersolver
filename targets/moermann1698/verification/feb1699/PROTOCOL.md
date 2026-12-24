# Protocol: Mörmann letter answering "16 Febr. 1699" (BayHStA, Gesandtschaft Wien 115, views 199-204)

Written after two copies of the pages were made (hashes in SHA256-copies.txt) and before the key (key.tsv) and the code
list (codes.tsv) of PR #3621 were opened for this work.

Known in advance, said plainly: the task brief gave "alphabet 1-24, reversed, plus codes". Copyist A knew this and saw the
margin glosses; copyist B knew neither, but saw the glosses. So the copies are not blind to the glosses. The letter has a
contemporary decipherment in its margin: nothing here is a first reading of its content.

## Test 1, alphabet (held out)
Segments 3 and 4 (view 200 left): `5 80 20 96 39 8 23 136 14 20 16 300 23 20` and `1 300 20 39 16 17 66 14`.
The sign "lying 8" is read 8. Numbers 1-24 take the frozen key.tsv values; numbers above 24 inside a spelled group are nulls.
Compared with the glosses "verbleibe" and "zeihl". Score = letters agreeing in place / 14 (u = v, i = j).
Witnesses: 10,000 random permutations of the 24 letter values. Pass: score >= 0.85 and >= best witness + 0.30,
or, if the best witness of 10,000 is above 0.70 because the text is short, p <= 0.001.

## Test 2, codes
For every code that has a value in the PR's codes.tsv and stands opposite a gloss here: does the gloss agree in meaning?
Witnesses: 10,000 shuffles of the glosses among the codes. Every contradiction is reported.

## Rule for fixing a code
- sure: the code stands opposite a gloss word in one-to-one order, both copies agree on the figures, the meaning fits the
  sentence, and no use in reports 1698/1699 of the PR contradicts it;
- probable: the figure or the gloss word is doubtful, or the value rests on order alone in a gloss partly hidden;
- otherwise left open.
Substitution of new values in the published reports is reported place by place, with the ones that do not fit.
Hashed files of the PR are not changed; new results go to new files.
