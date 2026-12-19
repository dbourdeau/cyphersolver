# Files from Jason Yao, issue #2190 (14 Dec 2026)

Jason Yao (GitHub y22t19053, contributors.json `yao`), working with Gemini, sent these four tables in answer to the
maintainers' five questions of 13 Dec 2026. A second commenter, eighthball888 (credit name Luxia, not yet in
contributors.json), audited the first version independently and says he does not work with Yao; both say so, and
nothing here tests it. Nothing in this folder has been merged into `../key.tsv`, and the reading shares in `../NOTES.md`
and `../data/fractions.json` are unchanged. All of it is AI work: no person has checked a scan. The contributor's replay
script (in the zip attached to the issue) was not downloaded and not run; the only code here is `verify_yao_2190.py`,
written by the maintainers' agent, which uses the four tables and this folder's own files.

## Files as sent (data, not edited)

| File | What it is |
|---|---|
| `wu_2190_key.tsv` | 431 code-to-character rows with basis (`frozen_key` 123, `item8_parallel` 92, `item10_parallel` 11, `code_order_and_sense` 205), standard-code number, radical, residual strokes and evidence |
| `wu_2190_group_changes.tsv` | 170 records of groups where the figure used differs from the settled transcription, each with its treatment in the strict count |
| `wu_2190_code_order_groups.tsv` | the 124 groups of 7151, 7146 and 7147 that rest on code order and sense only |
| `wu_2190_7152_gaps.tsv` | the 377 strict holes of 7152, each with its category and the readers' transcriptions |

## Made here

`verify_yao_2190.py` (run `python -X utf8 -I verify_yao_2190.py` in this folder) prints the checks below and writes `conflicts_with_main.tsv`.

## What reproduces, what does not

- The key is one-to-one (431 codes, 431 characters) and the basis counts are as he says.
- It overlaps `../key.tsv` at 187 of its 361 codes and differs at six: 0123, 1001, 1735, 1853, 6110, 7274 (see `../NOTES.md`, "Values and counts sent by Jason Yao").
  For two of them the collation of 7142 with the Ministry's text (item 10) already in `../item10_k4/results/align_7142_item10.tsv` gives his value: 1001 stands
  between 外 and 部 and is 務 (外務部), 1853 stands in 作何預備 and is 何. `key.tsv` has 外 and 蒞, which came from item 8 (which has only 外部 and 蒞滬 there).
- Gap list: 243 + 91 + 43 = 377 holes in 7152; 666 - 377 = 289 fixed (43.4%), as he says. Code-order list: 35 + 43 + 46 = 124 groups.
- Strict counts of the four short telegrams, recomputed from his key, the settled transcriptions in `../data/` and his change table: 7151 60/103 (as he says);
  7142 230/247 (he says 232), 7146 64/113 (he says 65), 7147 97/162 (he says 99). The groups that account for the difference
  have no row in his key (two unsettled groups in 7142; groups such as 4152 and 7431 in 7146, 1378, 0382, 0606, 3704 in 7147 that his key does not hold). 7152 is not recomputed here. All of them stay below the 95% bar either way.
- Not reproduced: the claim that the 205 `code_order_and_sense` values follow one rule (each Wu page pairs with its digit-reversed page in the order of the standard telegraph code).
  It is a hypothesis: the only independent check would be to predict from page order alone the codes that item 8 gives for 7142 and score them, with a shuffled-key control. Not done.
- Not reproduced: every statement about what a scan shows (the eight crops are in the issue, not here).
