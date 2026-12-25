# Rule for the number passages of the dispatch "N. 4" (ff. 96r-97v), written before decode2.py was run
1. Input: f96_ciphertext.txt (first copy), second_copy/copyN.txt (blind second copy), key_f4.tsv unchanged (hash in hashes.txt). None is changed afterwards.
2. Numbers 1-90 take the letter of the key. Three-digit numbers and the signs TRI, CR are dropped (word dividers or nulls). @X is the name of f. 4r.
   The Roman numerals are not in the key: they are shown as they stand and counted as holes. "ARR?" is not counted: the second copy takes it for the end of a word of the line above.
3. Doubtful groups: every value given in either copy is decoded and shown.
4. Control: 5000 shuffled keys, seed 1673, same score and same reference text as in RULE.md, over the five passages. Pass = true key above all.
5. Comparison with f. 8r: that note, copied by both readers BEFORE this dispatch was found, seems to be the contemporary decipherment of it.
   Each decoded word is looked up there (same word, spelling differences allowed and listed).
6. Grades as in RULE.md: sure only if every group gives the word unchanged; probable if an alternative or a changed number is needed.
   Counts with names as words, without names, and with the Roman numerals as holes. 95 % sure = read; 60 % = read in part.
7. Not blind: f. 8r had been read, and several words were recognised by eye while copying. This is a check of the key and of the copy, not a discovery.
