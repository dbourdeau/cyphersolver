# Checks for alifuad1921

- `heldout_B-0327.json`: the lab's held-out test (11 Dec 2026): key B solved without B-0327, then applied to it; share
  of its groups that get the same letter as under the all-text key (96.1%), and its score against 200 permutations of
  the same key.
- `review_keys.tsv`, `review_agreement.tsv`, `review_positions_B-0330.tsv`, `review_passages.tsv`: from the
  cross-provider recovery (OpenAI GPT-6.3 Astra, 11 Dec 2026, inside the project; not an independent verification).
  Its key was fitted without B-0330 and without the second reception 7003. `review_keys.tsv` compares its table with
  key B group by group; `review_agreement.tsv` gives per sheet the positions where both keys speak and agree;
  `review_positions_B-0330.tsv` lists every position of the held-out sheet B-0330 (fit B_raw) with both keys' letters.
- `edition_<sheet>.txt`: the edited Ottoman text the readings were aligned from (the lab's reading of 11 Dec with the
  review's changes); `review_edits.md` lists the changes and their reasons. The alignment and marking are done by the
  lab's `pr/alignlib.py`; `replay.py` checks the result against the key.
