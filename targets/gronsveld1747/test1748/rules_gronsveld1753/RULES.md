# Unseen test of the key of gronsveld1753 + gronsvelt1754 on Gronsveld's other letters. Written before any of them was opened.
What we have seen of them: nothing but the folder titles (1.10.29 inv. 3994, 4023, 4060, 4107, 4146, 4192, 4224, 4272, 4302, 4325). Gronsveld 1747 (inv. 3940) has another code and is not part of this.

1. KEY.tsv is fixed: tables A (824^), B (348'), C (821''', and ''857 in 1754), word list W. No value is changed or added before a letter is scored. A value learned from one letter may be used on a later one only as a second, separate figure.
2. Every letter with numbers is copied twice from the image by readers without a key, a clear text or any reading. Differences are settled on the image alone. The settled copy is hashed.
3. `unseen.py read` is then run once. Table in force: the one the last switch sign calls; before the first switch the one of A, B, C with the best language score, and the shuffled keys choose in the same way. Its output and our own reading are hashed.
4. Only then is a clear copy opened at reading size. It is copied, and `unseen.py score` is run once.
5. Pass, per letter and per table: more letter signs placed than with each of 500 shuffled keys. A table with fewer than 15 signs that have a value is reported and not judged. Word signs are counted apart, by hand, with their Dutch or French word.
6. A letter may be in another code. We say so only if its marks or its clear copy show it, and we then report the letter as "another code" with its figures. A letter that fails without such a sign counts as a failure of the key.
7. Words read: a cipher word counts when every sign has a value in KEY.tsv in the table in force and the word makes sense in the sentence. All failures are reported.
To see which scans have numbers and which have clear text, contact sheets too small to read words are used.
Checks of the program made before this freeze: on the letter of 3 April 1753 (the source of most values, so a fit) 207 of 213 letter signs are placed, shuffled keys at most 100; on a wrong text (gronsveld1747, 12 Dec) 97 of 213, shuffled keys at most 99.
