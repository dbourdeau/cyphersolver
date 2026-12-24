# Checks

All on 23 December 2026, by agents of the same model (Claude Opus 5.6). No person has checked the copies or the readings. The hashes are ours only.

`frozen/` holds the working files as they were hashed (in French). `GEL-B.txt`: plan, first key (K0) and copy, before the test. `GEL-B2.txt`: the key with the three announced pairs (K1). `GEL-B3.txt`: the key with all the pairs (K2), before it was applied to 1900. The paths `../outils/` in the lists are `frozen/outils/` here.

Replay of the test, from `frozen/`:

    cat paires.txt paires2.txt > all_pairs.txt
    python3 outils/mesure_b.py cle_K0.tsv all_pairs.txt

"test annonce" is the announced test. `mesure_K0.txt` is the output. The script counts how many groups can be placed in order in the clear text; it does not prove each value.

`second_copy/` holds the copies of a second reader: the cipher and the clear of 1898 (`cipher.txt`, `clear.txt`) and the two telegrams of 1900. Where the two copies of 1898 differ is listed in the notes, with the image checked again. `pairs_reader_B.txt` and `pairs2_reader_B.txt` are the same pairs with the second reader's groups; they give 56 of 58 and 31 of 32.

The frozen files keep the first copy as it was, with 115 for 45 in 11375. The published `transcription.txt` and `key.tsv` have the correction.

Limits:
- Part of the clear of 11379 and 11381 was legible through the paper before the key was frozen.
- The second reader of 1900 opened the key before copying. The second reader of 1898 saw cipher and clear together.
