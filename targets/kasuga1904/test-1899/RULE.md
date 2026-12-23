# Test of the second frozen key on telegrams of 1899

Written 23 December 2026, 14:18 CET, before any image of JACAR C11081493800 was opened. No score is known.

**Question.** `key2` was rebuilt from telegrams of 1903-1904. Do its entries have the same meaning in telegrams of 1899?

**Frozen.** `key2_frozen.tsv` (421 entries, the `key2.tsv` of commit 1fdc6895bc8), `score.py` (unchanged from the test of the first key), `main4.py`, `order.py`. SHA-256 in `RULE.sha256`.

**Test pages.** All telegrams in code words in C11081493800, with their glosses or clear texts in the same file. A page that cannot be read or reached is listed, not replaced.

**Known beforehand.** Four words of this file, published by S. Tomokiyo (Cryptiana, note of June 2014): `equissimo` patient, `proscrever` already, `alcovitar` at/by, `acarreto` details by post. The makers of `key2` had read them. They are left out of the count and given apart. No other word of the file was used to make the key, as far as its notes say.

**Who copies.** An agent that has seen neither the key nor the folder, and is not told what is expected. The agent that wrote this rule has not opened the entries of the key (it saw only its columns, its counts and the four words above) and does not touch the copy. The copy goes to `words.tsv` and `clears.txt`, hashed before any program runs. Nothing in them changes afterwards.

**Main figure.** `main4.py`, then `score.py key2_frozen.tsv` once: different entries of class G or A found in telegrams that have a gloss or a clear text. The rule of the program for "same meaning" and for "telegram of this book" is that of the first test.

**Second figure.** `order.py` once: glossed words that are not in the key, against the order of the book.

**Controls.** Those of the programs: 200 shuffled keys and 200 keys shifted by 1 to 3 lines; 200 shuffles for the order.

**Threshold, main figure.**
- Confirmed: at least 12 entries counted, at least 75 % right, more than the best of the 400 control keys.
- Not confirmed: at least 12 entries counted, and under 50 % right or not above the controls.
- Otherwise inconclusive.
If the file holds no gloss and no clear text there is no test, and any decoding is "decoded, not read".

**One run.** Whatever it gives is reported.
