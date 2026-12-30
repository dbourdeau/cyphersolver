# PREREG — BNE Mss/2043 f. 33r (30 Dec 2026)
Seen beforehand, said honestly: the coordinator's remarks (pairs t-l, r-f, m-b, d-p, c-n, s-g, and four passages), the margin, and nearly the whole reading
were in the reader's hands before this file. The test asks only: among all ways of pairing the twelve consonants, how well does this one do on Spanish letters alone,
without the margin text? No score had been computed when this file was hashed.
- Text: test_text.txt, made from transcription_v1.txt (frozen) by rules that do not depend on the pairing: line 1 left out (in clear); 2 = i everywhere; q3 = que;
  3 after o = os; signs with no letter value left out (the tall stroke and the 9 of n2, 23i, the blot); the u/n after q and in dnpore = u; the word cut between n1 and n2,
  and dopf2/po, joined; first alternative elsewhere.
- Rule R1: a consonant standing right before a vowel is exchanged with its partner; every other consonant stays. Rule R0: every consonant is exchanged.
  q, y and the vowels stay in both.
- Candidates: all 10,395 reciprocal pairings of b c d f g l m n p r s t.
- Score: mean log-probability per letter, letter trigrams with word ends, add-0.1 smoothing, from the word counts in lang/lexicons/es.json.gz of the repository.
- Criterion: with R1 our pairing is in the best 1 percent (rank 103 or better). R0 is reported beside it. One run.
