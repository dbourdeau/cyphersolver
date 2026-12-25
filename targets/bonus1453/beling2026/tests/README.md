# Two frozen tests of the key page (18 Dec 2026): both missed

Each folder holds the protocol and pass mark, the key read from the page, our copy of the letter's signs, the scripts and the
result. The files named in `MANIFEST_K.txt` and `MANIFEST_K2.txt` were hashed before decoding and the lists time-stamped
(freetsa.org, 18 Dec 2026 23:44:44 and 19 Dec 2026 00:03:06 UTC). They are unchanged, so they keep our working paths and names.

| Test | Letter | Letters in Italian words | Pass mark | Best of 1,000 shuffled keys |
|---|---|---|---|---|
| `test3_R5519/` | R5519 | 0.130 (0.056 without the shape mapping) | 0.20 | 0.084 |
| `test4_R5522/` | R5522 | 0.084 | 0.25 | 0.082 |

Run again on 22 Dec 2026, the scripts give the filed results:

    cd test3_R5519; python3 -I ./measure_K.py lex_italian.txt 1000 key_K_frozen.tsv letter_R5519.txt mapping_K.tsv
    cd test4_R5522; python3 -I ./measure_K2.py 1000 --decode

**Why test 4 missed, in part.** Our reader left out the braces round some sign names, and 135 signs then had no value. With the
braces put back the figure is 0.299. That was seen after the result, so it is not a test and the miss stands.

The key tables come from a scan of Albertoni 97, c. 47r, sent by the Biblioteca Statale di Cremona. The scan is not here.
