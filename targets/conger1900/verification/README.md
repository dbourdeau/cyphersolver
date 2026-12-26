# Tests, 26 December 2026

The method, controls and threshold were written down and hashed on our machine before the calculation. The hashes were not published beforehand, so the order rests on our record.

- **Search.** Vigenere and Beaufort, periods 1 to 15, scored by four-letter sequences from the 444 China documents of FRUS 1900. Best: Vigenere, period 5, CLITZ, -4.44 per sequence.
- **Controls.** The same full search on 200 shuffles of the 164 letters: best -6.32, mean -6.55. None reaches the real text (p = 1/201). Output: [control.txt](control.txt).
- **Half key (added afterwards).** `decrypt.py <file> --half` takes the key from letters 1-82 only, with general English letter frequencies: it gives CLITY, four letters of five. Letters 83-164 then read except for every fifth letter. It is not a held-out test: the whole text had already been read.

The corpus is contemporary American diplomatic English and includes telegrams on the same events. It does not contain this telegram.
