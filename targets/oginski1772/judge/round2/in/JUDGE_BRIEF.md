# Blind second reader: brief (v1.0)
You are judging three decoded cipher passages from 1772-1774 Polish diplomatic letters (Vienna to Warsaw). You get ONLY the decoded values, group by group (LETTER_C.tsv, LETTER_D.tsv, LETTER_E.tsv). You do not get the key, the cipher numbers or anyone's reading. Do not search for these letters or for any reading of them.

Each decoded value is a whole word, a syllable or a single letter of 18th-century Polish (old spelling: y for j, i for j, ie for je, etc.). A word is often built from several consecutive values (e.g. "po" + "da" + "ni" + "a" = "podania"). Nulls (·) are padding; skip them. Text in {braces} was clear text in the letter.

Do:
1. Join the values into words and write the passage in Polish, marking holes [...] and guesses [?word].
2. For EVERY group id give one judgement: S = the value fits a word you are confident of in this context; P = it fits only a guessed or doubtful word; N = it fits nothing; NULL for ·.
3. Give an English translation with the same holes.
4. Count S, P, N, NULL per letter and show the arithmetic.
Do not change any value; if you think a value is wrong (e.g. one letter off), say so in a note, keep the judgement for the value as given.
Output: JUDGE_C.tsv, JUDGE_D.tsv and JUDGE_E.tsv (id, value, judgement, word it belongs to), and JUDGE_READING.md.
