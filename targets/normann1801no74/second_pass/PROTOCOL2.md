# Protocol of the second pass (larger captures), 25 December 2026

Written and hashed before any new copy was made. This is a second pass, not a first measure: the first pass (`PROTOCOL.md`, `../score.txt`) stands as reported, and the author of this protocol knows its scores and the general sense of both pieces. The text of the first copies is not opened until the new copies are hashed.

Images: new captures of the same views (1568 x 530 px, two or three frames for a double page, about twice the detail). Half pages are cut out and enlarged twice.

Copies: two new agents (A2, B2) copy both ciphers by shape, line by line, from these images only. They are given no table, no other copy, no word about the content or the correspondents. Both copies are hashed before a table is applied.
Third copy (T2): the two copies are aligned mechanically. Each line with a difference is copied afresh by a third agent, who gets the line numbers and nothing about the difference. It is hashed before use.

Tables: `key_batz.tsv`, `key_ligny_517.tsv`, `key_abel.tsv`, unchanged (same hashes as in the first pass). No value may be changed.

Measure 1 (which table): `test_short.py` unchanged, on A2 and B2, each piece apart, 10000 shuffled tables, same thresholds. A table is taken only if it passes on both copies.

Measure 2 (words): a group is
- kept, if A2 and B2 agree;
- settled, if they differ and T2 gives the same group as one of them;
- open otherwise, whatever the sense wants.
A cipher word is sure (S) if all its groups are kept, settled (M) if all are kept or settled and at least one is settled, a hole (H) if a group is open, or if the table value does not fit the sentence. S alone is given for comparison with the first pass; the read share is S + M over all cipher words.
State: "read" from 95 % on, with a coherent text and a translation; "read in part" if most sentences are coherent; "decoded, not read" otherwise. Each piece is judged apart.

Measure 3 (control of the table on a pair): supplementary report No 68 of 4 June 1801 (Bü 707, views 404-411 left, ciphered) has its clear beside it (views 411 right to 414, abridged in places). One agent copies the cipher, another the clear, neither sees the other sheet. Program `check68.py`: share of the letters decoded from cipher that stand in common blocks of four letters or more with the clear copy, against 200 tables with the values shuffled within letters and within codes. Pass: above every control, and at least 0.50, and at least 0.30 above the best control. This controls the table, not the two pieces.

No 68 is also used as context: names given in its clear may be compared with what the table gives in No 74. A name taken from No 68 does not make a group of No 74 sure.
