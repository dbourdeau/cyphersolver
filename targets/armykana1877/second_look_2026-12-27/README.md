# Second look at the words not counted, 27 December 2026

- `CRITERION.md`, `DECISIONS.md`, `ROUTE4.md`: the rules, hashed on our machine in this order (`FREEZE.sha256`; no outside timestamp). `ROUTE4.md` came after the first count, as it says.
- `prompt_signs.md`, `prompt_words.md`, `prompt_c.md`: what the readers were given. The pictures are not included (JACAR, all rights reserved).
- `plates_key.json`: what each of the 91 boxes holds; hashed before the readers answered. `T:` marks a doubtful place.
- `sign_answers.tsv`, `RESULT_signs.txt`: the answers and the score, `python3 -I -B score.py sign_answers.tsv plates_key.json`.
- `word_answers.md`: the kana readers' answers.
- A first set of boxes was badly framed; it was redone before any reader saw it.
