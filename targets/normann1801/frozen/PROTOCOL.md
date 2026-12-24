# batz1801: rule for the test, written before any cipher passage was transcribed
Written 24 Dec 2026, after the table was frozen (table/key.tsv, SHA-256 b03fef7d72917d4522cb49d45af6f7d891190c7ead48d9b66febbf3a5a0fb6ba).

What was seen before writing this: an old contact sheet of HStAS A 16 a Bü 706 (16 views, small). It shows that the reports of
Normann carry two-letter codes, three-letter codes and numbers up to about 200, that Bild 3-5 have period glosses above the cipher,
that Bild 7-8 (report II, 19 Jan 1801) have none visible, and that Bild 9-10 look like a clear copy of report II ("Copia").
No group was decoded.

1. Piece. All cipher groups of Bü 706 Bild 7-8 (held-out, no gloss). Bild 3-5 (glossed) are a second, secondary piece.
2. Transcription of the cipher from the largest image offered by the site, frozen by SHA-256 before the table is applied.
   Doubtful signs are marked "?" and keep the mark. No sign is changed after decoding; later corrections are listed apart.
3. Clear text. Bild 9-10 are transcribed by a second agent who has not seen the cipher or the table; only the file hash is reported first.
4. Decoding is mechanical: code -> word of the table; run of numbers -> letters, nulls dropped. Hand word division of the letters is
   made without the clear and frozen.
5. Score. The decoded words are aligned in order with the clear (longest common subsequence on normalised words: lower case, umlauts
   to base vowel, ß=ss, y=i, k/ck, z/tz, th=t, double letters single). A table word counts if the clear has the same word or an inflected
   form with the same first four letters (whole word if shorter). Spelled words must agree entirely after normalisation.
6. Controls: 200 tables shuffled within kind (numbers among 1-205 with nulls; two-letter and one-letter words together; three-letter names together),
   seed 1801, same score.
7. Pass: at least 75 % of decoded words found in the clear, and at least 30 points above the best control. Otherwise "test failed".
8. State: "read" 95 % sure words, "read in part" 60 %, else "decoded, not read". The clear is in the same file: "already known in clear".
   Counts are given with and without names.
9. Abel passages (abel1797: ut, hb, ld, oi, ps, vf in Bü 699 Bild 75): the table is applied to them once, as a check of whether it is the same key.
   Prediction that decides: codes whose value is known from period glosses (sw=von, ka=man, tu=wegen, ld=nach, ps=Teutschland, vf=wollte, cb=der, cc=die).
   If fewer than half agree, the Batz table is not Abel's and says nothing on ut/hb.
