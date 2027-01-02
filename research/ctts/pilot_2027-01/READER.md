# Judge five decipherments

`texts.txt` holds five texts, 1 to 5. Each is somebody's decipherment of twelve consecutive lines of a different historical
cipher letter, one manuscript line per row. Brackets or `?` mark signs the decipherer could not read. Word division is the
decipherer's and may be missing: ignore it. The passages start and end in mid-sentence.

Open no other file, no website, and do not try to identify the letters. For each text save in `scores.json`:

{"1": {"plausibility": 0-100, "completeness": 0-100, "why": "one sentence"}, ...}

- plausibility: how likely the text, as it stands, is what the writer wrote. Judge grammar, sense and idiom for its language and
  century; words that do not exist and clauses that do not join lower it. Unread signs do not.
- completeness: the share of the passage that a reader can follow as sense.
