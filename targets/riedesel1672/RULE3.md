# Rule for the passages of f. 84v and of the postscript facing f. 123, written before decode3.py was run
1. Input: f85_f123_ciphertext.txt (first copy), second_copy/copyN3.txt (blind second copy), key_f4.tsv unchanged (hash in hashes.txt).
2. Numbers 1-90 take the letter of the key. TRI, F, ARR and numbers above 90 are dropped (nulls or word dividers); this now includes the two-digit 99.
   SUN = König in Schweden, V = König in Franckreich (f. 4r).
3. Every value given for a doubtful group in either copy is decoded and shown.
4. Does the key of f. 4r cover the postscript? Tested on each letter separately: 5000 shuffled keys, seed 1674, score and reference text as in RULE.md.
   Covered = true key above all 5000 AND at least 60 % of the spelled words are German (or a foreign word usual in such letters). If not: "another code".
5. Grades as in RULE.md. Counts with and without the names written by one sign.
6. No clear text of these passages was known when this was written (views looked at: 000-011, 071-073, 081-086, 107-109, most at small size).
   Not blind all the same: while copying, "gegen" and "praes-" in letter 1 and "subsidien" in letter 2 were recognised by eye.
