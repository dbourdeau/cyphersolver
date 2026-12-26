# The holes of ff. 263r-264v re-read (26 Dec 2026)

Result: **761 -> 793 of 822 cipher words (0.965)**: 263r 73/77, 263v 78/82, 264r 255/259, 264v 387/404. 29 holes are left, 14 of them
still workable, so the class stays read in part.

Later the same day a second reader confirmed five of those 14 words (`../second_reader_2612/`): **798 of 822 (0.971)**. `words.tsv` and
`check_output.txt` carry the new count; everything else here is as it was.

| step | file |
|---|---|
| rule, hashed first (`PREREG.sha256`) | `PREREG.md` |
| test of the two new values | `values_test.tsv`, `values_test.py`, `values_test_output.txt` |
| signs put to the shuffled reading, and its key (hashed before the reading, `BEFORE_READING.sha256`) | `targets.tsv`, `answer_key.tsv`, `build_sheets.py` |
| the reading (hashed before scoring, `ANSWERS.sha256`) and the score | `answers.txt`, `score.py`, `score_output.txt` |
| the 61 former holes, sign by sign, and the count | `words.tsv`, `key_2612.json`, `check.py`, `check_output.txt` |

Values: the lone upright bar (`I1`) is s, 7 of 8 places; two uprights on one long foot (`XX`) are x, 10 of 10. The square C of
hypothesis H3 is no new sign: it is the known `Br` = g, seen also in religion 2.11, Gascongne 2.13 and desdaing 1.9.

Shuffled reading: controls 178 of 180, targets 80 of 87. The seven failed targets leave their words as holes (one crop, defie 3.26,
was cut beside its sign; one pass only, so it was not cut again). A check of the word list against the rule then withheld eight more
words with a changed or doubtful label that had not been put to the reader: barbets, Pezenas (which also lacks its last s), Navarre,
principaute, desquels, armee, bagues, and n'y 3.27, which had been counted inside "qui lui a".

`deux` (4.3) is written `d'eux` in the hashed files; the sense is "two or three places".

Limits:

- The 1824 print is external plaintext and told us where to look. This is not a held-out test.
- The reader of the shuffled signs is the AI agent that had chosen the places and seen the lines. It guards against slips; it is
  not an independent, blind or human check, and no `sign_check` or `reading_review` is claimed.
- Five of the 18 places of the value test had been seen before the rule was written; they are marked in `values_test.tsv`.
- Words counted before 26 Dec 2026 were not all re-tested. Those ending in the x sign (ceux, trauaux, qu'eux) had been counted with s.
- Hashes are local, with no outside timestamp. The sheets are cut from DECODE images and are not published.
