# Protocol, Wien 196/1 (September 1731), written 27 Dec 2026 before the numbers were copied from full-size images

Question: does the small code of the Bavarian legation in Vienna, published in this repository for 1719-1726, still hold in September 1731?

Set: all 23 images on which the survey saw cipher (130, 132, 137, 139, 144-146, 148-151, 154-157, 160-167). No sub-sample.

Key: `key-frozen.tsv`, a join of the published tables made by `build_key.py`. Nothing from 1731 is in it. Values of grade C or D only are not used in the test.

Copy: every number is copied from full-size images page by page, and the copies are hashed before any program applies the key.
**This is not blind.** One agent makes the copy, has seen the key table beforehand, and knows that a triage found about 24 of 26 numbers of image 155 in the 1726 table and that they gave German. There is one copy, not two.

Test: `test_key.py`, letter-trigram score at the junctions of neighbouring numbers (German corpus, Project Gutenberg 55171), key against 200 shuffled keys (seed 1) and 200 keys shuffled among values of equal length (seed 2). Struck-out numbers and clear text are left out. Numbers with a fraction sign count as symbols without a value.

Pass: over all images together, at least 40 pairs, and the key above every one of the 400 shuffled keys. The same is reported for every piece, and judged only from 40 pairs up. One run. If the test fails, no reading is offered.

Reading, only after a pass: a cipher word is "sure" if every number in it has a sure value in the frozen key and the word is understood in its place; otherwise probable (a grade C or D value, or a value from context), supplied or open. "Read" is used only for a whole letter with at least 95 % of its cipher words sure.

Corrections of the copy after the key is known are listed one by one, and the test result on the copies as first frozen stands.
