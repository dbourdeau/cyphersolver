# Second reading of the signs of 14 words, R8505 (written before any answer)

Question: 14 words of the letter are counted as holes because one of their signs failed the
first blind check or was not tested. Does a second reader, who does not know which class is
expected, give each sign of these words the shape the transcription gives it?

Material: our own crops from the DECODE photographs, all signs of the 14 words (not only the
doubtful ones), shuffled with control signs whose class is known from other lines.

What the reader knows and does not know. The reader knows the 14 words (they were in the
request) and saw the strips of these words in order to place the frames. The reader has not
opened the list of expected signs, the key, the answers of the first check or its results.
Shape names were tied to transcription classes on OTHER lines only (1.2, 1.5, 1.10, 4.1-4.7);
that table is `shapes.tsv`, frozen here.

Rule, fixed now:
1. The sheet is valid if at least 95 % of the controls are named correctly.
2. A shape is usable if every control of that shape is named correctly (at least 2 controls),
   and at most one control of another shape was wrongly given that name.
3. A target sign is confirmed if its shape is usable, the answer carries no "?" and it equals
   the shape of the expected class.
4. A word counts if ALL its signs are confirmed and each of these signs has, in the key as
   committed, the letter the word needs. Otherwise it stays a hole. No second try on a sign.
5. No other word is changed by this check.
