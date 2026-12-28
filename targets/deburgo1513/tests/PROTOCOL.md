# Protocol, written before the held-out page was opened by the key builder (27 Dec 2026)
Key: key_v1.tsv, built by one agent from HHStA RK Maximiliana 33-2-29 views 2 (last cipher block) and 3 against the clear copy, view 13.
Held out: 33-2-29 view 5, the first 14 lines that are wholly or mostly in cipher. The key builder has not looked at view 5.
Cipher copy: one agent, given the images, the shape legend without values and two worked examples from the training pages; not the key, not the clear copy.
Clear copy: views 14, 15, 16 copied by a second agent who sees neither the cipher nor the key.
Measure (run.py, score.c), once: letters decoded with the key frozen, aligned to the clear copy (match +1, mismatch or extra letter -0.5, skipped vowel -0.05, skipped consonant -0.4, free ends); score = matched letters / decoded letters.
Controls: 200 keys in which the values of the one-letter signs are shuffled (seed 1513), same alignment.
Pass: score >= 0.85 and >= best control + 0.30. A fail is reported as a fail. After this run view 5 is no longer held out.
Limits known in advance: the holdout is the same letter (1515) as the training pages; it tests the table and not that the cipher of July 1513 is the same.
Target test (no clear exists): see TARGET section, to be hashed separately before the target is copied.

