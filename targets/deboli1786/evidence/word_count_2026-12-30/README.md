# zbpop2-146 counted in words, without and with the clear of the same message (30 Dec 2026)

Brice Dudout with a Claude Opus 5.6 agent. No person checked it. No reading, key or transcription was changed. The counts did not use the scan; a blind reading of three numbers on cropped images was tried (see below).
The clear is the cabinet's copy of the same despatch (AGAD AKP 269, scans 253 right - 254; same date, same text). It is not published
here as a document; the tables below hold only the words of this page, which `reading/z2_146.md` already gives.

| | strict (key alone, probable words as holes) | with the clear of the same message | contradicted, not counted |
|---|---|---|---|
| **the count** (alignment redone alone, rule v2) | **156/200 = 78.0%** | **191/200 = 95.5%** | 9 |

**This is the count that stands.** It comes from an alignment redone alone by a new agent (219 groups on 200 words, no group without a word, no word without a group), counted by `count_words.py`, once. The two earlier counts (154/198 = 77.8% and 188/198 = 94.9%, then 156/200 and 191/200 after we corrected two alignment slips) are kept in the folder as a record; the new alignment gives exactly the corrected figures. With the clear the margin is one word (190 needed). This covers the first page only (scan 146 right).

Declaration: the agent that did the alignment was not fully blind: `RULE.md`, among its inputs, quoted the 200 words and the bar. It did not open the earlier alignment or counts. See `RULE_v2.md`.

## Why the strict figure is lower than the published 0.9406

0.9406 (206/219) counts groups and includes 37 "probable" ones. README Conventions (19 Nov 2026) count a probable word as a hole
unless the plain text beside it gives it.

## The 37 probable groups, checked one by one

- **32 agree with the clear**: the key value is the same word cut short or in another form (auoit / avois x2, dernier / derniere,
  etoit / étois, reso / resolu, resolution, donne / donner, obserue + tion / observations, suiu / suivi, exe + e / executée, uau / vaut,
  ee + nonce / enoncé, idee / idées x2, iointe / joins, exp / exprès, aiout / ajouté, rapport / rapporte, uoir + e / voye, saisie / sais,
  celle / celles x2, fer / fera, la / le), or an addendum value equal to the word (remis, très, conçue, dimanche).
- **5 do not**: the key says something else than the clear.

| line | group | key value | word of the clear |
|---|---|---|---|
| 05 | 714 | ete | entier |
| 08 | 1516 | nat | n'est |
| 10 | 475e, 316 | none of its own (475 = correspond), cob or col | correction |
| 14 | 654 | en | on |

Of the 13 groups formerly restored or unresolved, 7 have no key value and fit the clear (1602 dite, 1165 le, 2255 in episode, 1162 l',
1593b in obvier, 106 a, 2036a in prit); 6 belong to contradicted words: 774 (exist / j'), 3551a, 77x and 1039 (interuen / uniformité),
279 (belle / the end of échange), 2064 (put / que).

The nine contradicted words: j', entier, n', est, uniformité, correction, on, échange, que. The maintainer's rule on clear copies
(PR #4889) could be read as counting them, since the clear gives them; we do not count them.

## The three numbers that may be misread

774 (maybe 974), 1039 (maybe 1059), 2064 (maybe 2084) were cut out of the scan and given with 8 witnesses to a new model reader, rule hashed before. The series is INVALID: the witness 165 was read 163 (doubt 3|5), and the rule needs every witness exact. No target is judged, and the three numbers stay as transcribed, marked doubtful. For information only: 1039 was read 1039, 2064 was read 2584, 774 was read 9|7 7 4; the reader also hesitated between 9 and 7 on a witness whose value is 9 (977), so it does not separate 7 and 9 reliably here. The images are private and not in the repository.

## Files

`RULE.md` (hashed before the count), `RULE_v2.md`, `alignment_v2.txt` and `words_v2.tsv` (the count that stands), `count_words.py`, `alignment_first.txt` and `words_first.tsv` (first count),
`alignment_corrected.txt` and `words_corrected.tsv`. Class S = strict, C = given by the clear, X = contradicted. From `targets/deboli1786`:

    python3 evidence/word_count_2026-12-30/count_words.py key/key3865_K3.tsv key/key3865_K3_addendum_2026-12-18.tsv \
      transcription/z2_146.txt evidence/word_count_2026-12-30/alignment_first.txt OUT.tsv

Limits: one model reader for the cipher, one for the clear, one for the alignment; the margin at the bar is one word either way.
K4 was not used, because it was learnt on this page and its clear.
