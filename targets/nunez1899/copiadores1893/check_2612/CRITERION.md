# Criterion for applying the word lists of 26 December 2026 to 10820, 10823, 10824, 10825

Written before any lookup by program and before the control was run. Known at the time of writing: the README of PR #4279
names six open words of these telegrams that have a value in its list (crossing, ropilla, verdugos, cadet, embreadura, relajo)
and gives those values. So the fills are not blind. The control below had not been run.

1. Texts: `copiadores1893/telegrams.tsv` and `words.tsv` on main at 0c017222, unchanged. Only words with basis O are looked up.
2. Match: the code word without accents and case, exact. First `camacho1902_09/values.tsv` (basis W), then the list of PR #4279 at a039fd2f (basis L).
   A value "?" is no value. If the two disagree, the word stays open.
3. Other endings (basis E): only if the two code words differ in a Spanish ending (number, gender, person, tense, clitic) and all entries of that stem agree. English code words: exact only.
4. A value is put in as it stands. Of two wordings of one value ("publicacion / publicaciones") the one that fits the number is taken. No value is changed to suit the sentence.
5. Control A, agreement: for the words of the four telegrams that already have a value with basis T or N, does the list of #4279 give the same value? Compared with 10,000 lists whose values are shuffled among the code words. Pass: no shuffled list reaches the count of the true list.
6. Control B, context: character 5-gram model (Witten-Bell) of the Spanish readings of this folder, without copiadores1893. Score: mean log-probability per character of the four telegrams with the fills of rule 2. Compared with 10,000 draws in which each filled code word gets the value of another entry of the list of #4279 (one draw per code word, used wherever it occurs). Pass: at most 1 % of the draws score as high. Reported per telegram too, without a threshold.
7. If A or B fails, the values are given as proposals only and no count is changed.
8. Counts with `ministro1894_99/count.py`. State by the rule already in use in `ministro1894_99/README.md`: under 40 code words, at most two open words and the open words do not carry the sentence = read; otherwise read in part, or decoded.
